"""v0.2 の織り手の呼び方 (run_claude) の tests (2026-12-07)。subprocess は差し替える。"""
import subprocess
import sys
import traceback
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import living_notes_update as ln

PROMPT = "SECRET-PROMPT " * 50


class Done:
    def __init__(self, rc=0, out="woven", err=""):
        self.returncode, self.stdout, self.stderr = rc, out, err


def _capture(monkeypatch, result=None, exc=None):
    calls = []

    def fake_run(argv, **kw):
        calls.append((argv, kw))
        if exc is not None:
            raise exc
        return result or Done()
    monkeypatch.setattr(ln.subprocess, "run", fake_run)
    return calls


def _fake_claude(monkeypatch, tmp_path):
    binary = tmp_path / "claude"
    binary.write_text("#!/bin/sh\n")
    monkeypatch.setattr(ln, "CLAUDE_CANDIDATES", [str(binary)])
    return str(binary)


def test_default_claude_no_tools_stdin_tempdir(monkeypatch, tmp_path):
    binary = _fake_claude(monkeypatch, tmp_path)
    calls = _capture(monkeypatch)
    assert ln.run_claude(PROMPT, timeout=77, model="opus", env={"X": "1"}) == "woven"
    argv, kw = calls[0]
    assert argv[0] == binary
    for flag in ["-p", "--strict-mcp-config", "--disable-slash-commands", "--no-session-persistence"]:
        assert flag in argv
    assert argv[argv.index("--output-format") + 1] == "text"
    assert argv[argv.index("--tools") + 1] == ""
    assert argv[argv.index("--model") + 1] == "opus"
    assert not any("SECRET-PROMPT" in a for a in argv)  # 位置引数にプロンプトを置かない
    assert argv.index("--model") < argv.index("--tools")
    assert kw["input"] == PROMPT
    assert kw["timeout"] == 77
    assert kw["env"] == {"X": "1"}
    assert kw["cwd"] != str(ln.ROOT)
    assert not Path(kw["cwd"]).exists()  # 使い捨ての一時フォルダ（終わったら消える）


def test_default_claude_without_model(monkeypatch, tmp_path):
    _fake_claude(monkeypatch, tmp_path)
    calls = _capture(monkeypatch)
    ln.run_claude(PROMPT)
    assert "--model" not in calls[0][0]
    assert calls[0][1]["timeout"] == 1800  # 既定の時間切れ


def test_old_claude_unknown_option_fails_loudly(monkeypatch, tmp_path):
    _fake_claude(monkeypatch, tmp_path)
    _capture(monkeypatch, Done(rc=1, out="", err="error: unknown option '--strict-mcp-config'"))
    with pytest.raises(RuntimeError) as ei:
        ln.run_claude(PROMPT)
    msg = str(ei.value)
    assert "update claude" in msg and "weave_command" in msg


def test_weave_command_argv_and_stdin(monkeypatch):
    calls = _capture(monkeypatch)
    ln.run_claude("P", cmd=["gemini", "-p"])
    argv, kw = calls[0]
    assert argv == ["gemini", "-p", "P"] and kw["cwd"] == str(ln.ROOT)
    assert kw.get("input") is None
    ln.run_claude("P", cmd=["gemini", "-p"], use_stdin=True)
    argv, kw = calls[1]
    assert argv == ["gemini", "-p"] and kw["input"] == "P"


def test_weave_command_oserror_suggests_stdin(monkeypatch):
    _capture(monkeypatch, exc=OSError(7, "Argument list too long"))
    with pytest.raises(RuntimeError) as ei:
        ln.run_claude(PROMPT, cmd=["gemini", "-p"])
    assert "weave_stdin" in str(ei.value)
    assert "SECRET-PROMPT" not in "".join(traceback.format_exception(ei.value))


def test_timeout_message_without_prompt(monkeypatch, tmp_path):
    _fake_claude(monkeypatch, tmp_path)
    _capture(monkeypatch, exc=subprocess.TimeoutExpired(["claude", PROMPT], 5))
    with pytest.raises(RuntimeError) as ei:
        ln.run_claude(PROMPT, timeout=5)
    assert str(ei.value) == "weave LLM timed out after 5s"
    assert "SECRET-PROMPT" not in "".join(traceback.format_exception(ei.value))


def test_nonzero_exit_shows_both_tails(monkeypatch):
    _capture(monkeypatch, Done(rc=2, out="o" * 1000 + "OUT-END", err="e" * 1000 + "ERR-END"))
    with pytest.raises(RuntimeError) as ei:
        ln.run_claude(PROMPT, cmd=["x"])
    msg = str(ei.value)
    assert "rc=2" in msg and "OUT-END" in msg and "ERR-END" in msg
    assert "o" * 301 not in msg and "e" * 301 not in msg
    assert "SECRET-PROMPT" not in msg


def test_run_claude_positional_compat(monkeypatch):
    calls = _capture(monkeypatch)
    ln.run_claude("P", 30, ["x"])  # 外から import して呼んでいる形
    assert calls[0][1]["timeout"] == 30
