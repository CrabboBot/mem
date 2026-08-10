# Design: add-mem-cli

## Context

See proposal.md — Why. The tool must be a small, dependency-free CLI operating on a configurable directory of Markdown memory files (daily notes + MEMORY.md). It will be published as a public repo, so it must be generic: no personal data, no assumptions about any specific user's layout beyond documented conventions.

## Goals / Non-Goals

**Goals**
- Zero runtime dependencies (Python stdlib only), testable with pytest.
- Generic and path-agnostic: works on any memory directory, including the agent's own workspace layout via config.
- Deterministic, auditable behavior: every write is an append or a preview-then-append.

**Non-Goals**
- Semantic/vector search, LLM summarization, or any network calls.
- A daemon, watch mode, or sync with the OpenClaw platform.
- Editing or rewriting existing notes in place (append-only except init).

## Decisions

**D1: Python stdlib + argparse, packaged with pyproject.toml.**
No click/typer/rich — zero install friction, trivially auditable, easy for CI. Console script `mem` via `[project.scripts]`. Alternatives considered: Go/Rust binaries (overkill for a file tool), shell script (arg parsing and tests get painful).

**D2: Layout — memory dir root contains `daily/`, `MEMORY.md`, `config.json`.**
But both `daily_dir` and `memory_file` are configurable so existing layouts (e.g. a flat `memory/*.md` dir beside `MEMORY.md`) work without restructuring. Defaults: `daily_dir = <memory_dir>/daily`, `memory_file = <memory_dir>/MEMORY.md`.

**D3: Note line format.**
`- YYYY-MM-DDTHH:MM:SS - <text> [tag:<name>] [project:<name>]` — a normal Markdown list item, human-readable, substring-searchable, and regex-parseable for tags and summaries. Multiple tags repeat the `[tag:...]` marker.

**D4: Config precedence: CLI flag > `MEM_DIR` env > config file > default (`~/.local/share/mem`).**
Resolution never writes the config file. `mem init` writes defaults only when the file is absent.

**D5: Distill is keyword-based and idempotent.**
Candidates = note lines containing any configured keyword (case-insensitive, default list in the spec), excluding lines already present in MEMORY.md (normalized whitespace comparison). `--apply` appends under `## YYYY-MM-DD`; re-running applies nothing new because of the dedupe rule. No LLM, no scoring — deterministic and testable.

**D6: Timezone via `zoneinfo` (stdlib), configured as IANA name in config (default UTC).**
Used for "today" and timestamps. Alternative (local system tz) is non-deterministic across environments; zoneinfo keeps tests stable.

## Risks / Trade-offs

- Append-only design means notes can't be amended via the tool → Mitigation: users edit files directly; the tool's job is capture, not editing.
- Substring search may return noisy matches → Mitigation: file:line output with `--limit`; semantic search is explicitly out of scope.
- Concurrent appends (agent + human) could interleave → Mitigation: single-line atomic appends (`open(..., "a")` with newline-terminated writes); acceptable for a single-user tool.

## Migration Plan

New tool, no migration. Rollout: `pip install` or run from repo; `mem init` on a fresh dir; point config at an existing layout to adopt it.

## Open Questions

None — spec, approach, and task breakdown are settled.
