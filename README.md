# shenglilab.com

Lab website, served by GitHub Pages (Jekyll builds it automatically on every commit).

## Editing

All content lives in `_data/`:

| File | What it holds |
|---|---|
| `lab.yml` | Tagline, research areas, PI bio, Join us text, contact |
| `people.yml` | Current members and alumni (photos go in `assets/img/`) |
| `publications.yml` | Papers grouped by year, newest first |
| `software.yml` | Tools and links |
| `news.yml` | News items, newest first |

Edit a file on github.com, commit, and the site updates in about a minute.

## Local preview

`python3 build_preview.py` writes `_preview/index.html` (needs `pip install python-liquid pyyaml`).
