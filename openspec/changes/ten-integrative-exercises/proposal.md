# Proposal

## Why

Each chapter closes with an exercises page of three integrative exercises; two Theoretical Physics chapters have more.
The owner wants ten per chapter (2026-11-29), in line with the ten examples and ten exercises after every statement,
so the closing page becomes a real end-of-chapter problem set. The page now shows its exercises open (from
`site-performance`), which makes a set of ten easy to work through.

## What Changes

- Every written chapter's `exercises.qmd` holds **exactly ten integrative exercises** (at least ten where a chapter
  already has more: Theoretical Physics has two chapters with 11 and 12). Each combines material from at least two
  sections of the chapter, runs from a direct combination to a hard problem, and has a collapsed solution with the
  tutorial's two tabs (Proof or Solution, and SageMath or Python with recorded output).
- About 480 new exercises: Mathematics for Physicists 104, Theoretical Physics 62, Kaluza-Klein 56, Mathematics for ML
  14, Fundamentals of ML 21, Complexity Science 119, System Design 105.
- `openspec/templates/exercises.qmd` shows ten exercises.
- `check_content.py` counts the exercises on a chapter's exercises page: in a raised chapter fewer than ten is a
  finding; elsewhere it is counted with `--backlog`.
- Written tutorial by tutorial, each chapter's new exercises drawn from the chapter's mapped textbooks (problems cited
  as `[@key, Problem n]`) and checked like the rest of the chapter.

## Capabilities

### New Capabilities

(none)

### Modified Capabilities

- `tutorial-content`: "Chapters end with integrative exercises" goes from three to ten exercises.

## Impact

- Content: the 72 `exercises.qmd` pages of the seven tutorials (and new chapters written later).
- `openspec/templates/exercises.qmd`, `_filters/check_content.py`.
- Code environments: SageMath for the mathematics and physics tutorials, `.venv-complexity` and `.venv-systems` for
  Complexity Science and System Design, run with `check_content.py --run --update`.
- Depends on `site-performance` (the exercises pages exist only after its split); implement after it is merged.
