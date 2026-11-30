# Tasks

## 1. Template and checker

- [x] 1.1 Extend `openspec/templates/exercises.qmd` to ten exercises in increasing difficulty, each naming the sections it combines (E2); verify by reading it and counting ten `exr-` placeholders
- [x] 1.2 Add the integrative count to `_filters/check_content.py` (E3); verify that a raised chapter with three exercises is reported and that `--backlog` lists every chapter under ten

## 2. Write the exercises (one chapter per brief, E4)

- [x] 2.1 Fundamentals of Mathematics for Physicists (15 chapters, 104 exercises); verify `check_content.py fundamentals-of-mathematics-for-physicists --run --figures` has 0 findings and `harvest.py` no problems
- [x] 2.2 Fundamentals of Theoretical Physics (10 chapters below ten, 62 exercises); same verification
- [x] 2.3 Kaluza-Klein Theories (8 chapters, 56 exercises); same verification
- [ ] 2.4 Fundamentals of Mathematics for Machine Learning and Fundamentals of Machine Learning (5 chapters, 35 exercises); same verification, with their existing findings unchanged apart from the new exercises
- [ ] 2.5 Complexity Science (17 chapters, 119 exercises); same verification with its Python environment
- [ ] 2.6 System Design (15 chapters, 105 exercises); same verification with its Python environment

## 3. Site

- [ ] 3.1 Render the site; verify `check_page_weight.py` and `check_links.py` pass and that every exercises page shows ten exercises open with solutions folded
