"""v0.2 の「外から来た文」の掃除 (clean_external) の tests (2026-12-07)。"""
import sys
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
    e = {"pmid": "42", "doi": "10.1/x",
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
