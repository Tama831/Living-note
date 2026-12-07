"""v0.2 の「外から来た文」の掃除 (clean_external) の tests (2026-12-07)。"""
import sys

import pytest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import living_notes_update as ln


def test_clean_external_removes_invisible_and_markup():
    raw = ("Ti​tle‮ \U000e0041x\x07\n\n  next   line <!-- LN:LOG:END --> "
           "[click](https://evil.example)﻿­")
    out = ln.clean_external(raw)
    for ch in ["​", "‮", "\U000e0041", "\x07", "﻿", "­", "\n"]:
        assert ch not in out
    assert "<!--" not in out and "-->" not in out
    assert "](" not in out and "[click] (https://evil.example)" in out
    assert "Title x next line LN:LOG:END" in out


def test_clean_external_truncates_and_handles_none():
    assert ln.clean_external(None) == ""
    assert ln.clean_external("a" * 10, 4) == "aaaa…"
    assert ln.clean_external("short", 10) == "short"


def test_format_log_block_cleans_all_external_fields():
    e = {"pmid": "42", "doi": "10.1000/x",
         "title": "Bad\n### heading <!-- LN:LOG:END -->",
         "authors": ["Ev​il A", "B](x)"],
         "journal": "J‮",
         "year": "2026",
         "abstract": "line one\n\n<!-- hidden -->line two",
         "conclusion": ""}
    block = ln.format_log_block([e], "2026-12-07")
    body = block.split("\n", 1)[1]
    assert "\n### " not in body
    assert "<!--" not in block and "​" not in block and "‮" not in block
    assert "](x)" not in block
    assert "抄録: line one hidden line two" in block
    e2 = dict(e, conclusion="Con​clusion <!-- x -->")
    assert "結論: Conclusion x" in ln.format_log_block([e2], "2026-12-07")
    # 台本が作るリンクは壊さない
    assert "PMID [42](https://pubmed.ncbi.nlm.nih.gov/42/)" in block


# ── D1 強化: 生の HTML・自動リンク・Markdown の記法 (2026-12-07 追加仕様) ──

import re

HOSTILE = ['<a href="http://evil.example">x</a>', "<img src=x onerror=y>", "<http://evil.example>"]


def _no_live_markup(text: str) -> None:
    assert not re.search(r"<[A-Za-z/!?]", text), text


@pytest.mark.parametrize("bad", HOSTILE)
def test_clean_external_neutralizes_tags_and_autolinks(bad):
    out = ln.clean_external(bad)
    _no_live_markup(out)
    assert "&lt;" in out


def test_clean_external_keeps_comparisons():
    assert ln.clean_external("p < 0.05 and age >65") == "p < 0.05 and age >65"
    assert ln.clean_external("<5% of cases") == "<5% of cases"


def test_clean_external_escapes_markdown():
    out = ln.clean_external("[x][y] **b** `code`")
    assert "][" not in out and "] [" in out
    assert "**" not in out and r"\*\*b\*\*" in out
    assert r"\`code\`" in out
    assert "[x]" in out  # 角括弧そのものは残す


@pytest.mark.parametrize("bad", HOSTILE)
def test_hostile_markup_in_log_block_and_arrivals(bad):
    e = {"pmid": "42", "doi": "10.1000/x", "title": "T " + bad, "authors": ["A " + bad],
         "journal": "J " + bad, "year": "2026", "abstract": "abs " + bad, "conclusion": "",
         "abstract_full": "RESULTS: " + bad}
    block = ln.format_log_block([e], "2026-12-07")
    body = block.replace("PMID [42](https://pubmed.ncbi.nlm.nih.gov/42/)", "").replace(
        "[DOI](https://doi.org/10.1000/x)", "")
    _no_live_markup(body)
    arrival = ln.format_arrival(e)
    _no_live_markup(arrival)
    # ログの文から作る新着（取り直しに失敗した道）も同じ
    note = ("---\nupdated: 2026-01-01\n---\n<!-- LN:SUMMARY:START -->\n-\n<!-- LN:SUMMARY:END -->\n"
            "<!-- LN:SYNTHESIS:START -->\nx\n<!-- LN:SYNTHESIS:END -->\n"
            "<!-- LN:BIB:START -->\nx\n<!-- LN:BIB:END -->\n"
            "<!-- LN:LOG:START -->\n### ⏳ 2026-12-01 収集分 (1件・織り待ち)\n\n- **raw " + bad
            + "** — X *J* (2020).\n<!-- LN:LOG:END -->\n")
    txt = ln.build_arrivals(ln.pending_blocks(note), fetcher=lambda ids: [])
    _no_live_markup(txt)
