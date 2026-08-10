## MODIFIED Requirements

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
