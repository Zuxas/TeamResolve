"""Add description, Open Graph, Twitter card and canonical tags to public pages.

Idempotent: a tag a page already has is left alone. Run after adding a page:

    python tools/add_head_tags.py          (edit pages)
    python tools/add_head_tags.py --check  (exit 1 if a page is missing a tag)
"""
import html
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_sitemap import ROOT, SITE, pages  # same list of public pages

IMAGE = SITE + "images/team-resolve-logo.png"
DESCRIPTIONS = {
    "deck-guides.html": "Every Team Resolve deck guide for Modern, Standard and Pioneer: game plans, matchup notes and sideboard plans.",
}
TITLE = re.compile(r"<title>(.*?)</title>", re.S | re.I)
DESC = re.compile(r'<meta\s+name="description"\s+content="([^"]*)"', re.I)


def _file(page):
    return ROOT / (page + "index.html" if page == "" or page.endswith("/") else page)


def _description(page, title):
    if page in DESCRIPTIONS:
        return DESCRIPTIONS[page]
    m = re.match(r"archive/(\d{4})/(modern|pioneer|standard)/", page)
    if m:
        deck = re.split(r"\s+[—–|-]+\s+", title)[0].strip()
        return (f"Team Resolve {m.group(2).title()} playbook for {deck}: game plan, "
                f"matchups and sideboard guide. {m.group(1)} list.")
    return f"{title}."


def tags_for(page, text):
    """The tags this page is missing, as lines to insert after <title>."""
    title = html.unescape(TITLE.search(text).group(1)).strip()
    found = DESC.search(text)
    desc = html.unescape(found.group(1)) if found else _description(page, title)
    e = lambda s: html.escape(s, quote=True)
    wanted = [
        ('name="description"', f'<meta name="description" content="{e(desc)}">'),
        ('property="og:title"', f'<meta property="og:title" content="{e(title)}">'),
        ('property="og:description"', f'<meta property="og:description" content="{e(desc)}">'),
        ('property="og:image"', f'<meta property="og:image" content="{IMAGE}">'),
        ('property="og:url"', f'<meta property="og:url" content="{SITE + page}">'),
        ('property="og:type"', '<meta property="og:type" content="article">'),
        ('name="twitter:card"', '<meta name="twitter:card" content="summary">'),
        ('rel="canonical"', f'<link rel="canonical" href="{SITE + page}">'),
    ]
    return [line for marker, line in wanted if marker not in text]


if __name__ == "__main__":
    check, missing = "--check" in sys.argv, 0
    for page in pages():
        path = _file(page)
        text = path.read_text(encoding="utf-8")
        new = tags_for(page, text)
        if not new:
            continue
        missing += 1
        if check:
            print(f"{page or 'index.html'}: missing {len(new)} tag(s)")
            continue
        end = TITLE.search(text).end()
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(text[:end] + "\n" + "\n".join(new) + text[end:])
    print(f"{'pages missing tags' if check else 'pages updated'}: {missing}")
    sys.exit(1 if check and missing else 0)
