# Design

## Context

Measured on the published site (see the archived `site-hosting-cloudflare-access/verification.md`):

**Pages.** Each chapter is one `index.qmd` holding every section.

| Tutorial | Chapter folders | `##` sections | Pages over 2 MB | Largest page |
|---|---|---|---|---|
| Mathematics for Physicists | 17 | 124 | 14 | Differential geometry, 9.2 MB, 16 sections |
| Theoretical Physics | 17 | 87 | 1 | |
| Complexity Science | 19 | 127 | 0 | about 1 MB |
| System Design | 17 | 126 | 0 | about 1 MB |
| Kaluza-Klein, the two ML tutorials | | | 0 | |

**Search.**
- Quarto writes `search.json`: one entry per page holding all of its text, plus one entry per section.
- The browser downloads all 72 MB and runs Fuse.js over it (`threshold 0.1`, `ignoreLocation`).
- The file is larger than Pages' 25 MB limit, so the workflow moves it to R2 and `functions/search.json.js` serves it.

**What the build relies on.**
- Figures are referenced as `figures/<name>` relative to the chapter folder.
- The sidebars in `_quarto.yml` are the list of pages that `_filters/harvest.py` reads.
- The harvest numbers blocks per page, as Quarto does with `number-sections: false`.
- `_filters/cross-references.lua` turns `@label` into a link only when the target is on another page. On the same page,
  Quarto resolves it.
- Code outputs are recorded in the source by `check_content.py`, not executed at render, so moving text between files
  does not re-run code.

## Goals / Non-Goals

**Goals:**
- Section-sized pages everywhere.
- Every label, reference and old link still resolves.
- Search that downloads only what a query needs.
- A guard that keeps pages small.

**Non-Goals:**
- Rewriting any prose, or changing labels, figures or block counts.
- Changing the chapter structure rules: at most six definitions per section, the ten examples and ten exercises.
- Lazy rendering of inactive tabs, or changes to `_includes/lazy-math.html`. These are only revisited if a section page
  is still slow after the split (task 6.3).
- PDF output.

## Decisions

### D1. One page per `##` section, in the chapter folder

`<tutorial>/<chapter>/<section-slug>.qmd`, where the slug is the section's `sec-` label without the prefix, so
`sec-metrics` becomes `metrics.qmd`. The URL becomes `differential-geometry/metrics.html`.

Keeping the pages in the chapter folder leaves every `figures/...` path and every `load("../../_filters/figstyle.sage")`
working unchanged.

The closing `## Exercises {#sec-<chapter>-exercises}` becomes `exercises.qmd`.

*Alternatives:*
- A subfolder per section, `<chapter>/<section>/index.qmd`. This breaks the relative figure paths and the scripts'
  `../../` loads, for nicer URLs only.
- Splitting at `###`. That gives too many tiny pages, and units reference each other heavily.

### D2. Headings move up one level; the chapter page becomes an overview

- **Section page.** Its front matter has `pagetitle`. The page starts with `# <section title> {#sec-<slug>}`. `###`
  becomes `##`, `####` becomes `###`, and so on. With `toc-depth: 3`, the table of contents lists units and their
  sub-blocks.
- **Chapter `index.qmd`.** It keeps `# <chapter title> {#sec-<chapter>}` and the introduction.
  - The introduction's per-section sentences ("<Section A> defines …") become the list of sections, each sentence
    linking to its page.
  - The list is written into the source, not generated, so the prose stays reviewable.

### D3. The split is a script, run once, then verified

`_filters/split_chapters.py <tutorial> [<chapter> ...]`, with `--dry-run` printing the planned files.

**What it does:**
- Cuts at each `## ... {#sec-...}` line outside code fences and callouts.
- Moves each section's text to its page and shifts the headings.
- Rewrites the chapter `index.qmd`.

**What it does not do:**
- Edit labels or text. The only edits are heading levels and the overview list.

**Idempotence:** a chapter that is already split (an `index.qmd` with no `## ... {#sec-` heading) is left unchanged.

**Verification, per tutorial (task 3):**
- The multiset of `{#label}` definitions is the same before and after.
- `harvest.py` reports no problems.
- `check_content.py <tutorial>` gives the same findings as before.
- The rendered site passes the link check (D7).

### D4. Sidebar: chapters are collapsible sections

The script regenerates each tutorial's sidebar from the chapter folders:

```yaml
- section: "Differential geometry"
  href: fundamentals-of-mathematics-for-physicists/differential-geometry/index.qmd
  contents:
    - fundamentals-of-mathematics-for-physicists/differential-geometry/charts-manifolds.qmd
    - ...
    - fundamentals-of-mathematics-for-physicists/differential-geometry/exercises.qmd
```

- The order comes from the section order in the original file.
- Planned chapters, the `text:`/`href:` entries with the badge, stay as they are.
- `harvest.py`'s `walk` already recurses into `contents`, so the new section pages are picked up.
- The sidebar uses `collapse-level: 2`. Quarto expands the section of the current page.

### D5. Numbering per page; cross-page links name the page

Quarto numbers theorems and the other blocks per page, and the numbering cannot be offset. So after the split,
"Theorem 12" of Differential geometry becomes, for example, "Theorem 2" of its section page. Two ways to keep readers
oriented:

