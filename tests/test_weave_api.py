"""weave_api.py tests. No network and no real SDK: a fake `anthropic` module is injected."""
import io
import sys
import types
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import weave_api


class _Block:
    def __init__(self, text):
        self.type, self.text = "text", text


class _Msg:
    def __init__(self, text="answer", stop="end_turn", model="claude-sonnet-5-5"):
        self.content = [_Block(text)] if text is not None else []
        self.stop_reason, self.model = stop, model
        self.stop_details = types.SimpleNamespace(category="cbrn")
        self.usage = types.SimpleNamespace(input_tokens=1000, output_tokens=200,
                                           cache_creation_input_tokens=0, cache_read_input_tokens=0)


def install_fake(monkeypatch, msg=None, exc=None):
    seen = {}

    class APIStatusError(Exception):
        def __init__(self, status_code, message):
            self.status_code, self.message = status_code, message

    class APIConnectionError(Exception):
        pass

    class _Stream:
        def __enter__(self): return self
        def __exit__(self, *a): return False
        def get_final_message(self):
            if exc:
                raise exc
            return msg

    class _Messages:
        def stream(self, **kw):
            seen.update(kw)
            return _Stream()

    class Anthropic:
        def __init__(self, **kw):
            seen["client_kw"] = kw
            self.beta = types.SimpleNamespace(messages=_Messages())

    fake = types.SimpleNamespace(Anthropic=Anthropic, APIStatusError=APIStatusError,
                                 APIConnectionError=APIConnectionError)
    monkeypatch.setitem(sys.modules, "anthropic", fake)
    return seen, fake


def install_fake_with(monkeypatch, fake, exc):
    """Reuse the same fake module (so its exception classes match) but make the stream raise."""
    class _Stream:
        def __enter__(self): return self
        def __exit__(self, *a): return False
        def get_final_message(self): raise exc

    class Anthropic:
        def __init__(self, **kw):
            self.beta = types.SimpleNamespace(messages=types.SimpleNamespace(stream=lambda **k: _Stream()))

    fake.Anthropic = Anthropic


def run(monkeypatch, capsys, args=(), stdin="question"):
    monkeypatch.setattr(sys, "stdin", io.StringIO(stdin))
    rc = weave_api.main(list(args))
    cap = capsys.readouterr()
    return rc, cap.out, cap.err


def test_ok_prints_only_the_answer_and_usage_to_stderr(monkeypatch, capsys):
    seen, _ = install_fake(monkeypatch, _Msg("hello"))
    rc, out, err = run(monkeypatch, capsys)
    assert rc == 0 and out == "hello\n"
    assert "in=1000 out=200" in err
    assert seen["messages"] == [{"role": "user", "content": "question"}]
    assert "api_key" not in seen["client_kw"]  # key comes from the environment / ant auth


def test_sonnet_gets_fallback_haiku_does_not(monkeypatch, capsys):
    seen, _ = install_fake(monkeypatch, _Msg())
    run(monkeypatch, capsys)
    assert seen["fallbacks"] == "default" and seen["betas"] == [weave_api.FALLBACK_BETA]
    seen2, _ = install_fake(monkeypatch, _Msg(model="claude-haiku-5-5"))
    run(monkeypatch, capsys, ["--model", "claude-haiku-5-5", "--effort", "low", "--max-tokens", "100"])
    assert "fallbacks" not in seen2 and "betas" not in seen2
    assert seen2["output_config"] == {"effort": "low"} and seen2["max_tokens"] == 100


@pytest.mark.parametrize("msg", [_Msg("partial", stop="max_tokens"), _Msg("x", stop="refusal"),
                                 _Msg(None), _Msg("  \n")])
def test_unusable_answers_are_errors_with_empty_stdout(monkeypatch, capsys, msg):
    install_fake(monkeypatch, msg)
    rc, out, err = run(monkeypatch, capsys)
    assert rc == 1 and out == "" and err


def test_api_error_exits_1(monkeypatch, capsys):
    _, fake = install_fake(monkeypatch)
    install_fake_with(monkeypatch, fake, exc=fake.APIStatusError(400, "credit balance is too low"))
    rc, out, err = run(monkeypatch, capsys)
    assert rc == 1 and out == "" and "credit balance is too low" in err


def test_empty_stdin_is_rc2(monkeypatch, capsys):
    install_fake(monkeypatch, _Msg())
    rc, out, err = run(monkeypatch, capsys, stdin="  ")
    assert rc == 2 and out == ""


def test_missing_sdk_is_rc3(monkeypatch, capsys):
    monkeypatch.setitem(sys.modules, "anthropic", None)
    rc, out, err = run(monkeypatch, capsys)
    assert rc == 3 and "pip install anthropic" in err


def test_default_cap_and_thinking_off(monkeypatch, capsys):
    seen, _ = install_fake(monkeypatch, _Msg())
    run(monkeypatch, capsys)
    assert seen["max_tokens"] == 128000 and "thinking" not in seen
    seen2, _ = install_fake(monkeypatch, _Msg())
    run(monkeypatch, capsys, ["--thinking", "off"])
    assert seen2["thinking"] == {"type": "between_tools"}
    seen3, _ = install_fake(monkeypatch, _Msg(model="claude-opus-5-5"))
    rc, _, err = run(monkeypatch, capsys, ["--model", "claude-opus-5-5", "--thinking", "off"])
    assert rc == 0 and "thinking" not in seen3 and "keeps thinking" in err
