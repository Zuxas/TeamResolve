"""Write sitemap.xml for the public pages. Run from anywhere:

    python tools/build_sitemap.py          (rewrite sitemap.xml)
    python tools/build_sitemap.py --check  (exit 1 if sitemap.xml is out of date)

Listed: root pages, journey/, and every playbook (the 2026 lists live under
archive/2026/). Not listed: redirect stubs (a page whose only job is a meta
refresh to the page that is listed), the 404 page, the playbook template,
font demos.
"""
import sys
from pathlib import Path
from xml.sax.saxutils import escape

SITE = "https://zuxas.github.io/TeamResolve/"
ROOT = Path(__file__).resolve().parent.parent
FOLDERS = ("journey", "modern", "pioneer", "standard", "archive")
SKIP = {"404.html", "playbook-template.html"}


def pages():
    found = [p for p in ROOT.glob("*.html") if p.name not in SKIP]
    for folder in FOLDERS:
        found += (ROOT / folder).rglob("*.html")
    found = [p for p in found
             if 'http-equiv="refresh"' not in p.read_text(encoding="utf-8", errors="replace")[:2000]]
    rel = sorted(p.relative_to(ROOT).as_posix() for p in found)
    # index.html is served at the folder URL
    return ["" if r == "index.html" else r[:-len("index.html")] if r.endswith("/index.html") else r
            for r in rel]


def render():
    urls = "".join(f"  <url><loc>{escape(SITE + p)}</loc></url>\n" for p in pages())
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            f"{urls}</urlset>\n")


if __name__ == "__main__":
    target = ROOT / "sitemap.xml"
    if "--check" in sys.argv:
        if not target.exists() or target.read_text(encoding="utf-8") != render():
            sys.exit("sitemap.xml is out of date: run python tools/build_sitemap.py")
        print(f"sitemap.xml lists {len(pages())} pages")
    else:
        target.write_text(render(), encoding="utf-8", newline="\n")
        print(f"sitemap.xml: {len(pages())} pages")
