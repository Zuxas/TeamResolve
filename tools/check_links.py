"""Check that every local link on the site points at a file that exists.

    python tools/check_links.py        (exit 1 and list the broken ones)

Checks href/src in every .html file outside graphify-out/. External links
(http, mailto, data, javascript) and bare #anchors are not checked.
"""
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parent.parent
SKIP_DIRS = {"graphify-out", ".git", "node_modules"}
LINK = re.compile(r'''(?:href|src)\s*=\s*["']([^"'<>]+)["']''', re.I)
REFRESH = re.compile(r'''http-equiv=["']refresh["'][^>]*url=([^"'>\s]+)''', re.I)


def broken():
    out = []
    for page in sorted(ROOT.rglob("*.html")):
        if SKIP_DIRS & set(page.relative_to(ROOT).parts):
            continue
        text = page.read_text(encoding="utf-8", errors="replace")
        for link in LINK.findall(text) + REFRESH.findall(text):
            parts = urlsplit(link)
            if parts.scheme or link.startswith(("//", "#")) or "${" in link or "{{" in link:
                continue
            path = unquote(parts.path)
            if not path:
                continue
            # /TeamResolve/... is the site root on GitHub Pages
            target = (ROOT / path.removeprefix("/TeamResolve/") if path.startswith("/TeamResolve/")
                      else ROOT / path.lstrip("/") if path.startswith("/")
                      else page.parent / path)
            if target.is_dir():
                target = target / "index.html"
            if not target.exists():
                out.append((page.relative_to(ROOT).as_posix(), link))
    return out


if __name__ == "__main__":
    bad = broken()
    for page, link in bad:
        print(f"{page}: {link}")
    print(f"broken local links: {len(bad)}")
    sys.exit(1 if bad else 0)
