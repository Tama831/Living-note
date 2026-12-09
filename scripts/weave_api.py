#!/usr/bin/env python3
"""weave_api.py — weave through the Anthropic Messages API instead of `claude -p`.

A drop-in `weave_command` for living_notes_update.py: the prompt arrives on stdin, only the
final answer goes to stdout, everything else goes to stderr. Exit 0 = a complete answer;
any other exit code = nothing usable (a refusal, a cut-off or an empty answer is an error,
so a half-finished weave is never written into a note).

Why: `claude -p` loads Claude Code's own instructions on every call, so the input is far larger
than the question. Here the input is just the question, and it runs on API credit (Console).

Setup:  pip install anthropic          (needed by THIS script only; the rest of the repo stays
                                        standard-library only)
Auth:   export ANTHROPIC_API_KEY=...   or sign in once with `ant auth login` (the SDK picks it up)

config/living-notes.json:
  "weave_command": [".venv/bin/python", "scripts/weave_api.py", "--model", "claude-sonnet-5-5"],
  "weave_stdin": true

Options: --model (default claude-sonnet-5-5) --effort {low,medium,high,xhigh,max}
         --max-tokens (default 128000), --thinking adaptive|off
"""
from __future__ import annotations

import argparse
import os
import sys

FALLBACK_BETA = "server-side-fallback-2026-07-01"
# Models that may carry the server-side fallback (Haiku 5.5 does not).
FALLBACK_MODELS = {"claude-fable-5-2", "claude-fable-5-1", "claude-opus-5-5", "claude-opus-5",
                   "claude-sonnet-5-5"}
# USD per 1M tokens (list price): input, output. For the stderr estimate only.
PRICES = {
    "claude-opus-5-5": (4, 20),
    "claude-sonnet-5-5": (2, 10),
    "claude-sonnet-5": (2, 10),
    "claude-haiku-5-5": (0.1, 0.5),
}


def err(msg: str) -> None:
    print(f"[weave_api] {msg}", file=sys.stderr, flush=True)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="weave_api", allow_abbrev=False,
                                 description="Read a prompt on stdin, print the model's answer.")
    ap.add_argument("--model", default="claude-sonnet-5-5")
    ap.add_argument("--effort", choices=["low", "medium", "high", "xhigh", "max"])
    # A weave rewrites SUMMARY + SYNTHESIS + the whole BIB, so a long note means a long answer
    # (2026-12-09: a 160k-character note took ~55k output tokens). Stream it with room to spare.
    ap.add_argument("--max-tokens", type=int, default=128000)
    ap.add_argument("--thinking", choices=["adaptive", "off"], default="adaptive",
                    help="off = write without thinking (claude-sonnet-5-5 at effort high or below only); "
                         "cheaper for long notes")
    try:
        a = ap.parse_args(argv)
    except SystemExit as e:
        return 2 if e.code else 0
    prompt = sys.stdin.read()
    if not prompt.strip():
        err("empty prompt (it must arrive on stdin: set \"weave_stdin\": true)")
        return 2
    try:
        import anthropic
    except ImportError:
        err("the 'anthropic' package is missing: pip install anthropic")
        return 3

    kw: dict = {"model": a.model, "max_tokens": a.max_tokens,
                "messages": [{"role": "user", "content": prompt}]}
    if a.effort:
        kw["output_config"] = {"effort": a.effort}
    if a.thinking == "off":
        if a.model == "claude-sonnet-5-5" and a.effort not in ("xhigh", "max"):
            kw["thinking"] = {"type": "between_tools"}
        else:
            err(f"--thinking off works only with claude-sonnet-5-5 at effort high or below; {a.model} keeps thinking")
    if a.model in FALLBACK_MODELS:
        kw["betas"] = [FALLBACK_BETA]
        kw["fallbacks"] = "default"
    try:
        # No explicit key: the SDK reads ANTHROPIC_API_KEY, or the profile from `ant auth login`.
        client = anthropic.Anthropic(timeout=600.0, max_retries=2)
        with client.beta.messages.stream(**kw) as s:
            msg = s.get_final_message()
    except anthropic.APIStatusError as e:
        err(f"API error {e.status_code}: {str(e.message)[:300]}")
        return 1
    except anthropic.APIConnectionError as e:
        err(f"could not connect: {type(e).__name__}")
        return 1
    except Exception as e:  # noqa: BLE001 — typically "no credentials" from the SDK
        err(f"{type(e).__name__}: {str(e)[:300]} — set ANTHROPIC_API_KEY or run `ant auth login`")
        return 3

    u = msg.usage
    tin = (getattr(u, "input_tokens", 0) or 0) + (getattr(u, "cache_creation_input_tokens", 0) or 0) \
        + (getattr(u, "cache_read_input_tokens", 0) or 0)
    tout = getattr(u, "output_tokens", 0) or 0
    served = getattr(msg, "model", a.model)
    if msg.stop_reason == "refusal":
        cat = getattr(getattr(msg, "stop_details", None), "category", None)
        err(f"the model declined ({cat}) — try another model for this topic")
        return 1
    if msg.stop_reason == "max_tokens":
        err(f"cut off at the {a.max_tokens}-token limit — not returning a partial answer")
        return 1
    text = "".join(b.text for b in msg.content if getattr(b, "type", "") == "text").strip()
    if not text:
        err("the answer was empty")
        return 1
    sys.stdout.write(text + "\n")
    p = PRICES.get(served)
    cost = f" ~${(tin * p[0] + tout * p[1]) / 1e6:.3f} at list price" if p else ""
    err(f"ok model={served} in={tin} out={tout}{cost}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
