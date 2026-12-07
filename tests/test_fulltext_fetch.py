"""fulltext_fetch.py の unit tests (2026-08-07)。ネットワークは触らない。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import fulltext_fetch as ff


def test_extract_refs_pairs_and_dedupes_case_insensitive():
    note = (
        "1. **A.** PMID [111](https://pubmed.ncbi.nlm.nih.gov/111/) / [DOI](https://doi.org/10.1000/AAA)\n"
        "2. **B.** PMID [222](https://pubmed.ncbi.nlm.nih.gov/222/)\n"
        "- log line duplicate: [DOI](https://doi.org/10.1000/aaa)\n"
        "3. 素のテキスト行 (リンクなし)\n"
    )
    refs = ff.extract_refs(note)
    assert refs == [{"pmid": "111", "doi": "10.1000/aaa"}, {"pmid": "222", "doi": ""}]


def test_doi_slug_safe_chars():
    assert ff.doi_slug("10.1007/s00423-026-04113-3") == "10.1007_s00423-026-04113-3"
    assert "/" not in ff.doi_slug("10.1017/S0029665126105047")


# ── v0.2 (2026-12-07) ──────────────────────────────────────

import io
import subprocess
import urllib.parse


class _Resp(io.BytesIO):
    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False


def test_unpaywall_url_encodes_email():
    url = ff.unpaywall_url("10.1/a b", "me+ln@example.org")
    q = urllib.parse.parse_qs(urllib.parse.urlparse(url).query)
    assert q["email"] == ["me+ln@example.org"]
    assert "%2B" in url and "+ln" not in url
    assert url.startswith("https://api.unpaywall.org/v2/10.1/a%20b?")


def test_download_rejects_non_http_schemes(monkeypatch, tmp_path):
    def boom(*a, **k):
        raise AssertionError("must not open")
    monkeypatch.setattr(ff.urllib.request, "urlopen", boom)
    for url in ["file:///etc/passwd", "ftp://x/y.pdf", "javascript:alert(1)"]:
        assert ff.download(url, tmp_path / "x.pdf") is False
    assert not (tmp_path / "x.pdf").exists()


def test_download_size_cap_and_chunks(monkeypatch, tmp_path):
    monkeypatch.setattr(ff, "MAX_PDF_BYTES", 1000)
    monkeypatch.setattr(ff.urllib.request, "urlopen",
                        lambda req, timeout=None: _Resp(b"%PDF" + b"x" * 5000))
    assert ff.download("https://x/y.pdf", tmp_path / "big.pdf") is False
    assert not (tmp_path / "big.pdf").exists()
    monkeypatch.setattr(ff.urllib.request, "urlopen",
                        lambda req, timeout=None: _Resp(b"%PDF" + b"x" * 500))
    assert ff.download("https://x/y.pdf", tmp_path / "ok.pdf") is True
    assert (tmp_path / "ok.pdf").read_bytes().startswith(b"%PDF")


def test_pdftotext_missing_gives_install_hint(monkeypatch, tmp_path, capsys):
    monkeypatch.setattr(ff.shutil, "which", lambda name: None)
    assert ff.pdf_to_text(tmp_path / "a.pdf", tmp_path / "a.txt") is False
    err = capsys.readouterr().err
    assert "brew install poppler" in err and "apt install poppler-utils" in err


def test_pdftotext_timeout(monkeypatch, tmp_path, capsys):
    monkeypatch.setattr(ff.shutil, "which", lambda name: "/usr/bin/pdftotext")
    seen = {}

    def fake_run(argv, **kw):
        seen.update(kw)
        raise subprocess.TimeoutExpired(argv, kw.get("timeout"))
    monkeypatch.setattr(ff.subprocess, "run", fake_run)
    assert ff.pdf_to_text(tmp_path / "a.pdf", tmp_path / "a.txt") is False
    assert seen["timeout"] == 120
    assert "timed out" in capsys.readouterr().err


def test_main_without_pdftotext_exits_with_hint(monkeypatch, capsys):
    monkeypatch.setattr(ff, "UNPAYWALL_EMAIL", "me@example.org")
    monkeypatch.setattr(ff.shutil, "which", lambda name: None)
    monkeypatch.setattr(ff.sys, "argv", ["x", "--doi", "10.1/a"])
    assert ff.main() == 1
    assert "brew install poppler" in capsys.readouterr().err
