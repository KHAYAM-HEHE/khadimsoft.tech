# khadimsoft.tech

The KhadimSoft website: plain HTML, CSS and JavaScript. It has no build step, so any static host can serve this folder as it is.

```
index.html        Landing page (Services, Products, Team, Contact)
privacy.html      Privacy policy (link this in Google Play Console)
404.html          Not-found page
css/style.css     All styles
js/main.js        Mobile menu, scroll reveal, footer year
assets/           Logo, favicons, LinkedIn/social share image (og-image.png)
CNAME             Custom domain for GitHub Pages
robots.txt, sitemap.xml, site.webmanifest
```

## Preview locally

```
python -m http.server 8000
```
Then open http://localhost:8000

## Deploy (free): GitHub Pages

1. Create a GitHub repo (for example `khadimsoft.tech`) and push this folder to it.
2. In the repo, open **Settings → Pages**, set **Source** to `Deploy from a branch`, and choose `main` / `/ (root)`.
3. At your domain registrar, add these DNS records for `khadimsoft.tech`:
   - `A` records for `@` → `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`
   - `CNAME` for `www` → `<your-github-username>.github.io`
4. Back in **Settings → Pages**, confirm the custom domain and tick **Enforce HTTPS** once it is available.

Cloudflare Pages and Netlify also work: point them at this folder, then follow their custom-domain steps. You can delete `CNAME` if you don't use GitHub Pages.

## Subdomains for apps

Every app can have its own subdomain, such as `quran.khadimsoft.tech`, `geekarena.khadimsoft.tech` or `mic.khadimsoft.tech`. For each one, add a `CNAME` (or `A`) DNS record that points the subdomain at wherever that app is hosted. The main site does not need any changes.

## Google Play developer account

- **Website:** `https://khadimsoft.tech`
- **Privacy policy URL:** `https://khadimsoft.tech/privacy.html`. Before you publish each app, add an app-specific section or page that matches its Play "Data safety" form.
- **Developer email:** set up `hello@khadimsoft.tech`. Zoho Mail has a free plan, Cloudflare Email Routing can forward to Gmail for free, and Google Workspace is a paid option. Google may verify that the website belongs to you through Search Console.

## LinkedIn

When you share `https://khadimsoft.tech`, LinkedIn shows `assets/og-image.png` as the preview image. Use `assets/icon-512.png` as the company-page logo. If LinkedIn shows an old preview, refresh it with the LinkedIn Post Inspector.

## Editing content

- **Team:** in `index.html`, find `TEAM MEMBER TEMPLATE` and copy that block once for each person. Put photos in `assets/team/`.
- **Launching an app:** in the matching product card, replace the "Coming soon" pill with the Play Store link. The comment above the products grid shows the exact markup.
- **Email address:** search for `hello@khadimsoft.tech` and replace it if you use a different address.
