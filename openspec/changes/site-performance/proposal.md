# Proposal

## Why

Readers find chapter pages slow to open and search very slow. Each chapter is a single page holding all of its
sections. Differential geometry is 9.2 MB, with 16 sections, every example, exercise and solution, and 16 pages are over
2 MB. Quarto's search loads one 72 MB index and runs a fuzzy search over all of it in the browser. Two things inflate
that index: every page's full text appears twice, once in the page entry and again in the section entries, and the file
is too large for Cloudflare Pages, so it has to be served from R2 through a Function.

## What Changes

- **Subchapter pages.** Each `##` section of a chapter becomes its own page, and so does the closing "Exercises"
  section. The chapter's `index.qmd` keeps only the chapter title, the introduction and a list of its sections. This
  applies to every tutorial, every written chapter and the chapter template.
  - Section pages sit in the chapter's folder (`<chapter>/<section-slug>.qmd`), so figure paths do not change.
  - The headings move up one level: the section title becomes the page title, units become `##`, and the right-hand
    "On this page" lists the units.
- **Sidebar.** Each chapter becomes a collapsible entry that lists its sections in reading order. Previous and next links
  go section by section. Planned chapters stay single entries.
- **Cross-references.** References between sections that now live on different pages become links, through the existing
  cross-reference index. Numbering restarts on each page. A link to a block on another page names that page:
  "Theorem 3 of Metrics".
- **Old links keep working.** A link to `<chapter>/index.html#<label>` is forwarded to the section page that now holds
  the label.
- **Pagefind replaces Quarto search** (**BREAKING** for the hosting set-up).
  - Pagefind builds a chunked index after the render. The browser loads only the fragments a query needs, and results
    point to the matching heading.
  - The R2 bucket, the `search.json` Function and the step that moves the index out of the upload are removed.
- **Page-weight check.** The publish run fails when a rendered HTML page is larger than 2 MB. Pages Cloudflare serves
  get caching headers for the shared libraries and the search fragments.
- **Templates.** `openspec/templates/chapter.qmd` becomes the chapter overview page, and a new
  `openspec/templates/section.qmd` is the section page. The rules in their comments move with them.

## Capabilities

### New Capabilities

- `site-search`: full-text search from the navbar. It covers the index format, how fast results come back, results that
  lead to a section heading, and the index served behind the sign-in.
- `page-weight`: the size limit for rendered pages, the check that enforces it, and the caching headers for shared
  assets.

### Modified Capabilities

- `tutorial-content`: "Chapters are organised on two levels within a part" (sections become pages of their chapter), plus new
  requirements for section pages, links written before the split, and the two templates.
- `site-design`: "Table of contents and search" (the table of contents lists the page's units; search moves to
  `site-search`), plus a new requirement that chapters expand to their sections in the sidebar.
- `site-hosting`: "Every address of the site requires sign-in" no longer names `search.json`, and "Full-text search
  works on the hosted site" is removed in favour of `site-search`.

## Impact

- **Content:** every chapter `index.qmd` of the seven tutorials is split by a script. Labels and figures are unchanged,
  and the text is not rewritten.
- **Configuration:** the sidebars in `_quarto.yml` are regenerated from the split.
- **Tooling:**
  - `_filters/harvest.py` reads the nested sidebar and records each label's new page and the page title.
  - `_filters/cross-references.lua` adds the page title to links between pages.
  - `_filters/check_content.py` reads every page in a chapter folder.
- **Publishing:**
  - `.github/workflows/publish.yml` gains a Pagefind step and the page-weight check, and loses the R2 upload.
  - `functions/search.json.js` is deleted.
  - `wrangler.toml` loses the R2 binding.
  - The R2 bucket `tutorials-search` is deleted by the owner after the switch.
  - `README.md` is updated.
- **In-progress changes:** `fundamentals-of-ai-tutorial` and `fundamentals-of-software-engineering-tutorial` write their
  chapters with the new templates.
- **Unchanged:** Zotero reading notes key on chapter folders, which stay, so they are unaffected.
