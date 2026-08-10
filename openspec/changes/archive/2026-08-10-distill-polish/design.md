# Design: distill-polish

## Context

See proposal.md. All three fixes are output-side normalization; no data model changes.

## Goals / Non-Goals

**Goals**: deterministic, clean output from real-world notes.
**Non-Goals**: changing what counts as a candidate, or MEMORY.md promotion semantics.

## Decisions

**D1: Dedupe on normalized body.** `candidates()` keeps an ordered dict keyed by the normalized body (whitespace-collapsed, casefolded — same normalization used for MEMORY.md exclusion). First occurrence wins; later duplicates are skipped.

**D2: Marker strip after timestamp strip.** The existing timestamp regex is applied first, then a leading list-marker regex (`^[-*+]\s+`) is removed from the remainder. A line that had a timestamp (`- 2026-08-10T... - text`) is unaffected because the timestamp strip consumes the marker.

**D3: Status normalization.** `status_lines()` displays `path.resolve()` (absolute, `..` collapsed, symlinks resolved) while existence checks still use the raw path object.

## Risks / Trade-offs

- `resolve()` follows symlinks; a config using symlinks will display the target path → acceptable, more honest output.
- Dedupe is per-run (not persisted) → repeated runs re-propose the same body only if it never reached MEMORY.md; unchanged semantics.

## Migration Plan

None — output-only changes.

## Open Questions

None.
