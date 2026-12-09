# Changelog

## Unreleased

- `weave_api.py`: `--max-tokens` defaults to 128000 and a `--thinking off` option is added (Sonnet 5.5, effort high or
  below). Each weave rewrites the whole bibliography, so a long note needs a long answer: a 160k-character note took
  about 55k output tokens and with thinking on it hit the old 64k cap. With the new 128k cap the default (thinking on) weaves it for about $0.90;
  `--thinking off` costs about $0.72 but may lower the quality of the synthesis.
- New: weave through the Anthropic Messages API instead of `claude -p`. `scripts/weave_api.py` is a
  `weave_command` (prompt on stdin, only the answer on stdout; refusal, cut-off and empty answers are
  errors, so a partial weave is never written). It uses the official `anthropic` package, needed by that one
  script only (`requirements-api.txt`); the rest stays standard-library only. Authenticate with
  `ANTHROPIC_API_KEY` or `ant auth login`. Why: the input is only as long as the prompt (weaving 25 papers:
  about 19k input and 10k output tokens, about $0.14 at list price), and it runs on Console prepaid credit.
  See the README section "Weaving with an API key" and `config/weave-api.example.json`. The default weaver
  is unchanged.

## 0.2.1 — 2026-12-07

- A topic can set its own `"weave_model"`; it wins over the config-wide one. Why: some models
  decline some subjects (for example dangerous pathogens), and the place to fix that is the model
  for that one topic, not the wording of the prompt. The clearer error message in 0.2.0 is what
  made such a refusal visible.

## 0.2.0 — 2026-12-07

### Why

In the author's own instance, **4 of 5 live notes went for up to three months without being re-woven, and
nobody noticed.** New papers kept arriving (⏳), so every weekly commit looked alive. The causes:

- Three hand-seeded notes named their bibliography anchor `LN:REFS` instead of `LN:BIB`. The
  output check could never pass, so every weave was run and then thrown away.
- The weaver had to rewrite the **whole note**, arrivals log included. Once a note grew past
  ~100 KB, the weave timed out or was cut off.
- A failed weave was only retried when new papers arrived, and failures were not shown anywhere.
- Separately, every PubMed search stopped at 100 results without looking at the real count, so a
  busy topic silently lost papers.

### What changed

**Weaving**
- The weaver now returns **only three sections** (Five-line summary, Synthesis, Bibliography).
  The script inserts them, flips ⏳ to ✅, updates `updated:` and keeps the log. The note shape and
  the eight anchors are unchanged.
- Notes are checked before anything is written: missing, duplicated or misordered anchors stop
  that topic (with a hint for `LN:REFS`); other topics continue.
- The weaver gets the full abstracts of the ⏳ papers (re-fetched from PubMed, up to 4,000
  characters each), oldest first, up to `max_weave_entries` (default 50) papers per weave.
- The weaver's reply is rejected if a section is missing or empty, if it contains a PMID, DOI or
  link that was not in the input, if a bibliography ID disappears, if a long synthesis shrinks by
  more than half, or if your own `<!-- ... -->` comments change.
- ⏳ blocks are retried every day (once a day per topic), even when the collection gate is
  closed. `--force` skips both limits.
- After three failed weaves in a row, the daily retry pauses and the weave is only tried on
  collection days, until one succeeds (`--force` still tries at once).
- Failures are visible: a `⚠ [slug] N blocks awaiting weave since … — last error: …` line on every
  run, new `--status` fields (`pending_blocks`, `pending_since`, `note_problems`, `last_weave_ok`,
  `last_weave_error`), and a final `done: N new; M topic(s) with problems` line. The exit code is
  still 0 (1 only when the config file is missing).
- New `--apply-weave SLUG [FILE]` (or `-` for stdin) applies a hand-made weave with the same checks.

**The weaver process**
- The default `claude` runs with no tools, no MCP servers, no slash commands and no saved session,
  from an empty temporary folder, with the prompt on stdin. Older CLIs that lack these flags fail
  with a message instead of running with tools.
- New config keys: `weave_timeout` (default 1800 s), `weave_stdin`, `weave_model`.
- Error messages never contain the prompt; a non-zero exit shows the ends of stderr and stdout.

**Collection**
- PubMed searches page through results up to `search_cap` (default 1000) and warn when a query
  matches more. `hits=` now shows the real count (one topic's first window matched 380 papers,
  where v0.1 had only looked at the first 100).
- The first search window's start is fixed until the first complete run; a failed search no
  longer moves the window forward; the 7-day gate compares dates, so the weekday no longer drifts.
- HTTP retries on 429 / 5xx / network errors. Requests carry `tool=living-note`, plus `NCBI_EMAIL`
  and `NCBI_API_KEY` when set.
- A missing config file is reported (exit 1); one topic's error no longer stops the others.
- A run whose search or fetch failed does not record `last_run`, so the next daily start retries.
- PMIDs and DOIs are shape-checked before any link is built.
- Titles, authors, journals and abstracts are cleaned before they reach the note or the weaver
  (invisible characters, HTML comments, raw HTML, autolinks, link syntax, `*` and backticks).
- The log snippet shows the abstract's conclusion when there is one.

**Full texts (`fulltext_fetch.py`)**
- The Unpaywall email is URL-encoded, downloads are http(s) only and capped at 50 MB, and a
  missing `pdftotext` prints install hints instead of a traceback.

### Upgrading from 0.1

- **Your own `weave_command` wrapper keeps working** — it still receives the prompt as its last
  argument. Add `"weave_stdin": true` if you would rather read it from stdin. Your wrapper will now
  be asked for three sections instead of a whole note; it does not need to change.
- **Manual weaving**: instead of overwriting the note with the AI's reply, save the reply and run
  `--apply-weave SLUG reply.md`.
- **If a note uses `<!-- LN:REFS:START -->` / `<!-- LN:REFS:END -->`, rename them to `LN:BIB`.**
  The run tells you which notes need it.
- Expect a few extra daily weave attempts while old ⏳ backlogs are worked off.
