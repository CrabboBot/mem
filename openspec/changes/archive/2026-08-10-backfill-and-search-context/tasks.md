## 1. Capture backfill (--date)

- [x] 1.1 Write failing tests: backfill creates past day file, appends to existing past day file, today untouched, invalid date errors non-zero without writing
- [x] 1.2 Implement `--date` in `notes.add` + CLI validation

## 2. Search context and JSON

- [x] 2.1 Write failing tests: `--context` prints surrounding lines, `--json` shape (file/line/text), `--json --context` includes context array, no-match JSON is `{"results": []}` exit 0
- [x] 2.2 Implement context slicing and JSON rendering in `search` + CLI

## 3. Docs and delivery

- [x] 3.1 Update README (--date, --context, --json) and add repo AGENTS.md with project conventions
- [x] 3.2 Full suite green, `openspec validate` clean, archive change
- [x] 3.3 PR referencing issues #2 and #3; merge after checks
