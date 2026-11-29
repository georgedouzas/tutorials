# Design

## Context

After `site-performance`, every chapter has `<chapter>/exercises.qmd` holding its integrative exercises in an open
`.exercises-list` box. Counts today: 3 in almost every chapter, 4 in a few, 6 in two Theoretical Physics chapters,
11 and 12 in two others. The content rules for exercises (prose before each block, solution tabs, recorded code
output, citations of mapped textbooks) are those of `openspec/templates/section.qmd` and are unchanged.

## Goals / Non-Goals

**Goals:** ten integrative exercises per chapter, checked by the content checker; the template and checker updated.

**Non-Goals:** changing the per-statement ten examples and ten exercises; changing the solution format; trimming
chapters that already have more than ten.

## Decisions

### E1. Exactly ten, kept where there are more

Ten matches the per-statement rule and gives a full problem set. Chapters with 11 or 12 keep them: removing written,
checked exercises loses content for no reader benefit.

### E2. What makes an exercise integrative

Each new exercise names, in its statement or solution, the sections it combines (by `@sec-` reference) and uses
results from at least two of them. The ten run in increasing difficulty: the first few combine two neighbouring
sections, the last ones span the chapter and the strongest end in a computation or proof that no single section
contains. Where the chapter's mapped textbooks have end-of-chapter problems of this kind, they are preferred and cited
as `[@key, Problem n]`, rewritten in the site notation.

### E3. Checker

`check_counts` already stops statement counting at the closing exercises heading. A new check counts `exr-` blocks on
the chapter's exercises page (the part of the chapter text after the closing heading): in a raised chapter fewer than
ten is a finding "<n> integrative exercises (needs ten)"; with `--backlog` it is reported for every chapter. Solutions
of the integrative exercises are checked like any other (two tabs, recorded output).

### E4. Order of work

Tutorial by tutorial, one chapter per brief, so each chapter's exercises are written with its sources and checked
(`check_content.py <tutorial> <chapter> --run --update --figures`) before the next: Mathematics for Physicists,
Theoretical Physics, Kaluza-Klein, the two ML tutorials, Complexity Science, System Design. Each tutorial is one commit
batch with its cross-reference index rebuilt (`harvest.py`).

## Risks / Trade-offs

- [About 480 exercises is a large amount of content, and quality can slip] → One chapter at a time with its textbooks;
  every solution's code run and recorded; integrative structure checked by E2's cross-references.
- [New `exr-` labels collide across a tutorial] → Labels follow `exr-<chapter-slug>-int-<topic>`; `harvest.py` reports
  duplicates.
- [The checker makes every unraised chapter noisy] → Below ten is a finding only in raised chapters, otherwise backlog.

## Migration Plan

Implement after `site-performance` is merged. Each tutorial batch is committed and published on its own; a chapter
with fewer than ten in the meantime is a backlog item, not a broken page.
