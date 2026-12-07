"""v0.2 の収集（ページ送り・窓・ゲート・再試行・設定なし・例外の隔離・結論）の tests (2026-12-07)。"""
import io
import json
import sys
import urllib.error
import urllib.parse
from datetime import datetime
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import living_notes_update as ln
from test_living_notes import make_note

# ── C1 ページ送り ───────────────────────────────────────────


def test_esearch_pages_until_cap(monkeypatch):
    monkeypatch.setattr(ln, "HTTP_PAUSE", 0)
    urls = []

    def fake(url):
        urls.append(url)
        q = urllib.parse.parse_qs(urllib.parse.urlparse(url).query)
        start, n = int(q["retstart"][0]), int(q["retmax"][0])
        ids = [str(i) for i in range(start, min(start + n, 1200))]
        return {"esearchresult": {"count": "1200", "idlist": ids}}
    monkeypatch.setattr(ln, "_http_json", fake)
    res = ln.esearch("q", "2026/01/01", "2026/02/01", 1000)
    assert len(res) == 1000 and res.count == 1200
    assert len(urls) == 2
    assert all("retmax=500" in u for u in urls)


def test_esearch_stops_at_count(monkeypatch):
    monkeypatch.setattr(ln, "HTTP_PAUSE", 0)
    calls = []

    def fake(url):
        calls.append(url)
        return {"esearchresult": {"count": "3", "idlist": ["1", "2", "3"]}}
    monkeypatch.setattr(ln, "_http_json", fake)
    res = ln.esearch("q", "a", "b")
    assert list(res) == ["1", "2", "3"] and res.count == 3 and len(calls) == 1


def test_esearch_error_raises(monkeypatch):
    monkeypatch.setattr(ln, "HTTP_PAUSE", 0)
    monkeypatch.setattr(ln, "_http_json", lambda url: {"esearchresult": {"ERROR": "bad query"}})
    with pytest.raises(RuntimeError):
        ln.esearch("q", "a", "b")


def _env(monkeypatch, tmp_path):
    monkeypatch.setattr(ln, "ROOT", tmp_path)
    note = tmp_path / "note.md"
    note.write_text(make_note(), encoding="utf-8")
    topic = {"slug": "t", "title": "T", "queries": ["q"], "note": "note.md"}
    cfg = {"interval_days": 7, "initial_lookback_days": 180, "max_per_run": 25}
    monkeypatch.setattr(ln, "efetch", lambda ids: [
        {"pmid": p, "doi": "", "title": f"P{p}", "authors": [], "journal": "J", "year": "2026",
         "abstract": ""} for p in ids])
    return topic, cfg, note


def test_cap_overflow_warns_and_reports_real_hits(monkeypatch, tmp_path, capsys):
    topic, cfg, note = _env(monkeypatch, tmp_path)
    cfg["search_cap"] = 2

    def fake_esearch(q, a, b, cap=1000):
        r = ln.SearchResult(["1", "2"])
        r.count = 370
        return r
    monkeypatch.setattr(ln, "esearch", fake_esearch)
    problems = []
    ln.process_topic(topic, cfg, {}, set(), dry_run=True, force=True, weave=False, problems=problems)
    cap = capsys.readouterr()
    assert "hits=370" in cap.out
    assert "370" in cap.err and "search_cap" in cap.err
    assert "t" in problems


# ── C2 最初の窓の起点を固定 ─────────────────────────────────

def test_initial_window_start_is_fixed_until_last_edat(monkeypatch, tmp_path):
    topic, cfg, note = _env(monkeypatch, tmp_path)
    cfg["max_per_run"] = 1
    mins = []

    def fake_esearch(q, mindate, maxdate, cap=1000):
        mins.append(mindate)
        return ["1", "2", "3"]
    monkeypatch.setattr(ln, "esearch", fake_esearch)
    state = {}
    ln.process_topic(topic, cfg, state, set(), dry_run=False, force=True, weave=False,
                     now=datetime(2026, 7, 1))
    assert state["t"]["window_start"] == "2026/01/02"
    ln.process_topic(topic, cfg, state, set(), dry_run=False, force=True, weave=False,
                     now=datetime(2026, 7, 8))
    assert mins == ["2026/01/02", "2026/01/02"]
    ln.process_topic(topic, cfg, state, set(), dry_run=False, force=True, weave=False,
                     now=datetime(2026, 7, 15))
    assert "last_edat" in state["t"] and "window_start" not in state["t"]


