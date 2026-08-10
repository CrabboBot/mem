# memory-store Specification

## Purpose
Defines how the tool locates, initializes, and reports on the memory directory and its file conventions (daily notes, MEMORY.md, config).
## Requirements
### Requirement: Memory directory resolution
The tool SHALL resolve the memory directory in this precedence order: CLI flag, `MEM_DIR` environment variable, config file value, then the default `~/.local/share/mem`. Resolution SHALL NOT modify the config file.

#### Scenario: CLI flag wins over environment
- **WHEN** the user passes `--memory-dir /tmp/a` while `MEM_DIR` is set to `/tmp/b`
- **THEN** the tool uses `/tmp/a`

#### Scenario: Default when nothing is set
- **WHEN** no flag, no environment variable, and no config file exist
- **THEN** the tool uses `~/.local/share/mem`

### Requirement: Init creates the layout
`mem init` SHALL create the memory directory, a `daily/` subdirectory, a `MEMORY.md` placeholder, and a config file when any of them are missing. Running init on an existing layout SHALL be a no-op that preserves all existing content and returns success.

#### Scenario: Init on a fresh directory
- **WHEN** the user runs `mem init` with a new memory directory
- **THEN** the directory, `daily/`, `MEMORY.md`, and a JSON config file exist

#### Scenario: Init is idempotent
- **WHEN** the user runs `mem init` twice on the same directory
- **THEN** the second run succeeds and all files from the first run are unchanged

### Requirement: Status reports paths and existence
`mem status` SHALL print the resolved memory directory, daily directory, MEMORY.md path, and config path, each marked as present or missing. Paths SHALL be displayed as normalized absolute paths (e.g. `/home/u/.local/share/mem`, not `/home/u/.local/share/../share/mem`).

#### Scenario: Status after init
- **WHEN** the user runs `mem status` after `mem init`
- **THEN** output lists all paths marked present

#### Scenario: Relative and parent segments are normalized
- **WHEN** the config sets a memory_file of `../MEMORY.md`
- **THEN** `mem status` displays the resolved absolute path without `..` segments

### Requirement: Config file stores defaults
The config file SHALL be JSON and MAY contain `memory_dir`, `distill_keywords`, and `timezone`. Values from the config file SHALL apply only when higher-precedence sources (flag, environment) are absent.

#### Scenario: Config memory_dir used when no override
- **WHEN** the config file sets `memory_dir` and no flag or environment override is present
- **THEN** the tool uses the configured value

