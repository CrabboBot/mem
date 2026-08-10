# Proposal: backfill-and-search-context

## Why

Two small ergonomic gaps surfaced in daily use. (1) Notes for past days can't be captured — `mem add` always writes to today's file, so backfilling a note for yesterday means hand-editing. (2) `mem search` shows only the matching line, which is often useless without context, and there is no machine-readable output for scripts.

## What Changes

- `mem add` gains `--date YYYY-MM-DD` to append to a specific day's file (defaults to today).
- `mem search` gains `--context <n>` (surrounding lines per match) and `--json` (machine-readable results).
- `--context` and `--json` compose: JSON includes the context lines.

## Capabilities

**New Capabilities:** none.

**Modified Capabilities:**
- `capture` — Add appends a timestamped note to today's file (extended with `--date`)
- `search` — Search across daily notes and MEMORY.md (extended with context and JSON)

## Impact

- `mem/notes.py` (target-date support), `mem/search.py` + `mem/cli.py` (context/JSON), tests.
- Backwards compatible: default behavior unchanged.
