#!/usr/bin/env python3
"""Split chapters into one page per section (openspec/changes/site-performance, design D1-D4, D6).

Usage, from the project root:

    python3 _filters/split_chapters.py <tutorial> [<chapter> ...] [--dry-run]

Each "## <title> {#sec-<slug>}" heading of a chapter's index.qmd, outside code fences and ::: divs, starts a section.
Each section moves to <chapter>/<slug>.qmd, and the closing exercises section to <chapter>/exercises.qmd. The section
title becomes the page's "#" heading, and the headings below it move up one level (outside fences and divs, so tab
and callout headings are untouched). The chapter's index.qmd keeps its front matter, title and introduction. It gets
a list of the sections when the introduction does not already reference them all, and a script that forwards old
links (index.html#<label>) to the page that now holds the label. The tutorial's sidebar in _quarto.yml turns the
chapter into a section entry listing its pages.

Only the heading levels, the moved text and those additions change; labels and prose are left as they are. A chapter
whose index.qmd has no such section heading (already split, or a notation page) is skipped. Afterwards rebuild the
cross-reference index with .venv/bin/python _filters/harvest.py.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIP = {"notation", "glossary", "conventions", "preface"}
SECTION = re.compile(r"^## (.*?)\s*\{#(sec-[\w-]+)([^}]*)\}\s*$")
FENCE = re.compile(r"^\s*(`{3,}|~{3,})")
DIV_OPEN = re.compile(r"^\s*:{3,}\s*\S")
DIV_CLOSE = re.compile(r"^\s*:{3,}\s*$")
ID = re.compile(r"\{#([A-Za-z][\w:.-]*)")


def scan(lines):
    """For each line, True when it is outside code fences and ::: divs (and is not a fence or div line itself)."""
    out, fence, depth = [], None, 0
    for line in lines:
        m = FENCE.match(line)
        if fence:
            out.append(False)
            if m and m.group(1)[0] == fence[0] and len(m.group(1)) >= len(fence) and not line.strip()[len(m.group(1)):].strip():
                fence = None
            continue
        if m:
            fence = m.group(1)
            out.append(False)
            continue
        if DIV_CLOSE.match(line):
            depth = max(depth - 1, 0)
            out.append(False)
            continue
        if DIV_OPEN.match(line):
            depth += 1
            out.append(False)
            continue
        out.append(depth == 0)
    return out


def ids_outside_code(lines):
    fence, out = None, []
    for line in lines:
        m = FENCE.match(line)
        if fence:
            if m and m.group(1)[0] == fence[0] and len(m.group(1)) >= len(fence) and not line.strip()[len(m.group(1)):].strip():
                fence = None
            continue
        if m:
            fence = m.group(1)
            continue
        out += ID.findall(line)
    return out


TEX = {r"\mathbb{R}^n": "ℝⁿ", r"\mathbb{R}": "ℝ", r"\mathbb{C}": "ℂ"}


def plain(markdown):
    """A heading as plain text for the page title: no links, emphasis, escapes or maths markup."""
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", markdown)
    for tex, char in TEX.items():
        text = text.replace(tex, char)
    text = re.sub(r"\*\*|`|\$", "", text)
    return re.sub(r"\\(.)", r"\1", text).strip()


def front_matter(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    return (m.group(0), text[m.end():]) if m else ("", text)


def page_name(slug, chapter):
    if slug == f"sec-{chapter}-exercises" or slug.endswith("-exercises") and "exercises" in slug:
        return "exercises"
    return slug[len("sec-"):]


def split(tutorial, chapter, dry):
    path = ROOT / tutorial / chapter / "index.qmd"
    text = path.read_text(encoding="utf-8")
    front, body = front_matter(text)
    title = re.search(r'pagetitle:\s*"?(.*?)"?\s*$', front, re.M).group(1)
    lines = body.split("\n")
    out = scan(lines)
    starts = [i for i, l in enumerate(lines) if out[i] and SECTION.match(l)]
    if len(starts) < 2:
        return None
    stray = [l for i, l in enumerate(lines) if out[i] and l.startswith("## ") and not SECTION.match(l)]
    if stray:
        sys.exit(f"{tutorial}/{chapter}: '##' headings without a sec- label outside divs: {stray[:3]}")
    preamble = lines[:starts[0]]
    while preamble and not preamble[-1].strip():
        preamble.pop()
    pages, moved = [], {}
    for k, s in enumerate(starts):
        end = starts[k + 1] if k + 1 < len(starts) else len(lines)
        heading, slug, attrs = SECTION.match(lines[s]).groups()
        name = page_name(slug, chapter)
        if name in {p[0] for p in pages} or name == "index":
            sys.exit(f"{tutorial}/{chapter}: two sections map to {name}.qmd")
        chunk = lines[s + 1:end]
        mask = out[s + 1:end]
        shifted = [l[1:] if m and re.match(r"^#{3,6} ", l) else l for l, m in zip(chunk, mask)]
        while shifted and not shifted[-1].strip():
            shifted.pop()
        pagetitle = f"{title}: exercises" if name == "exercises" else plain(heading)
        content = (f'---\npagetitle: {json.dumps(pagetitle, ensure_ascii=False)}\n---\n\n# {heading} {{#{slug}{attrs}}}\n'
                   + "\n".join(shifted) + "\n")
        pages.append((name, slug, content))
        for label in ids_outside_code(lines[s:end]):
            moved.setdefault(label, f"{name}.html")
    grouped = {}
    for label, page in moved.items():
        grouped.setdefault(page, []).append(label)
    intro = "\n".join(preamble)
    missing = [slug for _, slug, _ in pages if f"@{slug}" not in intro]
    index = front + "\n".join(preamble) + "\n"
    if missing:
        index += "\nThe sections, in order:\n\n" + "".join(f"- @{slug}\n" for _, slug, _ in pages)
    index += ("\n<!-- Forwards links written before the chapter was split into section pages (index.html#<label>) to "
              "the page that now holds the label. Generated by _filters/split_chapters.py; do not edit. -->\n"
              "```{=html}\n<script>\n(function () {\n  var pages = "
              + json.dumps(grouped, separators=(",", ":"))
              + ";\n  var label = decodeURIComponent(location.hash.slice(1));\n"
              "  for (var page in pages) if (label && pages[page].indexOf(label) >= 0) "
              "return location.replace(page + location.hash);\n})();\n</script>\n```\n")
    if dry:
        print(f"{tutorial}/{chapter}: {len(pages)} pages, {len(moved)} labels forwarded"
              + (f", section list added ({len(missing)} not in the introduction)" if missing else ""))
        for name, slug, content in pages:
            print(f"   {name}.qmd  ({slug}, {content.count(chr(10))} lines)")
        return pages
    for name, _, content in pages:
        target = ROOT / tutorial / chapter / f"{name}.qmd"
        if target.exists():
            sys.exit(f"{target} exists")
        target.write_text(content, encoding="utf-8")
    path.write_text(index, encoding="utf-8")
    sidebar(tutorial, chapter, title, [n for n, _, _ in pages])
    return pages


def sidebar(tutorial, chapter, title, names):
    cfg = ROOT / "_quarto.yml"
    text = cfg.read_text(encoding="utf-8")
    entry = f"{tutorial}/{chapter}/index.qmd"
    m = re.search(rf"^( *)- {re.escape(entry)}\s*$", text, re.M)
    if not m:
        sys.exit(f"_quarto.yml: no plain sidebar entry '- {entry}'")
    pad = m.group(1)
    block = (f'{pad}- section: "{title}"\n{pad}  href: {entry}\n{pad}  contents:\n'
             + "".join(f"{pad}    - {tutorial}/{chapter}/{n}.qmd\n" for n in names))
    cfg.write_text(text[:m.start()] + block.rstrip("\n") + text[m.end():], encoding="utf-8")


def chapters(tutorial):
    cfg = (ROOT / "_quarto.yml").read_text(encoding="utf-8")
    found = re.findall(rf"^ *- (?:href: )?{re.escape(tutorial)}/([\w-]+)/index\.qmd\s*$", cfg, re.M)
    return [c for c in dict.fromkeys(found) if c not in SKIP]


def main(argv):
    dry = "--dry-run" in argv
    args = [a for a in argv if not a.startswith("--")]
    if not args:
        print(__doc__)
        return 2
    tutorial, named = args[0].rstrip("/"), args[1:]
    for chapter in named or chapters(tutorial):
        if split(tutorial, chapter, dry) is None:
            print(f"{tutorial}/{chapter}: no sections to split, skipped")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
