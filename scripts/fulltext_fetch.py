#!/usr/bin/env python3
"""fulltext_fetch.py — fetch legal open-access full texts for a living note's bibliography.

Design:
- Extract PMID/DOI pairs from the note .md -> resolve OA locations via the Unpaywall API
  (legal OA only — no paywall circumvention) -> download PDF -> pdftotext
- Store: data/fulltext/ (**gitignored** — copyrighted content stays local; used for
  grep + AI-session reading)
- manifest.jsonl records provenance (doi/pmid/source/license/date). Re-runs skip
  already-fetched texts (idempotent)

Usage:
    export UNPAYWALL_EMAIL=you@example.com   # once (identifies you to the API; no signup)
    python3 scripts/fulltext_fetch.py --note notes/appendicitis.md
    python3 scripts/fulltext_fetch.py --doi 10.7759/cureus.107410
    python3 scripts/fulltext_fetch.py --note ... --dry-run
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import time
import urllib.parse
import urllib.request
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STORE = ROOT / "data/fulltext"
MANIFEST = STORE / "manifest.jsonl"
# Unpaywall は利用者特定のため email パラメータを要求する (認証ではない・登録不要)。
# 各自のアドレスを環境変数で: export UNPAYWALL_EMAIL=you@example.com
UNPAYWALL_EMAIL = os.environ.get("UNPAYWALL_EMAIL", "")
UA = "Mozilla/5.0 (Macintosh) living-notes-fulltext/1.0"
MAX_PDF_BYTES = 50 * 1024 * 1024  # 50 MB を超える応答は捨てる
CHUNK = 1024 * 1024
PDFTOTEXT_TIMEOUT = 120
PDFTOTEXT_HINT = ("pdftotext is not installed. Install poppler:\n"
                  "  macOS:  brew install poppler\n"
                  "  Ubuntu: sudo apt install poppler-utils")


# DOI の拾い方は living_notes_update.py とそろえる: 括弧は1段だけ認め、Markdown のリンクを閉じる `)` で止まる
_STOP = "、。，．）」』】〉》｜|`*[]"
_CH = r"[^\s<>\"'()" + re.escape(_STOP) + r"]"
DOI_LINK_RE = re.compile(rf"doi\.org/(10\.\d{{4,9}}/(?:{_CH}|\({_CH}*\))+)", re.I)


def extract_refs(note_text: str) -> list[dict]:
    """ノート .md の各行から PMID / DOI を対で拾う (行内に共起する前提の文献リスト形式)。"""
    refs, seen = [], set()
    for line in note_text.splitlines():
        pmid_m = re.search(r"pubmed\.ncbi\.nlm\.nih\.gov/(\d+)", line)
        doi_m = DOI_LINK_RE.search(line)
        if not pmid_m and not doi_m:
            continue
        # DOI は case-insensitive — 小文字に正規化しないと大文字違いが dedupe をすり抜ける
        doi = (doi_m.group(1) if doi_m else "").rstrip(".,;").lower()
        pmid = pmid_m.group(1) if pmid_m else ""
        key = doi or f"pmid:{pmid}"
        if key in seen:
            continue
        seen.add(key)
        refs.append({"pmid": pmid, "doi": doi})
    return refs


def doi_slug(doi: str) -> str:
    return re.sub(r"[^A-Za-z0-9._-]+", "_", doi)


def unpaywall_url(doi: str, email: str) -> str:
    # メールは urlencode で（`+` 入りのアドレスが空白に化けないように）
    return f"https://api.unpaywall.org/v2/{urllib.parse.quote(doi)}?" + urllib.parse.urlencode({"email": email})


def unpaywall_lookup(doi: str) -> dict | None:
    url = unpaywall_url(doi, UNPAYWALL_EMAIL)
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.loads(r.read().decode("utf-8"))
    except Exception as e:
        print(f"  [unpaywall] {doi}: {e}", file=sys.stderr)
        return None


def download(url: str, dest: Path) -> bool:
    if urllib.parse.urlparse(url).scheme.lower() not in ("http", "https"):
        print(f"  [download] refusing non-http(s) URL: {url[:80]}", file=sys.stderr)
        return False
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    buf = bytearray()
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            while True:
                chunk = r.read(CHUNK)
                if not chunk:
                    break
                buf += chunk
                if len(buf) > MAX_PDF_BYTES:
                    print(f"  [download] larger than {MAX_PDF_BYTES // (1024 * 1024)} MB — skipped: {url[:80]}",
                          file=sys.stderr)
                    return False
    except Exception as e:
        print(f"  [download] {url[:80]}: {e}", file=sys.stderr)
        return False
    data = bytes(buf)
    if not data.startswith(b"%PDF"):
        print(f"  [download] response is not a PDF (possibly an HTML wall): {url[:80]}", file=sys.stderr)
        return False
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(data)
    return True


def pdf_to_text(pdf: Path, txt: Path) -> bool:
    exe = shutil.which("pdftotext")
    if exe is None:
        print(PDFTOTEXT_HINT, file=sys.stderr)
        return False
    try:
        r = subprocess.run([exe, str(pdf), str(txt)], capture_output=True, text=True,
                           timeout=PDFTOTEXT_TIMEOUT)
    except subprocess.TimeoutExpired:
        print(f"  [pdftotext] timed out after {PDFTOTEXT_TIMEOUT}s: {pdf.name}", file=sys.stderr)
        return False
    except OSError as e:
        print(f"  [pdftotext] could not run: {e.strerror or e}", file=sys.stderr)
        return False
    if r.returncode != 0 or not txt.exists() or txt.stat().st_size < 500:
        print(f"  [pdftotext] failed/too-short: {pdf.name}", file=sys.stderr)
        return False
    return True


def log_manifest(entry: dict) -> None:
    MANIFEST.parent.mkdir(parents=True, exist_ok=True)
    with MANIFEST.open("a", encoding="utf-8") as f:
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")


def fetch_one(ref: dict, dry_run: bool) -> str:
    """戻り値: 'ok' | 'exists' | 'no_oa' | 'failed' | 'no_doi'"""
    doi, pmid = ref.get("doi", ""), ref.get("pmid", "")
    if not doi:
        return "no_doi"
    slug = doi_slug(doi)
    txt = STORE / f"{slug}.txt"
    if txt.exists():
        return "exists"
    up = unpaywall_lookup(doi)
    time.sleep(1.0)
    loc = (up or {}).get("best_oa_location") or {}
    pdf_url = loc.get("url_for_pdf") or ""
    if not pdf_url:
        return "no_oa"
    if dry_run:
        print(f"  [dry-run] would fetch {doi} <- {pdf_url[:80]}")
        return "ok"
    pdf = STORE / "pdf" / f"{slug}.pdf"
    if not download(pdf_url, pdf):
        return "failed"
    if not pdf_to_text(pdf, txt):
        return "failed"
    log_manifest({"doi": doi, "pmid": pmid, "source_url": pdf_url,
                  "license": loc.get("license") or "", "txt": str(txt.relative_to(ROOT)),
                  "fetched_at": datetime.now().isoformat(timespec="seconds")})
    print(f"  [ok] {doi} -> {txt.name} ({txt.stat().st_size // 1000}KB)")
    return "ok"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--note", help="extract references from a living note .md and fetch in bulk")
    ap.add_argument("--doi", action="append", default=[], help="single DOI (repeatable)")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    if not UNPAYWALL_EMAIL:
        print("UNPAYWALL_EMAIL is not set: export UNPAYWALL_EMAIL=you@example.com\n"
              "(used only to identify you to the Unpaywall API — no signup or auth)", file=sys.stderr)
        return 1

    if not args.dry_run and shutil.which("pdftotext") is None:
        print(PDFTOTEXT_HINT, file=sys.stderr)
        return 1

    refs: list[dict] = [{"pmid": "", "doi": d} for d in args.doi]
    if args.note:
        refs += extract_refs((ROOT / args.note).read_text(encoding="utf-8"))
    if not refs:
        print("nothing to fetch (pass --note or --doi)", file=sys.stderr)
        return 1

    counts: dict[str, int] = {}
    for ref in refs:
        status = fetch_one(ref, args.dry_run)
        counts[status] = counts.get(status, 0) + 1
    print(f"done: {counts} (legal OA only; no_oa = paywalled, not fetched)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
