# Kento Nozawa — personal website

A minimal, one-page professional profile built with Pelican.

## Local preview

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pelican content -s pelicanconf.py -o output
python -m http.server --directory output 8000
```

Open <http://localhost:8000>.

## Before publishing

Replace the two placeholders in `pelicanconf.py`:

- `RESUME_URL`: Google Drive resume link
- `GOOGLE_SCHOLAR_URL`: Google Scholar profile link

The biography is in `content/pages/home.md`.
The layout and styling are in `theme/templates/` and `theme/static/css/style.css`.

## Migrating the Jekyll blog

Convert the existing posts into `content/posts/`:

```bash
python tools/migrate_jekyll_posts.py /path/to/jekyll/_posts content/posts
```

The profile links to a small `Writing` archive. Posts are grouped into English and Japanese by their `Lang` metadata, and their URLs use `/YYYY/MM/slug/`. Review converted posts for Liquid tags, includes, images, and mathematics before publishing.

## GitHub Pages

The included GitHub Actions workflow builds the site with Pelican and deploys it to GitHub Pages. In the repository settings, set **Pages → Build and deployment → Source** to **GitHub Actions**.
