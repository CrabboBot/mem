# search Specification

## Purpose
Finds notes across daily files and MEMORY.md so past context can be retrieved quickly.
## Requirements
### Requirement: Search across daily notes and MEMORY.md
`mem search <query>` SHALL perform a case-insensitive substring search over all daily files and MEMORY.md and SHALL print each match with its file and line number. When no matches exist, the tool SHALL print a message and exit successfully.

#### Scenario: Match found
- **WHEN** the user runs `mem search "deployed"` and a note contains "deployed"
- **THEN** output includes the file, line number, and matching line

#### Scenario: No match
- **WHEN** the user runs `mem search "nonexistentterm"`
- **THEN** the tool prints a no-results message and exits with code 0

### Requirement: Result limit
`mem search` SHALL accept `--limit <n>` and SHALL return at most `n` matches.

#### Scenario: Limit caps results
- **WHEN** the user runs `mem search "note" --limit 3` and more than 3 matches exist
- **THEN** exactly 3 matches are printed

### Requirement: Context lines and JSON output
`mem search` SHALL accept `--context <n>` to print up to `n` lines of surrounding context per match, and `--json` to emit results as machine-readable JSON. With `--json`, each result SHALL include file path, line number, the matching line text, and (when `--context` is given) the context lines.

#### Scenario: Context lines printed around a match
- **WHEN** the user runs `mem search "deployed" --context 1` and the matching line has a preceding line
- **THEN** output includes the preceding line before the match line

#### Scenario: JSON output shape
- **WHEN** the user runs `mem search "deployed" --json`
- **THEN** output is valid JSON with a `results` array whose entries have `file`, `line`, and `text` fields

#### Scenario: JSON with context
- **WHEN** the user runs `mem search "deployed" --context 1 --json`
- **THEN** each JSON result includes a `context` array with the surrounding lines

