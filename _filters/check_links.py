#!/usr/bin/env python3
"""Check the internal links of the rendered site (openspec/changes/site-performance, task 6.1).

Usage: python3 _filters/check_links.py [<site dir>]

For every HTML page of the rendered site (default _site), every relative href and src must name a file of the site,
and every "#anchor" must be an id on the page it points to. External links, mailto: and javascript: are skipped, and
so are /pagefind/ (built after this check can run) and the old-anchor forwarding of chapter pages (their labels now
live on the section pages). Prints each broken link and exits non-zero if there is any.
"""
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids, self.links = set(), []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get("id"):
            self.ids.add(a["id"])
        if tag == "a" and a.get("name"):
            self.ids.add(a["name"])
        for key in ("href", "src"):
            if a.get(key) and not (tag == "link" and a.get("rel") == "preconnect"):
                self.links.append(a[key])


def main(argv):
    site = Path(argv[0] if argv else "_site").resolve()
    pages = {p: None for p in site.rglob("*.html") if "site_libs" not in p.parts}
    parsed = {}

    def parse(p):
        if p not in parsed:
            page = Page()
            page.feed(p.read_text(encoding="utf-8", errors="replace"))
            parsed[p] = page
        return parsed[p]

    broken = 0
    for p in pages:
        for link in parse(p).links:
            if re.match(r"^[a-z][a-z0-9+.-]*:", link, re.I) or link.startswith("//"):
                continue
            parts = urlsplit(link)
            path = unquote(parts.path)
            if path.startswith("/pagefind/") or path.startswith("/"):
                continue
            target = (p.parent / path).resolve() if path else p
            if target.is_dir():
                target = target / "index.html"
            if not target.exists():
                print(f"{p.relative_to(site)}: {link}: no such file")
                broken += 1
                continue
            if parts.fragment and target.suffix == ".html" and unquote(parts.fragment) not in parse(target).ids:
                print(f"{p.relative_to(site)}: {link}: no such anchor")
                broken += 1
    print(f"{len(pages)} pages, {broken} broken link(s)")
    return 1 if broken else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
