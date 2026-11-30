# Contributing

## Changing a page

1. Branch from `main`.
2. Edit, then preview (`python -m http.server 8000`).
3. Run the three checks in the README.
4. Open a pull request. The same checks run there. Merging to `main` publishes the change.

## Adding or updating a playbook

1. Copy `playbook-template.html` into the format folder and name it `<deck>-playbook.html`.
2. Wrap card names in `<span class="c">Card Name</span>` so the tooltip script finds them. Use the full card name. If the text should show a nickname, keep the nickname on screen and put the real name in `data-card`: `<span class="c" data-card="Phlage, Titan of Fire's Fury">Phlage</span>`. Do not wrap deck names.
3. Check the decklist adds up: 60 main, 15 sideboard.
4. Add the playbook to `deck-guides.html`.
5. Run `python tools/build_sitemap.py` and `python tools/add_head_tags.py`, then the checks.

## What not to commit

Working notes, intake forms, source lists and anything with a path from your own machine. `.gitignore` covers the usual ones.
