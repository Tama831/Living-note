"""DOI の形の確認と、括弧を1段だけ認める拾い方の tests (2026-12-07)。"""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import fulltext_fetch as ff
import living_notes_update as ln
from test_weave_v02 import note_with, sections

LANCET = "10.1016/S0140-6736(20)30183-5"
BAD = ["10.1000/x)[evil](http://evil.example)", "10.1000/x[evil]", "10.1000/x|y",
       "10.1000/x*y", "10.1000/x(y"]


def _entry(doi, pmid="123"):
    return {"pmid": pmid, "doi": doi, "title": "T", "authors": [], "journal": "J",
            "year": "2026", "abstract": "a"}


def test_valid_doi_keeps_lancet_style():
    assert ln.valid_doi(LANCET) == LANCET


@pytest.mark.parametrize("bad", BAD + ["10.1000/x)y(", "10.1000/x y", "10.1000/x<y>", "10.1000/x\"y"])
def test_valid_doi_rejects(bad):
    assert ln.valid_doi(bad) == ""


@pytest.mark.parametrize("bad", BAD)
def test_bad_doi_makes_no_link_in_log_or_arrivals(bad):
    for txt in (ln.format_log_block([_entry(bad)], "2026-12-07"), ln.format_arrival(_entry(bad))):
        assert "doi.org" not in txt
        assert "evil.example" not in txt


def test_lancet_doi_link_round_trip():
    block = ln.format_log_block([_entry(LANCET)], "2026-12-07")
    link = f"[DOI](https://doi.org/{LANCET})"
    assert link in block
    note = note_with(log=block)
    b = ln.pending_blocks(note)[0]
    assert b["dois"] == [LANCET.lower()]
    assert "doi:" + LANCET.lower() in ln.extract_ids(note)
    assert ln.extract_urls(link) == {f"https://doi.org/{LANCET}".lower()}
    assert ff.extract_refs(block) == [{"pmid": "123", "doi": LANCET.lower()}]
    # apply_weave: 同じリンクを BIB に持つ返事は通る
    heads = [b["heading"]]
    new, reason = ln.apply_weave(note, sections(bib="1. Lancet PMID [123](https://pubmed.ncbi.nlm.nih.gov/123/) " + link),
                                 heads, "2026-12-07", "ja")
    assert new is not None, reason


def test_lancet_doi_counts_as_seen(monkeypatch, tmp_path):
    monkeypatch.setattr(ln, "ROOT", tmp_path)
    note = tmp_path / "note.md"
    note.write_text(note_with(bib=f"1. x [DOI](https://doi.org/{LANCET})"), encoding="utf-8")
    topic = {"slug": "t", "queries": ["q"], "note": "note.md"}
    monkeypatch.setattr(ln, "esearch", lambda q, a, b, c=1000: ["999"])
    monkeypatch.setattr(ln, "efetch", lambda ids: [_entry(LANCET.lower(), pmid="999")])  # efetch は小文字で返す
    n = ln.process_topic(topic, {}, {}, set(), dry_run=False, force=True, weave=False)
    assert n == 0  # DOI でノート済み


def test_markdown_closing_paren_stops_match():
    assert ln.extract_ids("[DOI](https://doi.org/10.1000/abc)") == {"doi:10.1000/abc"}
    assert ln.extract_urls("[x](https://example.org/a_(b)/c)") == {"https://example.org/a_(b)/c"}
    assert ln.extract_urls("[x](https://example.org/a)") == {"https://example.org/a"}
