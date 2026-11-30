# Team Resolve

The Team Resolve site: Magic: The Gathering playbooks for Modern, Standard and Pioneer, a Modern meta table, and the team pages.

Live at **https://zuxas.github.io/TeamResolve/**. GitHub Pages serves the `main` branch as it is: there is no build step, and a merge to `main` is a deploy.

## Layout

| Path | What |
|---|---|
| `index.html`, `meta.html`, `deck-guides.html`, `deckbuilding.html`, `analyze.html`, `team.html` | The pages in the top navigation |
| `zuxas.html`, `tien.html`, `urbae.html`, `foxy.html`, `troubleshot.html` | Player pages |
| `journey/` | Season journal |
| `archive/2026/{modern,pioneer,standard}/` | The 45 playbooks (2026 lists) |
| `modern/`, `pioneer/`, `standard/` | Redirect stubs to the archived playbooks, so old links keep working. |
| `data/modern-meta.json` | The meta table on `meta.html`. Generated; see below |
| `styles.css`, `card-tooltips.js`, `fonts/`, `images/` | Shared assets |
| `404.html`, `sitemap.xml` | Served by GitHub Pages; the sitemap is generated |
| `tools/` | Scripts for checking and generating (below) |

## Preview locally

```
python -m http.server 8000
```

Then open http://localhost:8000/. Opening the files directly also works for everything except the meta table, which is loaded with `fetch`.

## Links

Use relative links (`../../../styles.css` from a playbook, `images/x.png` from a root page). The one exception is `404.html`, which uses `/TeamResolve/...` because it is served for missing URLs at any depth.

## Checks

These run on every push and pull request (`.github/workflows/site-check.yml`). Run them before you push:

```
python tools/check_links.py            # every local href/src points at a file
python tools/build_sitemap.py --check  # sitemap.xml lists the current pages
python tools/add_head_tags.py --check  # description, Open Graph, canonical on every page
```

If you added or moved a page, drop `--check` from the last two to update the sitemap and add the tags.

## The meta table

`data/modern-meta.json` is exported from the analyzer database by `scripts/generate_site_data.py` in the [mtg-meta-analyzer](https://github.com/Zuxas/mtg-meta-analyzer) repo and committed here. Nothing regenerates it on a schedule (#4), so check the date under the table before quoting it.
