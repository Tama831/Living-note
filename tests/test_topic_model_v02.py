"""トピックごとの weave_model (0.2.1・2026-12-07)。設定全体の指定より優先する。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import living_notes_update as ln


def _models(monkeypatch):
    seen = []
    monkeypatch.setattr(ln, "run_claude", lambda prompt, **kw: seen.append(kw.get("model")) or "out")
    return seen


def test_topic_model_overrides_config(monkeypatch):
    seen = _models(monkeypatch)
    ln._runner_from_cfg({"weave_model": "big"}, {"slug": "t", "weave_model": "small"})("p")
    assert seen == ["small"]


def test_config_model_used_when_topic_has_none(monkeypatch):
    seen = _models(monkeypatch)
    ln._runner_from_cfg({"weave_model": "big"}, {"slug": "t"})("p")
    ln._runner_from_cfg({"weave_model": "big"})("p")
    ln._runner_from_cfg({}, {"slug": "t"})("p")
    assert seen == ["big", "big", None]