- **Chosen:** the harvest records each page's title. The Lua filter writes "Theorem 2 of Metrics" for a target on
  another page. On the same page, Quarto's plain "Theorem 2" stays.
- **Rejected:** renumbering blocks chapter-wide in a post-render filter. It fights Quarto's own cross-reference numbers
  in captions and is fragile.

The new link text is longer. Prose such as "by @thm-x" still reads correctly.

### D6. Old anchors are forwarded

The chapter `index.qmd` gets a small inline script. It is generated by the split script from the labels that moved off
the chapter page:

```js
{"sec-metrics": "metrics.html", "thm-levi-civita": "levi-civita.html", ...}
```

When the page is opened with a hash in the map, it calls `location.replace(page + hash)`.

The map holds `sec-` labels and every block label, so links from outside the site, Zotero notes included, keep working.
For Differential geometry it is about 2,000 labels, roughly 60 KB. That is acceptable on an overview page.

### D7. Pagefind for search

**Build.**
- After `quarto render`, the workflow runs `npx pagefind@<pinned> --site _site`. The version is pinned to an exact
  release at least two weeks old, recorded in the workflow env like `WRANGLER`.
- This writes `_site/pagefind/`: an index split into fragments of tens of KB, plus the UI.

**Integration.**
- `website.search: false` turns off Quarto's search.
- An include adds a navbar search button that opens Pagefind's modal UI, loading `/pagefind/pagefind-ui.js` on demand.
- The page body is marked `data-pagefind-body`, so the sidebar, navbar, TOC and footer are not indexed.
- Pagefind returns sub-results per heading with an `id`, so a result leads to the unit.

**Rendered maths.** KaTeX renders formulas in the browser, so the HTML Pagefind indexes holds TeX source. This is
indexed as text, which is harmless, and searching `\nabla` even finds formulas.

**Local use.** `npx pagefind@<pinned> --site _site --serve` previews the site with search. `README.md` says so.

*Alternatives:*
- Keep Quarto search and trim the index (drop the page-level entries). This roughly halves 72 MB to 36 MB, which is
  still one download and too large for Pages.
- Lunr with a prebuilt index. It is still one file.
- An external search service. That sends content off the protected host.

### D8. Removal of the R2 path

The following go:
- `functions/search.json.js`, and the `functions/` folder.
- The `[[r2_buckets]]` block in `wrangler.toml`. `name`, `pages_build_output_dir` and `compatibility_date` stay.
- The workflow steps "Move the search index out of the upload" and the `r2 object put`.

The `find _site -size +25M` guard stays, since it now checks Pagefind's fragments too.

Deleting the bucket is an owner step in the dashboard, after the new search is verified. It is the rollback route until
then.

### D9. Page-weight check and caching headers

**Size check.** `_filters/check_page_weight.py _site` lists every `*.html` over 2 MB with its size. It exits non-zero
if there are any. The publish workflow runs it before deploying.

**Caching.** A `_headers` file at the site root, copied by Quarto through `resources`:

```
/site_libs/*
  Cache-Control: private, max-age=86400
/pagefind/*
  Cache-Control: private, max-age=86400
```

- `private`, because everything is behind Access and must not be cached by shared caches.
- One day, because `site_libs` paths are not content-hashed. A longer lifetime would show stale styles after a
  publication.
- HTML keeps Pages' default revalidation.

## Risks / Trade-offs

- **The split cuts in the wrong place,** for example a `## ` inside a code block or callout. → The script tracks fences
  and `:::` depth, and the label-multiset check of D3 catches any loss. The dry run is reviewed on Differential
  geometry first.
- **Same-chapter references that relied on Quarto's in-page resolution** now go through the index. → `harvest.py` must
  run after the split. `_filters/cross-references.json` is committed with it, otherwise CI cannot resolve them.
- **Sidebar length.** Mathematics for Physicists goes from 17 to about 140 entries. → Collapsed by default, with only
  the current chapter open.
- **A single section over 2 MB.** → The check names it. That section is then split by hand at a `###` boundary, as a
  content decision, in task 6.
- **The full render grows,** with more pages and the Pagefind step. → The publish run takes about 64 min now. Pagefind
  indexes the site in well under a minute, so the run should stay within the time limit. The first run is measured in
  task 7.
- **Pagefind and Access.** The UI fetches `/pagefind/*` from the same origin with the Access cookie, so it works
  unchanged. → Verified in task 7 with an unauthenticated curl of one fragment, which must return 302.

## Migration Plan

1. Branch `site-performance` from `main`.
2. Split one tutorial (Mathematics for Physicists), verify it fully, then the other six.
3. Pagefind, header and check changes in the same branch. Render and test locally with `--serve`.
4. Merge when the owner asks. The first publish switches search and pages together.
5. **Rollback:** redeploy the previous Pages deployment from the dashboard. The R2 bucket and the Function's last
   deployment still exist until the owner deletes the bucket after verification.
6. Update the in-progress changes `fundamentals-of-ai-tutorial` and `fundamentals-of-software-engineering-tutorial` so
   their chapter briefs use the two templates.