def test_dry_run_does_not_store_window_start(monkeypatch, tmp_path):
    topic, cfg, note = _env(monkeypatch, tmp_path)
    monkeypatch.setattr(ln, "esearch", lambda q, a, b, c=1000: ["1"])
    state = {}
    ln.process_topic(topic, cfg, state, set(), dry_run=True, force=True, weave=False)
    assert "window_start" not in state.get("t", {})


# ── C3 検索の失敗で窓を進めない ─────────────────────────────

def test_search_failure_keeps_window(monkeypatch, tmp_path, capsys):
    topic, cfg, note = _env(monkeypatch, tmp_path)
    topic["queries"] = ["ok", "bad"]

    def fake_esearch(q, a, b, cap=1000):
        if q == "bad":
            raise OSError("boom")
        return ["1"]
    monkeypatch.setattr(ln, "esearch", fake_esearch)
    state = {"t": {"last_edat": "2026/06/01"}}
    problems = []
    n = ln.process_topic(topic, cfg, state, set(), dry_run=False, force=True, weave=False,
                         now=datetime(2026, 7, 1), problems=problems)
    assert n == 1  # 通った検索の分は収集する
    assert state["t"]["last_edat"] == "2026/06/01"
    assert "window" in capsys.readouterr().err
    assert "t" in problems


def test_efetch_failure_keeps_window_and_continues(monkeypatch, tmp_path):
    topic, cfg, note = _env(monkeypatch, tmp_path)
    monkeypatch.setattr(ln, "esearch", lambda q, a, b, c=1000: ["1"])

    def boom(ids):
        raise OSError("down")
    monkeypatch.setattr(ln, "efetch", boom)
    state = {"t": {"last_edat": "2026/06/01"}}
    n = ln.process_topic(topic, cfg, state, set(), dry_run=False, force=True, weave=False,
                         now=datetime(2026, 7, 1))
    assert n == 0 and state["t"]["last_edat"] == "2026/06/01"
    assert "1" not in state["t"].get("seen_pmids", [])


# ── C4 ゲートは日付で ───────────────────────────────────────

def test_gate_compares_dates_not_seconds():
    st = {"last_run": "2026-08-01T05:00:00"}
    assert ln.should_run(st, 7, force=False, now=datetime(2026, 8, 8, 3, 0))
    assert not ln.should_run(st, 7, force=False, now=datetime(2026, 8, 7, 23, 59))


# ── C5 HTTP の再試行と E-utilities の識別 ───────────────────

class Resp(io.BytesIO):
    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False


def _urlopen_seq(monkeypatch, seq):
    calls = []

    def fake(req, timeout=None):
        calls.append(req.full_url)
        item = seq.pop(0)
        if isinstance(item, Exception):
            raise item
        return Resp(item)
    monkeypatch.setattr(ln.urllib.request, "urlopen", fake)
    waits = []
    monkeypatch.setattr(ln, "_sleep", waits.append)
    return calls, waits


def _http_error(code):
    return urllib.error.HTTPError("u", code, "x", {}, None)


def test_http_retries_429_5xx_urlerror(monkeypatch):
    calls, waits = _urlopen_seq(monkeypatch, [_http_error(429), _http_error(503), b'{"ok": 1}'])
    assert ln._http_json("http://x") == {"ok": 1}
    assert waits == [1, 3]
    calls, waits = _urlopen_seq(monkeypatch, [urllib.error.URLError("dns"), b"text"])
    assert ln._http_text("http://x") == "text"
    assert waits == [1]


def test_http_gives_up_and_does_not_retry_4xx(monkeypatch):
    calls, waits = _urlopen_seq(monkeypatch, [_http_error(500)] * 3)
    with pytest.raises(urllib.error.HTTPError):
        ln._http_json("http://x")
    assert len(calls) == 3 and waits == [1, 3]
    calls, waits = _urlopen_seq(monkeypatch, [_http_error(400)])
    with pytest.raises(urllib.error.HTTPError):
        ln._http_json("http://x")
    assert waits == []


def test_eutils_identify_tool_email_key(monkeypatch):
    monkeypatch.setattr(ln, "HTTP_PAUSE", 0)
    urls = []
    monkeypatch.setattr(ln, "_http_json", lambda u: urls.append(u) or {"esearchresult": {"count": "0", "idlist": []}})
    monkeypatch.setattr(ln, "_http_text", lambda u: urls.append(u) or "<PubmedArticleSet/>")
    monkeypatch.delenv("NCBI_EMAIL", raising=False)
    monkeypatch.delenv("NCBI_API_KEY", raising=False)
    ln.esearch("q", "a", "b")
    assert "tool=living-note" in urls[0] and "email=" not in urls[0] and "api_key" not in urls[0]
    monkeypatch.setenv("NCBI_EMAIL", "me+ln@example.org")
    monkeypatch.setenv("NCBI_API_KEY", "k123")
    ln.efetch(["1"])
    q = urllib.parse.parse_qs(urllib.parse.urlparse(urls[1]).query)
    assert q["tool"] == ["living-note"] and q["email"] == ["me+ln@example.org"] and q["api_key"] == ["k123"]


