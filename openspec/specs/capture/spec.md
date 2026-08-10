# capture Specification

## Purpose
Captures timestamped, optionally tagged notes into the correct daily file so the agent can record events quickly and consistently.
## Requirements
### Requirement: Add appends a timestamped note to today's file
`mem add <text>` SHALL append a line to `daily/YYYY-MM-DD.md` containing the current timestamp and the note text, creating the file if it does not exist. The file SHALL start with a `# YYYY-MM-DD` heading when created.

#### Scenario: Add creates today's file
- **WHEN** the user runs `mem add "deployed sift v2"` and no file exists for today
- **THEN** `daily/YYYY-MM-DD.md` is created with the heading and a timestamped line containing the text

#### Scenario: Add appends to an existing file
- **WHEN** the user runs `mem add` twice
- **THEN** the file contains two timestamped lines in order

### Requirement: Tags and project metadata
`mem add` SHALL accept `--tag <name>` (repeatable) and `--project <name>`, and SHALL record them in the appended line in a stable, parseable format.

#### Scenario: Note with tags
- **WHEN** the user runs `mem add "fixed bug" --tag coding --project sift`
- **THEN** the appended line contains both `coding` and `sift` markers

### Requirement: Add reads stdin when no text argument
`mem add` with no positional text SHALL read the note from standard input.

#### Scenario: Piped note
- **WHEN** the user pipes `"remember this"` into `mem add`
- **THEN** the note text is recorded

### Requirement: Today prints the daily file
`mem today` SHALL print the content of today's daily file, creating an empty one (heading only) if it does not exist.

#### Scenario: Today with existing notes
- **WHEN** the user runs `mem today` after adding notes
- **THEN** output contains the heading and the added lines

#### Scenario: Today with no notes yet
- **WHEN** the user runs `mem today` before any notes exist
- **THEN** output is the heading only and the file now exists

