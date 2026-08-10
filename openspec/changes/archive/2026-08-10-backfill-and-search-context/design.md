# Design: backfill-and-search-context

## Context

See proposal.md. Both features extend existing commands without changing defaults.

## Goals / Non-Goals

**Goals**: minimal, backwards-compatible extensions; consistent JSON shape; reuse of existing parsing helpers.
**Non-Goals**: regex search, fuzzy matching, or a new search engine.

## Decisions

**D1: `--date` handled at the capture layer.** `notes.add` gains an optional `date` parameter (a `datetime.date`); the CLI parses and validates the ISO string (via `date.fromisoformat`) before calling it. The daily-file heading for backfilled days uses that day's date, not today's.

**D2: Search returns structured results; CLI renders.** `search()` returns entries with the matched line plus `before`/`after` context slices (bounded by file edges). The CLI renders `file:line: line` + indented context lines, or JSON with keys `file`, `line`, `line`, `context`. `--json` output for no matches is `{"results": []}` and exits 0, consistent with the plain no-match behavior.

**D3: JSON field naming.** `file`, `line` (line number), `text` (matching line), `context` (list of surrounding lines) — flat and minimal; the summary command's `--json` shape is not affected.

## Risks / Trade-offs

- Context slicing on huge files is O(n) per match → Mitigation: context bounded by `--context N`; typical daily files are small.
- Number vs text fields could confuse consumers → Mitigation: explicit names `line` (number) and `text` (content), documented in README.

## Migration Plan

None — additive flags only.

## Open Questions

None.
