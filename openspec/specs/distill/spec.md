# distill Specification

## Purpose
Proposes additions to MEMORY.md from recent daily notes so long-term memory stays curated without manual review of every line.
## Requirements
### Requirement: Candidate extraction
`mem distill --last <n>` SHALL scan daily notes in the range and select candidate lines: note lines containing any keyword from the configured `distill_keywords` list (defaults: remember, lesson, decision, merged, released, launched, important), excluding lines that already appear in MEMORY.md. Keyword matching SHALL be case-insensitive. Candidate bodies SHALL have any leading list marker (`- `, `* `, `+ `) stripped, and identical bodies SHALL be listed at most once (first occurrence wins, order preserved).

#### Scenario: Keyword line becomes a candidate
- **WHEN** a note line contains "remember" and the line is not in MEMORY.md
- **THEN** the line is listed as a candidate

#### Scenario: Existing content is not re-proposed
- **WHEN** a candidate line already appears in MEMORY.md
- **THEN** it is excluded from the candidate list

#### Scenario: Duplicate bodies are collapsed
- **WHEN** two lines in the range have the same body and both match a keyword
- **THEN** the body is listed exactly once, at the position of its first occurrence

#### Scenario: Bullet marker is stripped
- **WHEN** a matching line is a plain bullet such as `- remember the pipeline`
- **THEN** the candidate body is `remember the pipeline` with no leading marker

### Requirement: Preview by default, apply on request
`mem distill` SHALL print the candidate list without modifying MEMORY.md. With `--apply`, it SHALL append the candidates to MEMORY.md under a `## YYYY-MM-DD` section.

#### Scenario: Dry run writes nothing
- **WHEN** the user runs `mem distill --last 3` without `--apply`
- **THEN** MEMORY.md is unchanged and candidates are printed

#### Scenario: Apply appends a dated section
- **WHEN** the user runs `mem distill --last 3 --apply` with one candidate
- **THEN** MEMORY.md contains a `## YYYY-MM-DD` section with the candidate line

### Requirement: Apply is idempotent
Applying the same candidates twice SHALL NOT duplicate content in MEMORY.md.

#### Scenario: Second apply is a no-op
- **WHEN** the user runs `mem distill --last 3 --apply` twice with no new notes in between
- **THEN** MEMORY.md contains the candidate exactly once

