# Tasks

## 1. Templates

- [x] 1.1 Turn `openspec/templates/chapter.qmd` into the chapter overview template (title, introduction, linked list of sections) and add `openspec/templates/section.qmd` and `openspec/templates/exercises.qmd` with the section rules moved from the chapter template's comment and the headings shifted (D2); verify by reading both and checking every rule of the old comment appears in exactly one of them

## 2. Split script

- [x] 2.1 Write `_filters/split_chapters.py` (D1, D3, D4, D6): cut at `## … {#sec-…}` outside fences and callouts, write section pages with shifted headings, rewrite the chapter `index.qmd` with the linked section list and the old-anchor map, regenerate the tutorial's sidebar in `_quarto.yml`; `--dry-run` prints the plan; verify with `--dry-run` on Differential geometry that it lists 15 section pages plus `exercises.qmd`
- [x] 2.2 Extend `_filters/harvest.py` to record each page's title and `_filters/cross-references.lua` so cross-page links read "Theorem 2 of Metrics" (the harvest already wrote "of <page title>"; exercises pages read "of the <chapter> exercises") (D5); verify on a two-page test chapter that a same-page reference stays plain and a cross-page one carries the page title
- [x] 2.3 Make `_filters/check_content.py` treat all pages of a chapter folder as the chapter (counts, solutions, recorded outputs); verify its findings on an unsplit tutorial are unchanged

## 3. Split the tutorials

- [x] 3.1 Split Fundamentals of Mathematics for Physicists; verify the multiset of `{#label}` definitions is unchanged, `harvest.py` reports no problems, `check_content.py` findings are unchanged, and the rendered tutorial opens with the sidebar expanded on the current chapter
- [x] 3.2 Split Fundamentals of Theoretical Physics and Kaluza-Klein Theories; same verification as 3.1
- [x] 3.3 Split Fundamentals of Mathematics for Machine Learning and Fundamentals of Machine Learning; same verification as 3.1
- [x] 3.4 Split Complexity Science and System Design; same verification as 3.1, with their software profiles
- [x] 3.5 Rebuild and commit `_filters/cross-references.json`; verify `harvest.py` exits 0

## 4. Search

- [x] 4.1 Turn off Quarto search, add the navbar search button and Pagefind modal include, and mark the page body `data-pagefind-body` (D7); verify locally with `npx pagefind@<pinned> --site _site --serve` that a term found only in one exercise solution returns its section page and unit heading, and a sidebar-only word returns nothing
- [x] 4.2 Remove `functions/search.json.js`, the R2 block of `wrangler.toml` and the R2 steps of `publish.yml`, and add the pinned Pagefind step after the render (D7, D8); verify `wrangler pages dev _site` serves the site and search with no Function

## 5. Page weight and caching

- [x] 5.1 Add `_filters/check_page_weight.py` and run it in `publish.yml` before deploying (D9); verify it fails on a copy of today's `_site` naming Differential geometry and passes on the split site
- [ ] 5.2 Add the `_headers` file and list it in the project's `resources` (D9); verify it is in `_site/` after a render and, under `wrangler pages dev`, that `/site_libs/…` responses carry `Cache-Control: private, max-age=86400`

## 6. Whole-site checks

- [x] 6.1 Add a link check over `_site` (every internal `href` and `#anchor` resolves to a file and an id) and run it; verify it reports no broken link
- [x] 6.2 Verify the old-anchor forwarding: open `differential-geometry/index.html#thm-…` and `#sec-metrics` locally and land on the section pages at the label
- [ ] 6.3 Measure the largest section page (size, time until the page is usable on a throttled connection) and record it in `verification.md`; if any page still exceeds 2 MB, split that section by hand at a `###` boundary and re-run 3.5 and 6.1

## 7. Publish and verify

- [ ] 7.1 Update `README.md` (layout of a chapter folder, the split templates, local search with Pagefind, no R2) and `openspec/specs/site-hosting/spec.md`'s Purpose after sync (it mentions the per-file limit workaround); verify by reading
- [ ] 7.2 After the owner asks to merge, watch the publish run; verify it succeeds, record its duration, and check unauthenticated curls of a section page, a Pagefind fragment and `/search.json` (now 404 behind the login, i.e. 302) all return 302 to the Access login; record in `verification.md`
- [ ] 7.3 Signed in, verify on https://proofandcode.dev/ that a section page opens quickly, search returns a deep term, and an old chapter anchor forwards; record in `verification.md`
- [x] 7.4 Add a note to `fundamentals-of-ai-tutorial` and `fundamentals-of-software-engineering-tutorial` designs that chapters use the chapter and section templates; verify `openspec validate` passes for both

## Workflow follow-up

- The owner deletes the R2 bucket `tutorials-search` in the Cloudflare dashboard once 7.3 is confirmed.
- Archive this change and write the Purposes of the new `site-search` and `page-weight` specs.
