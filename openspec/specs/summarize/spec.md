# summarize Specification

## Purpose
Aggregates recent notes into per-day and per-tag summaries so the agent can answer "what did I do recently" without reading every file.
## Requirements
### Requirement: Summary over a day range
`mem summary` SHALL accept `--last <n>` (days) and `--since <YYYY-MM-DD>`, and SHALL group notes by day, printing each day's heading and its note lines. At least one range option is required.

#### Scenario: Summary of last three days
- **WHEN** the user runs `mem summary --last 3` and notes exist on two of those days
- **THEN** output contains two day groups with their notes

#### Scenario: Missing range option
- **WHEN** the user runs `mem summary` with no range option
- **THEN** the tool prints a usage error and exits non-zero

### Requirement: Tag and project breakdown
`mem summary` SHALL print a breakdown of tag and project counts across the covered range.

#### Scenario: Breakdown reflects notes
- **WHEN** the covered range contains two notes tagged `coding`
- **THEN** the breakdown shows the `coding` tag with count 2

### Requirement: JSON output
`mem summary` SHALL accept `--json` and SHALL emit the same data as machine-readable JSON.

#### Scenario: JSON is parseable
- **WHEN** the user runs `mem summary --last 3 --json`
- **THEN** output is valid JSON containing the day groups and breakdown

