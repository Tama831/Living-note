# Setup — for people who run it themselves

> 🇯🇵 日本語版: [setup.ja.md](setup.ja.md)
>
> Physical requirements, the operational schedule, and weaver LLM options with real billing facts
> and measurements live in [operations.md](operations.md).

## What you need

- Python 3.10+ (no dependencies — standard library only). Linux usually has it; on macOS the Command Line Tools python is 3.9, so install a newer one (`brew install python`). Check with `python3 --version`
- To automate the weave (the AI rewrite of the note): an LLM CLI
  - Default: the `claude` command from [Claude Code](https://claude.com/claude-code)
  - Swap in any CLI via `"weave_command"` in the config (e.g. `["gemini", "-p"]`). The no-tools
    sandbox applies to the **default weaver only** — with your own `weave_command`, turn off tools
    and MCP servers on that CLI's side, and use `"weave_stdin": true` for long prompts (Linux caps
    one argument at 128 KB)
  - **Works without one** — run collection with `--no-weave` and weave manually (below)
- For the full-text layer: `pdftotext` (macOS: `brew install poppler` / Ubuntu: `sudo apt install poppler-utils`)

## Initial configuration

```bash
cp config/living-notes.example.json config/living-notes.json
cp notes/template.md notes/my-topic.md   # file name should match the slug
```

Edit `config/living-notes.json`:

