# LVX Monitor — GitHub Edition

A standalone, portable copy of the LVX Monitor dashboard for **LVX Financial**.
It shows the numbers for every LVX platform in one place — followers, views,
engagement, post counts, and the top posts — with a "last updated" stamp.

**Monitor only.** This page reports numbers. It cannot post, edit, or change
anything on any platform.

## Files

| File | What it is |
|---|---|
| `index.html` | The dashboard. One self-contained page (inline CSS/JS, no build step). |
| `data.json` | All the numbers. Edit this file to update the dashboard. |
| `logo.jpg` | The LVX Financial logo (round gold-ring seal on navy). |
| `update_data.py` | Small helper: validates `data.json` and prints update instructions. Python standard library only, no API keys. |
| `README.md` | This file. |

## Put it on GitHub (GitHub Pages)

1. On github.com, create a new repository (for example `lvx-monitor`). Public
   repos get free GitHub Pages.
2. Upload these files to the repo (drag-and-drop on the repo page works, or
   use git: `git add . && git commit -m "LVX Monitor" && git push`).
3. In the repo, go to **Settings → Pages**.
4. Under "Build and deployment", set **Source: Deploy from a branch**,
   **Branch: main**, folder **/ (root)**. Save.
5. GitHub gives you a URL like `https://<username>.github.io/lvx-monitor/`.
   That link opens the dashboard on any device — phone, computer, TV browser.

You can also just open `index.html` locally. Note: some browsers block a page
from loading a separate `data.json` file off disk. If the page shows a
"could not load data.json" message, run a tiny local server instead:

```bash
cd lvx-monitor-github
python3 -m http.server 8000
# then open http://localhost:8000
```

On GitHub Pages this is not an issue — `data.json` loads normally.

## Update the numbers

1. Open `data.json` in any text editor (or on github.com, open the file and
   click the pencil icon).
2. Change the numbers: each platform has `views`, `followers`, `engagement`,
   and `posts`. Use `null` when a platform doesn't publish that number.
3. Update the top posts list under `top_posts` (title, platform, views,
   engagement, link).
4. Update `_meta.updated` (ISO timestamp) and `_meta.updated_display`
   (the human-readable stamp shown on the page).
5. Save / commit. On GitHub Pages the new numbers appear within a minute
   or two.
6. Optional check before committing:

```bash
python3 update_data.py
```

It validates the JSON, lists every platform, and warns about missing fields.

**Every field in v1 is manual.** The `_meta` section at the top of
`data.json` says so in the file itself.

## Why manual? (auto-refresh note)

Pulling numbers automatically from Facebook, Instagram, YouTube, TikTok,
Reddit, Spotify, and Substack requires each platform's API access token,
app review, and stored secrets — none of which belong in a public GitHub
repo. So v1 is **manual / semi-manual by design**: check the numbers (the
Muse LVX Monitor space gathers them), type them into `data.json`, commit.
A future v2 could add a private scheduled script with tokens kept outside
the repo.

## Brand

Navy / gold / cyan, corporate LVX style. Logo: `logo.jpg` — use this exact
file, not a redrawn version.
