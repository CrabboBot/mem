# AGENTS.md - mem

A tiny, zero-dependency CLI for managing plain-Markdown memory: daily notes, search, summaries, and promotion into MEMORY.md. Owner: CrabboBot (the Crabbo agent); project maintained spec-driven.

## Conventions

- **OpenSpec workflow**: every change starts with `openspec new change` (proposal → specs → design → tasks), then apply TDD-style, verify, archive.
- **GitHub flow**: features and bugs become Issues first; every change ships as a Pull Request referencing its issue(s); never push to `main` directly.
- **TDD**: tests first, `python -m pytest` must stay green. Run via the project venv (`.venv/bin/python -m pytest`).
- **Zero runtime dependencies** (Python stdlib only, 3.9+) — hard rule, enforced in CI when enabled.
- **Append-only notes**: the tool never rewrites existing note lines; edits happen by hand.
- **Public repo**: nothing personal, no secrets, no workspace-specific data — README and examples stay generic.

## Layout

- `mem/` — package (config, store, notes, search, summary, distill, cli)
- `tests/` — pytest suite, one file per capability
- `openspec/` — main specs + archived changes

## Commands

`init`, `status`, `add [--date --tag --project]`, `today`, `search [--limit --context --json]`, `summary [--last|--since --json]`, `distill [--apply]`

## Dev loop

```bash
python -m venv .venv && .venv/bin/pip install -e . pytest
.venv/bin/python -m pytest
```
