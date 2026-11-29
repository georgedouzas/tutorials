# Spec Delta

## MODIFIED Requirements

### Requirement: Chapters end with integrative exercises

Each chapter SHALL end with an exercises page of ten exercises, each combining material from at least two of its
sections, in increasing difficulty, with collapsed solutions. A chapter that already has more than ten keeps them.

#### Scenario: Chapter end
- **WHEN** the checker reaches a chapter's exercises page
- **THEN** it finds ten `exr-` blocks with solutions, and in a raised chapter fewer than ten is reported

#### Scenario: An integrative exercise
- **WHEN** a reader works an exercise of the exercises page
- **THEN** it uses results from at least two named sections of the chapter, which its statement or solution
  cross-references