| Key | Meaning |
|---|---|
| `topics[].slug` | topic identifier (lowercase, hyphens), e.g. `my-topic` |
| `topics[].title` | the topic's display name, used in the weave prompt |
| `topics[].queries` | PubMed query. Tags like `[Title]` and `systematic[sb]` work |
| `topics[].note` | note path (repo-relative) |
| `interval_days` | run-interval gate (default 7 — call it daily, it works weekly) |
| `initial_lookback_days` | how far the first run looks back (default 180) |
| `max_per_run` | per-run intake cap (default 25). Overflow is never lost — it carries to the next run |
| `dedupe_sources` | your reference lists (.bib / .jsonl). Drop a Paperpile/Zotero export here and papers you already own are never re-imported; also feeds library mode |
| `topics[].mode` | `latest` (default, PubMed arrivals) / `library` (only your own collection) / `both`. See README "Connect your reference manager" |
| `topics[].library_query` | what to pick from your library (regex over titles + keywords). Write it in English for English-language papers |
| `topics[].lang` | `ja` (default) / `en` — write `"en"` for an English note; `en` uses `notes/template.md` conventions and switches the weave prompt and log labels to English |
| `library_sources` | only if you want library-mode sources separate from dedupe (defaults to dedupe_sources) |
| `weave_command` | weaver LLM CLI, e.g. `["gemini", "-p"]` — the prompt is appended as the last argument (default: `claude -p` without tools, prompt on stdin) |
| `weave_stdin` | `true` = pass the prompt to `weave_command` on stdin instead (for long prompts; default `false`) |
| `weave_timeout` | seconds before a weave is abandoned and retried the next day (default 1800) |
| `weave_model` | model name passed to the default `claude` as `--model` (default: the CLI's own default). A topic can carry its own `weave_model`, which wins over this one |
| `max_weave_entries` | papers per weave, oldest ⏳ first; the rest wait for the next day (default 50, `0` = all) |
| `search_cap` | most PubMed results read per query per run (default 1000). Above it the run prints a warning — narrow the query or raise the cap |

Environment variables (optional): `NCBI_EMAIL` and `NCBI_API_KEY` are sent to PubMed E-utilities
when set (NCBI asks heavy users to identify themselves; an API key also raises the rate limit).
The script always sends `tool=living-note`.

## Running

```bash
python3 scripts/living_notes_update.py --dry-run --force   # rehearsal: see what would be collected
python3 scripts/living_notes_update.py --force             # first real run (collect + weave)
python3 scripts/living_notes_update.py --status            # state check
```

### Weaving manually (no LLM CLI)

```bash
python3 scripts/living_notes_update.py --topic my-topic --force --no-weave   # collection only
python3 scripts/living_notes_update.py --print-weave-prompt my-topic > prompt.txt   # save the prompt to a file
# paste prompt.txt into ChatGPT / Claude / Gemini and save the reply as reply.md
python3 scripts/living_notes_update.py --apply-weave my-topic reply.md   # or - for stdin
```

The reply should be exactly the three sections the prompt asks for. `--apply-weave` inserts them, flips ⏳ to ✅ and
applies the same checks as the automatic weave; a rejected reply changes nothing.

### Pausing and resuming

```bash
python3 scripts/living_notes_update.py --sleep my-topic   # 🛏️ stop collecting (the note remains)
python3 scripts/living_notes_update.py --wake my-topic    # 🟢 resume
```

## Scheduling

The script carries its own 7-day gate, so **calling it once a day** gives you weekly operation.

cron and launchd do **not** inherit your interactive shell's `PATH` or environment variables
(`UNPAYWALL_EMAIL`, `NCBI_EMAIL`, `NCBI_API_KEY`) — set what you need in the job itself. The default
`claude` weaver is also looked up at absolute paths (`~/.local/bin`, `/opt/homebrew/bin`,
`/usr/local/bin`), but `pdftotext` and your own `weave_command` need to be on `PATH`.

**Linux (cron)**:
```
PATH=/usr/local/bin:/usr/bin:/bin
# NCBI_EMAIL=you@example.com
30 21 * * * cd /path/to/Living-note && python3 scripts/living_notes_update.py >> ~/living-note.log 2>&1
```

**macOS (launchd)** — `~/Library/LaunchAgents/com.example.living-note.plist`:
```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
  <key>Label</key><string>com.example.living-note</string>
  <key>ProgramArguments</key><array>
    <!-- the absolute path from `which python3` (must be 3.10+; /usr/bin/python3 may be 3.9) -->
    <string>/opt/homebrew/bin/python3</string>
    <string>/path/to/Living-note/scripts/living_notes_update.py</string>
  </array>
  <key>WorkingDirectory</key><string>/path/to/Living-note</string>
  <key>EnvironmentVariables</key><dict>
    <key>PATH</key><string>/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin</string>
    <!-- optional: <key>NCBI_EMAIL</key><string>you@example.com</string> -->
  </dict>
  <key>StartCalendarInterval</key>
  <dict><key>Hour</key><integer>21</integer><key>Minute</key><integer>30</integer></dict>
  <key>StandardOutPath</key><string>/tmp/living-note.log</string>
  <key>StandardErrorPath</key><string>/tmp/living-note.log</string>
</dict></plist>
```
```bash
launchctl load ~/Library/LaunchAgents/com.example.living-note.plist
```

## Full-text layer (optional)

Fetches **legal open-access versions only** of the papers in a note's bibliography and converts
them to text. No paywall circumvention.

```bash
export UNPAYWALL_EMAIL=you@example.com   # Unpaywall API user identification (no signup, no auth)
python3 scripts/fulltext_fetch.py --note notes/my-topic.md
```

Texts accumulate in `data/fulltext/` (**gitignored** — copyrighted content never gets pushed to a
public repo) for grep and AI-session reading — "answers from my own corpus".
How many papers are retrievable as open access varies a lot by field.

## Tests

```bash
python3 -m pytest tests/ -q   # no network required
```

pytest is the only piece outside the standard library (not needed for the pipeline itself):
inside a virtual environment `python3 -m pip install pytest`, or `brew install pytest` (macOS) /
`sudo apt install python3-pytest` (Debian & Ubuntu)

## Verification note (2026-08-07, v0.1)

This records the v0.1 verification. For what v0.2 has (and has not) been run through, see
"Verified environments" in the [README](../README.md).

This document was reproduced end-to-end on a clean Debian 12 LXC: apt prerequisites → clone →
tests → dry run → `--no-weave` collection → cron registration (real firing confirmed) →
`weave_command` swap. Weavers verified: claude (default) and a Gemini wrapper. The fail-soft
path — weave pending (⏳) while collection continues in an LLM-less environment — was also
observed in practice.
