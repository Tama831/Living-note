"""v0.2 検品後の穴ふさぎ9点の tests (2026-12-07)。"""
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import living_notes_update as ln
from test_weave_v02 import note_with, pending_block, sections


# ── 1. 利用者の LN 印は通し、f で守る ──────────────────────

PRIV = "<!-- LN:PRIVATE:START -->\n私のメモ\n<!-- LN:PRIVATE:END -->"


def _priv_note():
    note = note_with(log=pending_block("2026-12-02", ["111"]),
                     synthesis="### 診断\n本文\n" + PRIV, bib="1. 既存\n" + PRIV)
    return note, [b["heading"] for b in ln.pending_blocks(note)]


def test_user_ln_markers_pass_when_kept():
    note, heads = _priv_note()
    out = sections(synthesis="### 診断\n書き直し\n" + PRIV, bib="1. 既存\n" + PRIV)
    new, reason = ln.apply_weave(note, out, heads, "2026-12-07", "ja")
    assert new is not None, reason
    assert new.count("<!-- LN:PRIVATE:START -->") == 2


def test_user_ln_markers_removed_or_changed_fail_f():
    note, heads = _priv_note()
    new, reason = ln.apply_weave(note, sections(synthesis="### 診断\n書き直し", bib="1. 既存\n" + PRIV),
                                 heads, "2026-12-07", "ja")
    assert new is None and "comment" in reason
    changed = PRIV.replace("PRIVATE:END", "PRIVATE:STOP")
    new, reason = ln.apply_weave(note, sections(synthesis="### 診断\nx\n" + PRIV, bib="1. 既存\n" + changed),
                                 heads, "2026-12-07", "ja")
    assert new is None and "comment" in reason


def test_structural_anchor_in_section_still_fails_a():
    note, heads = _priv_note()
    new, reason = ln.apply_weave(note, sections(synthesis="x\n<!-- LN:BIB:END -->"), heads, "2026-12-07", "ja")
    assert new is None and "anchor" in reason


# ── 2. 率の数字は DOI にならない ────────────────────────────

def test_rate_is_not_a_doi():
    assert ln.extract_ids("incidence 10.5/100,000 person-years") == set()
    assert ln.extract_ids("see 10.1056/NEJMoa2107519.") == {"doi:10.1056/nejmoa2107519"}


# ── 3. 日本語の句読点を巻き込まない ─────────────────────────

def test_japanese_punctuation_not_in_urls_or_dois():
    for tail in ["。", "）", "、", "」", "｜", "*", "`", "』", "】"]:
        t = f"資料 https://example.org/x{tail} と DOI 10.1000/abc{tail}続き"
        assert ln.extract_urls(t) == {"https://example.org/x"}, tail
        assert ln.extract_ids(t) == {"doi:10.1000/abc"}, tail
    # 入力と出力で同じ形に正規化される
    assert ln.extract_urls("（https://example.org/x）") == ln.extract_urls("https://example.org/x/")


# ── 4. 失敗した回は last_run を書かない ─────────────────────

def _env(monkeypatch, tmp_path, log=""):
    monkeypatch.setattr(ln, "ROOT", tmp_path)
    note = tmp_path / "note.md"
    note.write_text(note_with(log=log), encoding="utf-8")
    topic = {"slug": "t", "title": "T", "queries": ["q"], "note": "note.md"}
    cfg = {"interval_days": 7, "initial_lookback_days": 30, "max_per_run": 25}
    monkeypatch.setattr(ln, "esearch", lambda q, a, b, c=1000: [])
    monkeypatch.setattr(ln, "efetch", lambda ids: [])
    return topic, cfg, note


def test_failed_search_does_not_write_last_run(monkeypatch, tmp_path):
    topic, cfg, note = _env(monkeypatch, tmp_path)

    def boom(*a):
        raise OSError("down")
    monkeypatch.setattr(ln, "esearch", boom)
    state = {"t": {"last_run": "2026-06-01T00:00:00", "last_edat": "2026/06/01"}}
    ln.process_topic(topic, cfg, state, set(), dry_run=False, force=False, weave=False,
                     now=datetime(2026, 7, 1))
    assert state["t"]["last_run"] == "2026-06-01T00:00:00"
    assert ln.should_run(state["t"], 7, force=False, now=datetime(2026, 7, 2))  # 翌日また取り直す


