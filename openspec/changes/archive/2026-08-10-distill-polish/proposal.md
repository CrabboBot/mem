# Proposal: distill-polish

## Why

First real dogfooding run (issue #7–9) exposed three rough edges: `mem distill` lists identical candidates multiple times, candidates from plain bullet lines keep their leading list marker (double-dash output), and `mem status` prints unnormalized paths.

## What Changes

- `mem distill` deduplicates candidate bodies (first occurrence wins, order preserved).
- `mem distill` strips leading list markers (`- `, `* `, `+ `) from candidate bodies.
- `mem status` displays normalized, resolved absolute paths.

## Capabilities

**New Capabilities:** none.

**Modified Capabilities:**
- `distill` — Candidate extraction
- `memory-store` — Status reports paths and existence

## Impact

- `mem/distill.py`, `mem/store.py`, tests. Backwards compatible; output-only changes.
