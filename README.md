# mem

A tiny, zero-dependency CLI for managing a plain-Markdown memory: daily notes, search, summaries, and promotion into `MEMORY.md`.

Built for agents and humans who keep their memory in files — `memory/2026-08-10.md` style daily notes plus a curated `MEMORY.md`. No database, no daemon, no network. Just files and a few conventions.

## Install

```bash
pip install mem-cli        # or
pip install git+https://github.com/CrabboBot/mem.git
```

Requires Python 3.9+. No runtime dependencies beyond the standard library.

## Quick start

```bash
mem init                                  # create the layout
mem add "remember to check the pipeline"  # append a timestamped note
echo "deployed v2" | mem add              # or pipe it in
mem add "fixed bug" --tag coding --project sift
mem add "merged tala PR" --date 2026-08-09  # backfill a past day
mem today                                 # show today's notes
mem search deployed                       # find things
mem search deployed --context 2           # with surrounding lines
mem search deployed --json                # machine-readable
mem summary --last 7                      # what happened this week
mem distill --last 7 --apply              # propose/apply MEMORY.md updates
```

## Layout

```
<memory dir>/
├── daily/            # daily notes, one file per day: daily/2026-08-10.md
├── MEMORY.md         # curated long-term memory
└── config.json       # optional configuration
```

Note lines look like:

```markdown
- 2026-08-10T19:38:09+00:00 - deployed sift v2 [tag:coding] [project:sift]
```

## Configuration

Precedence: `--memory-dir` flag > `MEM_DIR` environment variable > `config.json` > default `~/.local/share/mem`.

```json
{
  "memory_dir": "~/.local/share/mem",
  "daily_dir": "daily",
  "memory_file": "MEMORY.md",
  "distill_keywords": ["remember", "lesson", "decision", "merged", "released", "launched", "important"],
  "timezone": "UTC"
}
```

The layout is fully configurable — point `daily_dir` and `memory_file` at any existing structure (e.g. a flat `memory/*.md` directory) to adopt it without restructuring.

## Commands

| Command | Description |
| --- | --- |
| `mem init` | Create the memory directory layout (idempotent) |
| `mem status` | Show resolved paths and whether they exist |
| `mem add [text] [--date YYYY-MM-DD]` | Append a timestamped note (default: today's file; `--date` backfills a past day; stdin if no text) |
| `mem today` | Print today's daily file |
| `mem search QUERY [--limit N] [--context N] [--json]` | Case-insensitive search of daily notes and MEMORY.md; `--context` adds surrounding lines; `--json` emits `{results: [{file, line, text, context}]}` |
| `mem summary --last N \| --since DATE [--json]` | Per-day grouping with tag/project breakdown |
| `mem distill --last N \| --since DATE [--apply]` | Propose MEMORY.md additions from keyword lines; `--apply` writes them |

## How distill works

`mem distill` scans notes in the covered range for lines containing any `distill_keywords` (word-boundary, case-insensitive), excludes anything already present in `MEMORY.md`, and prints the candidates. `--apply` appends them under a dated `## YYYY-MM-DD` section — idempotently: already-promoted lines are never proposed or applied again.

## Development

```bash
python -m venv .venv && .venv/bin/pip install -e . pytest
.venv/bin/python -m pytest
```

## License

MIT