# ── C6 設定ファイルが無い ───────────────────────────────────

def test_missing_config_guides_and_exits_1(monkeypatch, tmp_path, capsys):
    monkeypatch.setattr(ln, "CONFIG", tmp_path / "nope.json")
    monkeypatch.setattr(sys, "argv", ["x"])
    assert ln.main() == 1
    assert "cp config/living-notes.example.json config/living-notes.json" in capsys.readouterr().err


# ── C7 1トピックの例外で全体を止めない ──────────────────────

def test_one_topic_exception_does_not_stop_others(monkeypatch, tmp_path, capsys):
    monkeypatch.setattr(ln, "ROOT", tmp_path)
    (tmp_path / "a.md").write_text(make_note(), encoding="utf-8")
    (tmp_path / "b.md").write_text(make_note(), encoding="utf-8")
    cfgp = tmp_path / "cfg.json"
    cfgp.write_text(json.dumps({"topics": [
        {"slug": "a", "queries": ["qa"], "note": "a.md", "mode": "weird"},
        {"slug": "b", "queries": ["qb"], "note": "b.md"}]}), encoding="utf-8")
    monkeypatch.setattr(ln, "CONFIG", cfgp)
    monkeypatch.setattr(ln, "STATE", tmp_path / "state.json")
    real = ln.process_topic

    def flaky(topic, *a, **k):
        if topic["slug"] == "a":
            raise KeyError("kaboom")
        return real(topic, *a, **k)
    monkeypatch.setattr(ln, "process_topic", flaky)
    monkeypatch.setattr(ln, "esearch", lambda q, a, b, c=1000: ["7"])
    monkeypatch.setattr(ln, "efetch", lambda ids: [
        {"pmid": "7", "doi": "", "title": "Seven", "authors": [], "journal": "J", "year": "2026", "abstract": ""}])
    monkeypatch.setattr(sys, "argv", ["x", "--force", "--no-weave"])
    assert ln.main() == 0
    cap = capsys.readouterr()
    assert "[a]" in cap.err and "kaboom" in cap.err
    assert "Seven" in (tmp_path / "b.md").read_text(encoding="utf-8")
    assert cap.out.strip().splitlines()[-1] == "done: 1 new; 1 topic(s) with problems"


# ── C8 構造化抄録と結論 ─────────────────────────────────────

XML = """<PubmedArticleSet><PubmedArticle><MedlineCitation><PMID>5</PMID><Article>
<Journal><Title>J</Title><JournalIssue><PubDate><Year>2026</Year></PubDate></JournalIssue></Journal>
<ArticleTitle>T</ArticleTitle><Abstract>
<AbstractText Label="BACKGROUND" NlmCategory="BACKGROUND">Bg.</AbstractText>
<AbstractText Label="RESULTS" NlmCategory="RESULTS">Res.</AbstractText>
<AbstractText Label="INTERPRETATION" NlmCategory="CONCLUSIONS">It works.</AbstractText>
</Abstract></Article></MedlineCitation></PubmedArticle>
<PubmedArticle><MedlineCitation><PMID>6</PMID><Article>
<Journal><Title>J</Title><JournalIssue><PubDate><Year>2026</Year></PubDate></JournalIssue></Journal>
<ArticleTitle>U</ArticleTitle><Abstract><AbstractText>Plain.</AbstractText></Abstract>
</Article></MedlineCitation></PubmedArticle></PubmedArticleSet>"""


def test_parse_abstract_full_and_conclusion():
    a, b = ln.parse_efetch_xml(XML)
    assert a["abstract"] == "Bg. Res. It works."
    assert a["abstract_full"] == "BACKGROUND: Bg.\nRESULTS: Res.\nINTERPRETATION: It works."
    assert a["conclusion"] == "It works."
    assert b["abstract_full"] == "Plain." and b["conclusion"] == ""


def test_log_block_prefers_conclusion():
    e = {"pmid": "5", "doi": "", "title": "T", "authors": [], "journal": "J", "year": "2026",
         "abstract": "Bg. " * 200, "conclusion": "C" * 400}
    ja = ln.format_log_block([e], "2026-12-07")
    assert "  - 結論: " + "C" * 300 + "…" in ja and "抄録" not in ja
    en = ln.format_log_block([e], "2026-12-07", source="collected", lang="en")
    assert "  - Conclusion: " in en
