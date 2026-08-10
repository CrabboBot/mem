## 1. Packaging and skeleton

- [x] 1.1 Create pyproject.toml with `mem` console script, stdlib-only runtime deps, pytest dev deps
- [x] 1.2 Create package layout (`mem/` package, `tests/`) and `mem --help` / `--version` working
- [x] 1.3 Add `.gitignore`, LICENSE (MIT), and README skeleton

## 2. memory-store capability

- [x] 2.1 Write failing tests for config resolution precedence (flag > env > config > default) and `--memory-dir`/`MEM_DIR`
- [x] 2.2 Implement config resolution (flag, env, config file JSON, default), including `daily_dir`/`memory_file` derived defaults
- [x] 2.3 Write failing tests for `mem init` (creates layout; idempotent no-op) and `mem status` (paths + presence)
- [x] 2.4 Implement `init` and `status` commands

## 3. capture capability

- [x] 3.1 Write failing tests for `mem add`: creates today's file with heading, appends timestamped lines, `--tag`/`--project` markers, stdin input
- [x] 3.2 Implement `mem add`
- [x] 3.3 Write failing tests for `mem today` (prints existing file; creates heading-only file when absent)
- [x] 3.4 Implement `mem today`

## 4. search capability

- [x] 4.1 Write failing tests for `mem search`: case-insensitive substring match with file:line output, no-match message + exit 0, `--limit` cap
- [x] 4.2 Implement `mem search`

## 5. summarize capability

- [x] 5.1 Write failing tests for `mem summary`: `--last N` and `--since DATE` day grouping, missing range errors, tag/project breakdown, `--json` output
- [x] 5.2 Implement `mem summary`

## 6. distill capability

- [x] 6.1 Write failing tests for `mem distill`: keyword candidate extraction, exclusion of lines already in MEMORY.md, dry-run writes nothing, `--apply` appends dated section, second apply is a no-op
- [x] 6.2 Implement `mem distill`

## 7. Verification and delivery

- [x] 7.1 Run full test suite green and `openspec validate` clean
- [x] 7.2 Add GitHub Actions CI (pytest on push/PR)
- [x] 7.3 Write README with usage, config reference, and conventions; sensitivity-scan repo contents before publish
- [x] 7.4 Create public repo `CrabboBot/mem`, open PR from feature branch, merge after checks pass
