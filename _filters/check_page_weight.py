#!/usr/bin/env python3
"""Fail when a rendered page is larger than the limit (openspec/changes/site-performance, design D9).

Usage: python3 _filters/check_page_weight.py [<site dir>] [--limit-mb N]

Lists every HTML page of the rendered site (default _site) larger than the limit (default 2 MB, counted as served,
before compression), largest first, and exits non-zero if there is any. Shared libraries, figures and search files are
separate files and do not count.
"""
import sys
from pathlib import Path

MB = 1024 * 1024


def main(argv):
    args = [a for a in argv if not a.startswith("--")]
    limit = 2.0
    if "--limit-mb" in argv:
        limit = float(argv[argv.index("--limit-mb") + 1])
        args = [a for a in args if a != argv[argv.index("--limit-mb") + 1]]
    site = Path(args[0] if args else "_site")
    if not site.is_dir():
        print(f"{site}: no such directory")
        return 2
    pages = [p for p in site.rglob("*.html") if "site_libs" not in p.parts and "pagefind" not in p.parts
             and "interactive" not in p.parts]
    heavy = sorted(((p.stat().st_size, p) for p in pages if p.stat().st_size > limit * MB), reverse=True)
    for size, p in heavy:
        print(f"{p.relative_to(site)}: {size / MB:.2f} MB")
    largest = max((p.stat().st_size for p in pages), default=0)
    print(f"{len(pages)} pages, largest {largest / MB:.2f} MB, {len(heavy)} over {limit:g} MB")
    return 1 if heavy else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
