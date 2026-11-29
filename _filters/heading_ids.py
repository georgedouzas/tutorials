#!/usr/bin/env python3
"""Give section headings of the rendered site an id, for search results (openspec/changes/site-performance, D7).

Usage: python3 _filters/heading_ids.py [<site dir>]

Quarto puts a section's id on its <section> element, and the heading inside carries it only as data-anchor-id.
Pagefind links a search result to the nearest heading that has an id, so without one every result would open at the
top of its page. This adds id="<section id>-heading" to each such heading (run before Pagefind); links and the table
of contents keep using the section ids. Files that already have the ids are left unchanged.
"""
import re
import sys
from pathlib import Path

HEADING = re.compile(r'<(h[1-6])(?![^>]*\sid=)([^>]*?\sdata-anchor-id="([^"]+)")')


def main(argv):
    site = Path(argv[0] if argv else "_site")
    changed = 0
    for page in site.rglob("*.html"):
        if "site_libs" in page.parts or "pagefind" in page.parts:
            continue
        text = page.read_text(encoding="utf-8")
        new = HEADING.sub(lambda m: f'<{m.group(1)} id="{m.group(3)}-heading"{m.group(2)}', text)
        if new != text:
            page.write_text(new, encoding="utf-8")
            changed += 1
    print(f"heading ids added on {changed} pages")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
