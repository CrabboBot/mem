# Proposal: add-mem-cli

## Why

The agent's memory is a set of plain Markdown files (`memory/YYYY-MM-DD.md` daily notes, `MEMORY.md` long-term memory) plus small JSON state files (e.g. heartbeat check state). Finding, capturing, summarizing, and promoting information in these files is currently done with ad-hoc greps and hand-editing, and the conventions (filename patterns, tag formats, distillation rules) exist only in the agent's head — which resets every session. A small CLI makes the workflows persistent, discoverable, and testable.

## What Changes

- New `mem` command-line tool (Python, single entry point) with subcommands:
  - `mem init` — create the memory directory structure and a config file
  - `mem add` — append a timestamped, optionally tagged note to today's daily file
  - `mem today` — print today's note file (or create it)
  - `mem search` — search across daily notes and MEMORY.md with context
  - `mem summary` — summarize recent notes grouped by day and tag/project
  - `mem distill` — propose MEMORY.md additions from recent daily notes (dry-run by default, `--apply` to write)
  - `mem status` — show configured paths and state
- Config via file (JSON) with `--dir`/`--memory-dir` overrides and `MEM_DIR` env var.
- No external runtime dependencies beyond the Python standard library and `pytest` for tests.
- No network calls, no LLM calls, no personal data baked in — the tool operates on whatever directory it is pointed at.

## Capabilities

**New Capabilities:**

- `memory-store` — paths, config resolution, init, status, and file layout conventions (daily files, MEMORY.md, state files).
- `capture` — `mem add` and `mem today`: writing timestamped notes into the correct daily file.
- `search` — `mem search`: finding notes across the memory directory.
- `summarize` — `mem summary`: per-day and per-tag aggregation of recent notes.
- `distill` — `mem distill`: candidate extraction from daily notes, deduplication against MEMORY.md, preview/apply.

**Modified Capabilities:** none.

## Impact

- New standalone repository `CrabboBot/mem` (public).
- New Python package with a console script; no changes to existing projects or systems.
- The agent's own workspace memory will use the tool, but the tool itself is path-agnostic and contains no workspace-specific data.
