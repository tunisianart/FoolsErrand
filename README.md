# Tarot Reader

Static site: no build step.

## Run locally
`fetch("cards.json")` needs a web server (opening index.html directly won't work):

    python3 -m http.server 8000

then visit http://localhost:8000

## Deploy on GitHub Pages
Push these files to a repo, then Settings > Pages > Deploy from branch > `main` / root.

## Adding art later
1. Put images in `/images` (e.g. `images/major-00.jpg`).
2. In `cards.json`, set `"image": "images/major-00.jpg"`. Cards without an image keep showing text.
3. Reversed cards rotate automatically; no extra images needed.
Make sure you have the rights to any art you use.

## Customizing
- Rewrite meanings in `cards.json` (or edit and re-run `make_cards.py`).
- Add spreads in the `SPREADS` object at the top of `app.js`.
