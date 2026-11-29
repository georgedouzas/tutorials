# Verification (2026-11-29, local)

## Split

- `_filters/split_chapters.py` split 72 chapters of the seven tutorials into 535 section and exercises pages. The site
  now has 649 pages, up from about 140.
- **Labels.** For each tutorial, the multiset of `{#label}` definitions outside code is the same before and after the
  split.
  - One exception, a fix: `exm-proj-even-odd` was defined twice in Hilbert spaces and operators. On one page Quarto had
    not complained, but once the two sit on different pages the harvest flags it. The second definition, in Bounded
    operators, has no references, so it was renamed `exm-proj-parity`.
- **Harvest.** `harvest.py` reports no problems: physics 23,372 labels, machine learning 990, systems 7,875.
- **Content checker.** `check_content.py <tutorial> --backlog` gives the same findings for every tutorial, once the
  `page:line` prefixes are normalised. That is 0 findings for five tutorials, 95 for Mathematics for ML and 190 for
  Fundamentals of ML, as before. The findings point at the right page and line: `def-flt-statistical-model` is reported
  at `statistical-learning.qmd:21`. `--site-captions` has 0 findings.
- **Write-back.** Writing every chapter of Mathematics for Physicists back through `Chapter.write` (the `--update`
  path) changes no file.
- **Section titles with maths.** These get plain page titles: "Calculus on ℝⁿ", "Banach and C*-algebras".

## Full render

- `quarto render` succeeded: 649 pages in 70 minutes (`real 4222 s`), on a machine with load average 12 to 18 from
  unrelated processes. The published run took about 64 minutes for 140 pages.
- **Effect of the page count.** Kaluza-Klein rendered in 183 s as 14 pages and in 275 s as 49 pages, about 2.6 s for
  each extra page.
- **`search.json`.** Quarto still writes it (71 MB) with `search: false`. The pages no longer load Quarto's search
  code, and the workflow deletes the file after the render.

## Page weight (D9)

- `check_page_weight.py _site`: 649 pages, the largest 1.63 MB (`differential-geometry/vector-fields-forms-tensors`),
  none over 2 MB. Before the split, Differential geometry was one page of 9.2 MB, and 16 pages were over 2 MB.
- With `--limit-mb 1.5`, it lists that page and exits 1.
- The chapter pages carry the old-anchor map. The largest, Differential geometry, is 179 KB.
- Not measured: time until the page is usable on a throttled connection. No browser was available in this session,
  so this is left for the signed-in check after publishing (7.3).

## Links and navigation (D4-D6)

- **Link check.** The first `check_links.py _site` found 163 broken links. All were hand-written Markdown links of the
  form `[...](../<chapter>/index.qmd#<label>)` to labels that now live on section pages. They are rewritten in the
  sources to the section page (163 rewritten, 0 unresolved). With the same rewrite applied to the rendered HTML,
  `check_links.py` reports 770 pages and 0 broken links.
- **Sidebar.** On `differential-geometry/metrics.html`, the tutorial's section is expanded. Of its 15 chapter entries,
  only Differential geometry is open (`depth2 show`) and the 14 others are collapsed, and "Metrics" is marked active.
- **Previous and next.** They go to `integration-manifolds.html` and `hodge-star.html`, the neighbouring sections.
- **Cross-page references.** Metrics has 136 links to blocks on other pages, for example "Definition 19 of Vector
  fields, forms and tensors" and "Definition 3 of Bilinear forms".
- **Old-anchor forwarding.** The chapter page's script, run with a stubbed `location`:
  - `#sec-metrics` goes to `metrics.html#sec-metrics`;
  - `#thm-flw-killing-bound` goes to `flows-killing.html#thm-flw-killing-bound`;
  - an unknown or empty anchor does nothing.

## Search (D7)

- **Build.** `pagefind@1.5.2 --site _site --root-selector "main#quarto-document-content"` indexed 649 pages and
  218,880 words in 18 to 20 s. The index is 955 files, 28 MB in all, none over 1 MB.
- **Fragments.** Every page's fragment has its title, for example "Metrics". The sidebar and TOC text ("All tutorials",
  "On this page") is not in the indexed content.
- **Results that open at a unit.** Quarto puts ids on `<section>`, not on headings, so results would have opened at
  the top of the page. `heading_ids.py` adds `id="<section>-heading"` to the headings of 458 pages before indexing. The
  Metrics fragment then has 18 heading anchors ("The metric", "The metric and its signature", "Existence of metrics",
  and so on). The link check still reports 0 broken links.
- Not run here: live queries in a browser. Serving the site locally was not permitted in this session. Left for 7.3.

## Caching headers (D9)

- `_headers` is copied to `_site/_headers` through `resources`. Checking the served headers under `wrangler pages dev`
  is left for the published site (7.2), where `curl -I` behind Access can show them.
