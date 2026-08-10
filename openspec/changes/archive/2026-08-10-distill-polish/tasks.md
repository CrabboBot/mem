## 1. Distill cleanup

- [x] 1.1 Write failing tests: duplicate bodies collapsed to one candidate; bullet marker stripped from plain bullets; timestamped lines still stripped correctly
- [x] 1.2 Implement dedupe (ordered, normalized body) and list-marker stripping in `distill.candidates`

## 2. Status normalization

- [x] 2.1 Write failing test: config with `../MEMORY.md` → status shows resolved absolute path
- [x] 2.2 Implement resolved-path display in `store.status_lines`

## 3. Delivery

- [x] 3.1 Full suite green, `openspec validate` clean, archive change
- [x] 3.2 PR referencing issues #7 #8 #9; merge after checks
