## MODIFIED Requirements

### Requirement: Status reports paths and existence
`mem status` SHALL print the resolved memory directory, daily directory, MEMORY.md path, and config path, each marked as present or missing. Paths SHALL be displayed as normalized absolute paths (e.g. `/home/u/.local/share/mem`, not `/home/u/.local/share/../share/mem`).

#### Scenario: Status after init
- **WHEN** the user runs `mem status` after `mem init`
- **THEN** output lists all paths marked present

#### Scenario: Relative and parent segments are normalized
- **WHEN** the config sets a memory_file of `../MEMORY.md`
- **THEN** `mem status` displays the resolved absolute path without `..` segments
