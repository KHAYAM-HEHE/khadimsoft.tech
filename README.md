# khadimsoft.tech

The KhadimSoft website. It's a static site hosted on GitHub Pages, with its pages generated from data files by a small Python script.

## Editing content

All text is stored in `src/data/`:

| File | What it holds |
|---|---|
| `src/data/team.json` | Team members: name, role, bio, skills, photo, LinkedIn/GitHub |
| `src/data/services.json` | The 3 practices, every service page (copy, deliverables, FAQ…) and the home-page planner goals |
| `src/data/products.json` | Apps and games, plus their Google Play links once they're live |

After editing, rebuild and publish:

```
python src/build.py
git add -A && git commit -m "Update content" && git push
```

GitHub Pages republishes the site within about a minute.

- **Add a team member:** copy an entry in `team.json`. For a photo, put a square image in `assets/team/` and set `"photo": "/assets/team/name.jpg"`.
- **Launch an app:** in `products.json`, set `"link"` to the Play Store URL and `"status"` to `"Available now"`.
- **Add a service:** add an entry to `services.json`. The build creates its page, menu link, footer link and sitemap entry.

## Structure

```
src/build.py        Page generator (layout and templates)
src/render_images.py  Regenerates PNG icons, logo-1024.png and og-image.png via headless Edge/Chrome (needs `pip install websockets`)
src/images/og.html  Layout of the social share image
src/data/           Content
css/style.css       Styles and animations
js/main.js          Menu, hero blade, planner, process line, service search, contact brief
assets/             Logo (logo.svg, logo-white.svg, logo-1024.png), app icon (favicon.svg + PNGs), og-image.png
index.html, services/, about/, contact/, privacy.html, 404.html   Generated pages; don't edit by hand
```

## Preview locally

```
python -m http.server 8000
```
Then open http://localhost:8000

## Hosting

- **GitHub Pages:** repo `KHAYAM-HEHE/khadimsoft.tech`, branch `main`, served from the root. `CNAME` sets the custom domain.
- **DNS (get.tech):** `@` has A records pointing to 185.199.108–111.153, and `www` is a CNAME to `khayam-hehe.github.io`.
- **Subdomains:** each app can have its own DNS record. `portfolio.khadimsoft.tech` is hosted separately; leave its record alone.
- **Email:** ImprovMX forwards `hello@khadimsoft.tech` (MX and SPF records are already set).

## Google Play and LinkedIn

- **Website:** `https://khadimsoft.tech`
- **Privacy policy:** `https://khadimsoft.tech/privacy.html`
- **LinkedIn logo:** `assets/icon-512.png` (square). The full wordmark is `assets/logo-1024.png`, and the link preview image is `assets/og-image.png`.