def test_failed_fetch_does_not_write_last_run(monkeypatch, tmp_path):
    topic, cfg, note = _env(monkeypatch, tmp_path)
    monkeypatch.setattr(ln, "esearch", lambda q, a, b, c=1000: ["1"])

    def boom(ids):
        raise OSError("down")
    monkeypatch.setattr(ln, "efetch", boom)
    state = {}
    ln.process_topic(topic, cfg, state, set(), dry_run=False, force=False, weave=False,
                     now=datetime(2026, 7, 1))
    assert "last_run" not in state["t"]


# ── 5. 3回続けて失敗したら、収集の日だけ試す ────────────────

def test_weave_pauses_after_three_failures(monkeypatch, tmp_path, capsys):
    topic, cfg, note = _env(monkeypatch, tmp_path, log=pending_block("2026-11-01", ["111"]))
    calls = []

    def runner(p, **kw):
        calls.append(1)
        return sections()
    monkeypatch.setattr(ln, "run_claude", runner)
    state = {"t": {"last_run": "2026-12-06T03:00:00", "weave_fail_streak": 3,
                   "last_weave_try": "2026-12-06", "last_weave_error": "x"}}
    ln.process_topic(topic, cfg, state, set(), dry_run=False, force=False, weave=True,
                     now=datetime(2026, 12, 7))
    assert calls == []
    assert "weave paused after 3 failures" in capsys.readouterr().out
    # 収集のゲートが開いた日は試す
    ln.process_topic(topic, cfg, state, set(), dry_run=False, force=False, weave=True,
                     now=datetime(2026, 12, 13))
    assert len(calls) == 1 and state["t"]["weave_fail_streak"] == 0


def test_weave_pause_ignored_with_force(monkeypatch, tmp_path):
    topic, cfg, note = _env(monkeypatch, tmp_path, log=pending_block("2026-11-01", ["111"]))
    calls = []
    monkeypatch.setattr(ln, "run_claude", lambda p, **kw: calls.append(1) or sections())
    state = {"t": {"last_run": "2026-12-06T03:00:00", "weave_fail_streak": 5}}
    ln.process_topic(topic, cfg, state, set(), dry_run=False, force=True, weave=True,
                     now=datetime(2026, 12, 7))
    assert len(calls) == 1


# ── 6. 形の悪い識別子はリンクにしない ───────────────────────

EVIL_DOI = "10.1000/x) [evil](http://evil.example"


def test_bad_doi_and_pmid_make_no_links():
    e = {"pmid": "12a", "doi": EVIL_DOI, "title": "T", "authors": [], "journal": "J",
         "year": "2026", "abstract": "a"}
    block = ln.format_log_block([e], "2026-12-07")
    arrival = ln.format_arrival(e)
    for txt in (block, arrival):
        assert "evil.example" not in txt
        assert "doi.org" not in txt and "pubmed.ncbi" not in txt
    good = dict(e, pmid="123", doi="10.1000/OK.1")
    assert "https://doi.org/10.1000/OK.1" in ln.format_log_block([good], "2026-12-07")
    assert "https://pubmed.ncbi.nlm.nih.gov/123/" in ln.format_arrival(good)


def test_valid_ids_helper():
    assert ln.valid_pmid(" 123 ") == "123" and ln.valid_pmid("12a") == ""
    assert ln.valid_doi("10.1000/abc") == "10.1000/abc"
    assert ln.valid_doi(EVIL_DOI) == "" and ln.valid_doi("10.5/x") == ""


# ── 7. プロンプト: 作業そのものに触れない ───────────────────

def test_prompt_says_content_only():
    assert "収集件数" in ln.weave_prompt(note_with(), "T", "ja", "x")
    assert "number of papers collected" in ln.weave_prompt(note_with(), "T", "en", "x")


# ── 9. ⚠ の行の言い分け ────────────────────────────────────

def test_stale_warning_without_recorded_failure(monkeypatch, tmp_path, capsys):
    topic, cfg, note = _env(monkeypatch, tmp_path, log=pending_block("2026-11-01", ["111"]))
    ln.process_topic(topic, cfg, {"t": {"last_run": "2026-12-06T03:00:00"}}, set(),
                     dry_run=False, force=False, weave=False, now=datetime(2026, 12, 7))
    err = capsys.readouterr().err
    assert "⚠ [t] 1 blocks awaiting weave since 2026-11-01 — no failed attempt recorded" in err
    assert "last error: none" not in err
