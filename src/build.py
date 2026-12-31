#!/usr/bin/env python3
"""Generate the KhadimSoft static site from src/data/*.json.

    python src/build.py

Edit content in src/data/ (services, team, products), then run this script.
It rewrites the HTML pages and sitemap in the repository root.
"""
import datetime
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = Path(__file__).resolve().parent / "data"
SITE = "https://khadimsoft.tech"
EMAIL = "hello@khadimsoft.tech"
ADSENSE = "ca-pub-8274108592284027"


def load(name):
    return json.loads((DATA / f"{name}.json").read_text(encoding="utf-8"))


SVC = load("services")
TEAM = load("team")
PRODUCTS = load("products")
CATEGORIES = SVC["categories"]
CATS = {c["id"]: c for c in CATEGORIES}
SERVICES = SVC["services"]
BY_SLUG = {s["slug"]: s for s in SERVICES}
e = html.escape

# --------------------------------------------------------------------------- icons
ICONS = {
    "bot": '<rect x="4" y="8" width="16" height="12" rx="3"/><path d="M12 8V5M9 13.5h.01M15 13.5h.01M9.5 17h5"/><circle cx="12" cy="3.6" r="1.4"/>',
    "dbsearch": '<ellipse cx="10" cy="5.5" rx="7" ry="2.5"/><path d="M3 5.5v10c0 1.4 3.1 2.5 7 2.5M17 5.5V10M3 10.5c0 1.4 3.1 2.5 7 2.5"/><circle cx="17" cy="16" r="3"/><path d="M19.2 18.2l2.3 2.3"/>',
    "workflow": '<rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/><path d="M10 6.5h4a3 3 0 013 3V14M14 17.5h-4a3 3 0 01-3-3V10"/>',
    "plug": '<path d="M9 2.5v5M15 2.5v5M6 7.5h12v3.5a6 6 0 01-12 0zM12 17v4.5"/>',
    "chart": '<path d="M3.5 3.5v17h17"/><path d="M7.5 15l4-4 3 3 5.5-6.5"/>',
    "phone": '<rect x="6.5" y="2.5" width="11" height="19" rx="2.5"/><path d="M11 18.5h2"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.7 3.8 5.7 3.8 9s-1.3 6.3-3.8 9c-2.5-2.7-3.8-5.7-3.8-9S9.5 5.7 12 3z"/>',
    "layers": '<path d="M12 3l9 5-9 5-9-5z"/><path d="M3 12.5l9 5 9-5M3 17l9 5 9-5"/>',
    "server": '<rect x="3" y="4" width="18" height="7" rx="2"/><rect x="3" y="13" width="18" height="7" rx="2"/><path d="M7 7.5h.01M7 16.5h.01M11 7.5h6M11 16.5h6"/>',
    "gamepad": '<rect x="2.5" y="7" width="19" height="11" rx="5.5"/><path d="M7.5 11v3M6 12.5h3M15 11.5h.01M17.5 13.5h.01"/>',
    "pen": '<path d="M12 19l7-7 3 3-7 7zM18 13l-1.5-7.5L2 2l3.5 14.5L13 18z"/><path d="M2 2l7.6 7.6"/><circle cx="11" cy="11" r="2"/>',
    "cloud": '<path d="M7 18.5a4.5 4.5 0 01-.6-9A6 6 0 0118 10a4.3 4.3 0 01-.5 8.5z"/>',
    "megaphone": '<path d="M3.5 10.5v3a1 1 0 001 1H7l5 4.5V5L7 9.5H4.5a1 1 0 00-1 1zM15.5 8.5a5 5 0 010 7M18.5 6a8.5 8.5 0 010 12"/>',
    "film": '<rect x="3" y="3" width="18" height="18" rx="2.5"/><path d="M7.5 3v18M16.5 3v18M3 8h4.5M3 12h18M3 16h4.5M16.5 8H21M16.5 16H21"/>',
    "sparkles": '<path d="M11 3l1.9 4.9L17.8 9.8l-4.9 1.9L11 16.6l-1.9-4.9-4.9-1.9 4.9-1.9z"/><path d="M18.5 14.5l.9 2.1 2.1.9-2.1.9-.9 2.1-.9-2.1-2.1-.9 2.1-.9z"/>',
    "share": '<circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="M8.6 13.5l6.8 4M15.4 6.5l-6.8 4"/>',
    "wand": '<path d="M15 4V2M15 16v-2M8 9h2M20 9h2M17.8 11.8L19 13M17.8 6.2L19 5M3 21l9-9M12.2 6.2L11 5"/>',
    "book": '<path d="M4 5.5C4 4.7 4.7 4 5.5 4H11v16H5.5c-.8 0-1.5-.7-1.5-1.5zM20 5.5c0-.8-.7-1.5-1.5-1.5H13v16h5.5c.8 0 1.5-.7 1.5-1.5z"/>',
    "swords": '<path d="M5 19L19 5M14 5h5v5M5 5l5 5M14 14l5 5M19 14v5h-5"/>',
    "target": '<circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="3.5"/><path d="M12 1.5v4M12 18.5v4M1.5 12h4M18.5 12h4"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "ext": '<path d="M7 17L17 7M8.5 7H17v8.5"/>',
    "check": '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
    "chev": '<path d="M6 9l6 6 6-6"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="M3.5 6.5l8.5 6.5 8.5-6.5"/>',
    "plus": '<path d="M12 5v14M5 12h14"/>',
    "pin": '<path d="M12 21s-7-6.2-7-11.5a7 7 0 0114 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "heart": '<path d="M12 20s-7.5-4.6-7.5-10.2A4.3 4.3 0 0112 7.3a4.3 4.3 0 017.5 2.5C19.5 15.4 12 20 12 20z"/>',
    "rocket": '<path d="M5 15c-1.5 1.5-2 5-2 5s3.5-.5 5-2M9 15l-3-3c1-4 4.5-8.5 12-9-.5 7.5-5 11-9 12z"/><circle cx="14.5" cy="9.5" r="1.8"/>',
    "users": '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0113 0M16 4.5a3.5 3.5 0 010 7M18 14.5a6.5 6.5 0 013.5 5.5"/>',
    "key": '<circle cx="8" cy="15" r="4.5"/><path d="M11.2 11.8L20 3M16.5 6.5l3 3M14 9l2 2"/>',
}


def icon(name, cls="ico"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{ICONS[name]}</svg>'


WORD = ('<path d="M28 28v84M78 20L44 70l34 50"/><path d="M118 28v84M168 28v84M118 70h50"/>'
        '<path d="M200 112V28h53v84M200 72h53"/><path d="M288 28h32q18 0 18 18v48q0 18-18 18h-32z"/>'
        '<path d="M372 28h46M395 28v84M372 112h46"/><path d="M452 112V28M504 112V28"/><path d="M452 28l26 42 26-42" stroke-linecap="butt"/>')
BLADE = ("M20 286L21 163L70 160L69 199C95 170 120 156 160 156C260 158 340 180 410 178C470 176 520 160 560 116"
         "C552 150 520 190 459 214C400 236 300 238 230 230C170 224 130 214 105 214C80 220 50 250 20 286Z")


def logo_mark(uid):
    return (f'<svg class="logo" viewBox="12 12 556 282" aria-hidden="true">'
            f'<clipPath id="cap-{uid}"><rect x="0" y="20" width="600" height="100"/></clipPath>'
            f'<g class="logo__word" clip-path="url(#cap-{uid})">{WORD}</g>'
            f'<path class="logo__blade" d="{BLADE}"/></svg>')


def brand(uid):
    return f'<a class="brand" href="/" aria-label="KhadimSoft home">{logo_mark(uid)}</a>'


BIGMARK = f'<svg class="blade" viewBox="18 112 546 178" preserveAspectRatio="xMinYMid meet" aria-hidden="true"><path d="{BLADE}"/></svg>'

EMBLEMS = {
    "book": '<path class="em-page" d="M60 34c-10-8-26-10-42-8v58c16-2 32 0 42 8z" fill="none" stroke="currentColor" stroke-width="5" stroke-linejoin="round"/>'
            '<path d="M60 34c10-8 26-10 42-8v58c-16-2-32 0-42 8z" fill="currentColor"/>'
            '<path class="em-lines" d="M28 42h20M28 52h22M28 62h18M28 72h21" stroke="currentColor" stroke-width="3" stroke-linecap="round"/>'
            '<path class="em-mark" d="M84 26h14v36l-7-6-7 6z" fill="var(--red)"/>',
    "swords": '<path class="em-left" d="M16 28l34 32-34 32" fill="none" stroke="currentColor" stroke-width="11" stroke-linecap="square"/>'
              '<path class="em-right" d="M104 28L70 60l34 32" fill="none" stroke="currentColor" stroke-width="11" stroke-linecap="square"/>'
              '<path class="em-spark" d="M60 42l5 13 13 5-13 5-5 13-5-13-13-5 13-5z" fill="var(--red)"/>',
    "target": '<g class="em-scope"><circle cx="60" cy="60" r="42" fill="none" stroke="currentColor" stroke-width="5"/>'
              '<path d="M60 6v24M60 90v24M6 60h24M90 60h24" stroke="currentColor" stroke-width="5"/></g>'
              '<circle class="em-ring" cx="60" cy="60" r="22" fill="none" stroke="currentColor" stroke-width="5"/>'
              '<circle class="em-dot" cx="60" cy="60" r="8" fill="var(--red)"/>',
}


def emblem(name):
    return f'<svg class="emblem" viewBox="0 0 120 120" aria-hidden="true">{EMBLEMS[name]}</svg>'


# --------------------------------------------------------------------------- layout
FONTS = "https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600;700&family=Sofia+Sans+Condensed:wght@700;800&display=swap"


def head(title, desc, path, extra=""):
    url = SITE + path
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<script>document.documentElement.classList.add('js')</script>
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#ffffff" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#120d0b" media="(prefers-color-scheme: dark)">
<meta property="og:type" content="website">
<meta property="og:site_name" content="KhadimSoft">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="627">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{SITE}/assets/og-image.png">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/assets/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="/css/style.css">
<link rel="stylesheet" href="{FONTS}" media="print" onload="this.media='all'">
<noscript><link rel="stylesheet" href="{FONTS}"></noscript>
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client={ADSENSE}" crossorigin="anonymous"></script>
{extra}</head>"""


def header(active=""):
    cols = ""
    for c in CATEGORIES:
        links = "".join(f'<a class="mega__link" href="/services/{s["slug"]}/">{e(s["title"])}</a>'
                        for s in SERVICES if s["category"] == c["id"])
        cols += f'<div><p class="mega__title">{e(c["name"])}</p>{links}</div>'

    def cur(key):
        return ' aria-current="page"' if active == key else ""

    return f"""<a class="skip" href="#main">Skip to content</a>
<header class="nav">
  <div class="wrap nav__inner">
    {brand("nav")}
    <nav class="nav__menu" id="nav-menu" aria-label="Primary">
      <div class="has-mega">
        <a class="nav__link" href="/services/"{cur("services")}>Services {icon("chev")}</a>
        <div class="mega"><div class="mega__inner">{cols}<a class="go mega__all" href="/services/">All {len(SERVICES)} services {icon("arrow", "ico ico--sm")}</a></div></div>
      </div>
      <a class="nav__link" href="/#products">Products</a>
      <a class="nav__link" href="/about/"{cur("about")}>About</a>
      <a class="nav__link" href="/about/#team">Team</a>
      <a class="btn btn--sm" href="/contact/">Start a project</a>
    </nav>
    <button class="nav__toggle" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="nav-menu"><span></span><span></span></button>
  </div>
</header>"""


def footer():
    cols = ""
    for c in CATEGORIES:
        links = "".join(f'<a href="/services/{s["slug"]}/">{e(s["title"])}</a>' for s in SERVICES if s["category"] == c["id"])
        cols += f'<div class="footer__col"><h4>{e(c["name"])}</h4>{links}</div>'
    return f"""<footer class="footer">
  <div class="wrap">
    <div class="footer__top">
      <div class="footer__about">
        {brand("foot")}
        <p>A software and creative studio from Islamabad. AI systems, apps, web platforms, ads and video.</p>
        <a class="mail" href="mailto:{EMAIL}">{EMAIL}</a>
      </div>
      {cols}
      <div class="footer__col"><h4>Company</h4>
        <a href="/about/">About</a><a href="/about/#team">Team</a><a href="/#products">Products</a><a href="/contact/">Contact</a><a href="/privacy.html">Privacy policy</a>
      </div>
    </div>
    <div class="footer__bottom"><p>© <span data-year>{datetime.date.today().year}</span> KhadimSoft</p><p>khadimsoft.tech</p></div>
  </div>
</footer>
<script src="/js/main.js" defer></script>
</body>
</html>
"""


def page(title, desc, path, body, active="", extra_head=""):
    return head(title, desc, path, extra_head) + "\n<body>\n" + header(active) + '\n<main id="main">\n' + body + "\n</main>\n" + footer()


# --------------------------------------------------------------------------- components
def sec_head(title, sub=""):
    sub_html = f"<p>{sub}</p>" if sub else ""
    return f'<div class="head"><h2>{title}</h2>{sub_html}</div>'


def cta_band():
    return f"""<section class="band band--red"><div class="wrap cta">
  <h2>Have a project in mind?</h2>
  <div>
    <p>Tell us what you're building. We'll reply within a day or two with next steps.</p>
    <div class="cta__actions"><a class="btn" href="/contact/">Start a project {icon("arrow", "ico ico--sm")}</a><a class="go" href="mailto:{EMAIL}">{EMAIL}</a></div>
  </div>
</div></section>"""


def route(steps):
    items = "".join(f'<li><span class="stop" aria-hidden="true"></span><h3>{e(s["t"])}</h3><p>{e(s["d"])}</p></li>' for s in steps)
    return (f'<div class="route"><span class="route__fill" aria-hidden="true"></span>'
            f'<span class="route__token" aria-hidden="true"></span><ol>{items}</ol></div>')


def member(m, full=False):
    if m.get("photo"):
        pic = f'<img class="member__photo" src="{e(m["photo"])}" alt="{e(m["name"])}" loading="lazy">'
    else:
        pic = f'<div class="mono" aria-hidden="true">{e(m["initials"])}</div>'
    labels = {"linkedin": "LinkedIn", "github": "GitHub", "website": "Website"}
    links = "".join(f'<a href="{e(m["links"][k])}" target="_blank" rel="noopener">{v}</a>'
                    for k, v in labels.items() if m.get("links", {}).get(k))
    links_html = f'<div class="member__links">{links}</div>' if links else ""
    skills = m["skills"] if full else m["skills"][:4]
    skills_html = f'<p class="member__skills">{e(", ".join(skills))}</p>' if skills else ""
    return f"""<article class="member" id="{e(m["id"])}">
  {pic}
  <div class="member__body">
    <h3>{e(m["name"])}</h3>
    <p class="member__role">{e(m["role"])}</p>
    <p class="member__text">{e(m["bio"] if full else m["short"])}</p>
    {skills_html}
    {links_html}
  </div>
</article>"""


def join_row():
    return """<article class="member member--open">
  <div class="mono" aria-hidden="true">+</div>
  <div class="member__body">
    <h3>Join us</h3>
    <p class="member__text">We're looking for developers, designers, editors and creators who like shipping real things. <a href="/contact/">Get in touch</a>.</p>
  </div>
</article>"""


def product(p):
    feats = "".join(f"<li>{e(f)}</li>" for f in p["features"])
    right = (f'<a class="btn btn--sm" href="{e(p["link"])}" target="_blank" rel="noopener">Get it on Google Play</a>'
             if p.get("link") else f'<span>{e(p["platform"])}</span>')
    status = (f'<a class="product__web" href="{e(p["web"])}" target="_blank" rel="noopener">Play on the web</a>'
              if p.get("web") else f'<b>{e(p["status"])}</b>')
    return f"""<article class="product" id="{e(p["id"])}">
  {emblem(p["icon"])}
  <p class="product__tag">{e(p["tag"])}</p>
  <h3>{e(p["name"])}</h3>
  <p class="product__desc">{e(p["desc"])}</p>
  <ul class="product__feats">{feats}</ul>
  <div class="product__foot">{status}{right}</div>
</article>"""


def service_row(s):
    c = CATS[s["category"]]
    words = " ".join([s["title"], s["blurb"], s["headline"], " ".join(s["stack"]), c["name"]]).lower()
    return f"""<a class="row" href="/services/{s["slug"]}/" data-cat="{s["category"]}" data-words="{e(words)}">
  <h3>{e(s["title"])}</h3><span class="row__cat">{e(c["name"])}</span><p>{e(s["blurb"])}</p>{icon("arrow")}
</a>"""


# --------------------------------------------------------------------------- pages
VALUES = [
    ("AI where it helps", "We use AI where it saves time or adds real value, and tell you plainly when it doesn't."),
    ("One team, start to finish", "Strategy, design, engineering and content in one place, so nothing gets lost between agencies."),
    ("We ship our own products", "We build and launch our own apps, so we know what it takes to reach the store and keep going."),
    ("You own everything", "Code, designs and assets are yours, with documentation and a clean handover."),
]

HOME_PROCESS = [
    {"t": "Discover", "d": "We learn your goals, users and constraints, and agree on what success looks like."},
    {"t": "Design", "d": "Flows, architecture and visuals, reviewed with you before we build."},
    {"t": "Build", "d": "Short iterations with a working demo every week."},
    {"t": "Launch", "d": "We ship, measure and keep improving, with support after launch."},
]


GOALS = SVC.get("goals", [])
DEFAULT_GOAL = "app"


def plan_items(goal_ids):
    """Services ranked by how many of the chosen goals they serve (ties keep goal order)."""
    score, order = {}, []
    for g in GOALS:
        if g["id"] in goal_ids:
            for slug in g["services"]:
                if slug not in score:
                    order.append(slug)
                score[slug] = score.get(slug, 0) + 1
    ranked = sorted(order, key=lambda k: -score[k])[:6]
    top = max(score.values(), default=1)
    return "".join(
        f'<li><a href="/services/{k}/"><span class="plan__bar" style="--w:{score[k] / top:.3f}"></span>'
        f'<b>{e(BY_SLUG[k]["title"])}</b><span>{e(CATS[BY_SLUG[k]["category"]]["name"])}</span></a></li>'
        for k in ranked)


def planner():
    chips = "".join(
        f'<button class="chip" type="button" data-goal="{g["id"]}" data-services="{" ".join(g["services"])}" '
        f'aria-pressed="{"true" if g["id"] == DEFAULT_GOAL else "false"}">{e(g["label"])}</button>'
        for g in GOALS)
    data = json.dumps({s["slug"]: [s["title"], CATS[s["category"]]["name"]] for s in SERVICES}, ensure_ascii=False)
    return f"""<section class="band band--rule" id="planner"><div class="wrap">
  {sec_head("What do you need?", "Pick everything that applies. We'll show you which services fit, and you can send the list to us as a starting brief.")}
  <div class="planner">
    <div class="goals" role="group" aria-label="Your goals">{chips}</div>
    <div class="plan">
      <p class="plan__head" aria-live="polite"><b id="plan-n">{plan_items({DEFAULT_GOAL}).count("<li>")}</b> <span id="plan-label">services fit</span></p>
      <ol class="plan__list" id="plan-list">{plan_items({DEFAULT_GOAL})}</ol>
      <a class="btn" id="plan-send" href="/contact/?goals={DEFAULT_GOAL}">Send us this brief {icon("arrow", "ico ico--sm")}</a>
    </div>
  </div>
  <script type="application/json" id="svc-data">{data}</script>
</div></section>"""


def values_html():
    return '<div class="values">' + "".join(f"<div><h3>{e(t)}</h3><p>{e(d)}</p></div>" for t, d in VALUES) + "</div>"


def build_home():
    practices = ""
    for c in CATEGORIES:
        svcs = [s for s in SERVICES if s["category"] == c["id"]]
        links = "".join(f'<a href="/services/{s["slug"]}/"><span>{e(s["title"])}</span>{icon("arrow", "ico ico--sm")}</a>' for s in svcs)
        practices += f"""<article class="practice">
  <h3>{e(c["name"])}</h3>
  <p class="practice__tag">{e(c["tagline"])}</p>
  <p class="practice__desc">{e(c["description"])}</p>
  <div class="links">{links}</div>
  <a class="go" href="/services/#{c["id"]}">{len(svcs)} services {icon("arrow", "ico ico--sm")}</a>
</article>"""
    body = f"""
<section class="hero">
  <div class="wrap hero__top">
    <h1>Software built to serve.</h1>
    <div class="hero__side">
      <p class="hero__lead">KhadimSoft is a software and creative studio from Islamabad. We build AI systems, mobile apps and web platforms, and make AI-powered ads and video. One team, from the first idea to launch.</p>
      <div class="hero__cta"><a class="btn" href="/contact/">Start a project {icon("arrow", "ico ico--sm")}</a><a class="go" href="/services/">See all services</a></div>
    </div>
  </div>
  <div class="hero__blade">{BIGMARK}</div>
  <div class="wrap">
    <div class="figures">
      <div><b>{len(SERVICES)}</b><span>services</span></div>
      <div><b>{len(CATEGORIES)}</b><span>practices under one roof</span></div>
      <div><b>{len(PRODUCTS)}</b><span>apps of our own</span></div>
      <div><b>{len(TEAM)}</b><span>people on the team</span></div>
    </div>
  </div>
</section>

<section class="band" id="services"><div class="wrap">
  {sec_head("Three practices, one team", "From the AI behind your operations to the app in your customer's pocket and the ad that brings them in.")}
  <div class="practices">{practices}</div>
</div></section>

{planner()}

<section class="band band--ink" id="products"><div class="wrap">
  {sec_head("Our own apps", "We don't only build for clients. Geek Scorer is out now, and two more are in development.")}
  <div class="products">{"".join(product(p) for p in PRODUCTS)}</div>
</div></section>

<section class="band" id="process"><div class="wrap">
  {sec_head("How a project runs", "A simple process with working software early and often, so you always know where things stand.")}
  {route(HOME_PROCESS)}
</div></section>

<section class="band band--rule" id="why"><div class="wrap">
  {sec_head("How we work with you", "<i>Khadim</i> means “one who serves” in Urdu and Arabic. That's the job.")}
  {values_html()}
</div></section>

<section class="band band--rule" id="team"><div class="wrap">
  {sec_head("The team", f'Engineers and builders from NUST and industry. <a class="go" href="/about/#team">Full bios {icon("arrow", "ico ico--sm")}</a>')}
  <div class="team">{"".join(member(m) for m in TEAM)}</div>
</div></section>

{cta_band()}
"""
    ld = json.dumps({
        "@context": "https://schema.org", "@type": "Organization", "name": "KhadimSoft",
        "url": SITE, "logo": f"{SITE}/assets/icon-512.png", "email": EMAIL,
        "description": "Software and creative studio: AI systems, app and web development, AI ads and video editing.",
    })
    return page("KhadimSoft | AI Systems, App & Web Development, AI Ads & Video",
                "KhadimSoft builds AI systems, mobile apps and web platforms, and produces AI-powered ads and video. Home of Quran & Hadith Scroll, Geek Scorer and MIC.",
                "/", body, extra_head=f'<script type="application/ld+json">{ld}</script>\n')


def phead(title, lead, crumbs=""):
    return f"""<section class="phead"><div class="wrap phead__grid">
  <div>{crumbs}<h1>{title}</h1></div>
  <p class="phead__lead">{lead}</p>
</div></section>"""


def build_services_hub():
    tabs = f'<button class="tab is-active" type="button" data-filter="all">All<span>{len(SERVICES)}</span></button>'
    for c in CATEGORIES:
        n = sum(1 for s in SERVICES if s["category"] == c["id"])
        tabs += f'<button class="tab" type="button" data-filter="{c["id"]}">{e(c["name"])}<span>{n}</span></button>'
    body = f"""
{phead("Services", f"{len(SERVICES)} services across three practices. Hire us for one piece or for the whole thing.")}
<section class="band" style="padding-top:40px"><div class="wrap">
  <div class="filterbar">
    <div class="tabs" role="group" aria-label="Filter services">{tabs}</div>
    <label class="search"><span class="sr">Search services</span><svg class="ico ico--sm" viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M16.5 16.5L21 21"/></svg><input id="svc-search" type="search" placeholder="Search services" autocomplete="off"></label>
  </div>
  <div class="rows" id="svc-rows">{"".join(service_row(s) for s in SERVICES)}</div>
  <p class="empty" id="svc-empty" hidden>Nothing matches that. <a href="/contact/">Describe it to us</a> and we'll tell you if we can help.</p>
</div></section>
<section class="band band--rule"><div class="wrap">
  {sec_head("Not sure where to start?", "Most projects combine a few services, such as an app with an AI feature and ads for launch. Describe what you need and we'll suggest the right mix.")}
  <a class="btn" href="/contact/">Talk to us {icon("arrow", "ico ico--sm")}</a>
</div></section>
"""
    return page("Services | KhadimSoft",
                "AI agents, RAG, automation, mobile apps, websites, SaaS, backends, games, UI/UX, DevOps, AI video ads, video editing and branding.",
                "/services/", body, active="services")


def build_service(s):
    c = CATS[s["category"]]
    deliver = "".join(f'<div><h3>{e(d["t"])}</h3><p>{e(d["d"])}</p></div>' for d in s["deliverables"])
    uses = "".join(f"<li>{e(u)}</li>" for u in s["use_cases"])
    stack = "".join(f"<li>{e(t)}</li>" for t in s["stack"])
    faqs = "".join(f'<details class="faq"><summary>{e(f["q"])}</summary><p>{e(f["a"])}</p></details>' for f in s["faqs"])
    related = "".join(service_row(BY_SLUG[r]) for r in s["related"] if r in BY_SLUG)
    body = f"""
<section class="shead"><div class="wrap shead__grid">
  <div class="shead__text">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="/services/">Services</a><span>/</span><a href="/services/#{c["id"]}">{e(c["name"])}</a></nav>
    <h1>{e(s["title"])}</h1>
    <p class="shead__headline">{e(s["headline"])}</p>
    <p class="shead__intro">{e(s["intro"])}</p>
    <div class="hero__cta"><a class="btn" href="/contact/?service={s["slug"]}">Discuss your project {icon("arrow", "ico ico--sm")}</a><a class="go" href="/services/">All services</a></div>
  </div>
  <div class="shead__block" aria-hidden="true">{icon(s["icon"])}</div>
</div></section>

<section class="band"><div class="wrap">
  {sec_head("What's included")}
  <div class="deliver">{deliver}</div>
</div></section>

<section class="band band--rule"><div class="wrap split">
  <div><h2>Where it fits</h2><ul class="checks">{uses}</ul></div>
  <div><h2>What we build with</h2><ul class="stack">{stack}</ul><p class="note">We choose tools to fit your project, team and budget, so this list isn't fixed.</p></div>
</div></section>

<section class="band band--rule"><div class="wrap">
  {sec_head("How it runs")}
  {route(c["process"])}
</div></section>

<section class="band band--rule"><div class="wrap">
  {sec_head("Questions")}
  <div class="faqs">{faqs}</div>
</div></section>

<section class="band band--rule"><div class="wrap">
  {sec_head("Often paired with")}
  <div class="rows">{related}</div>
</div></section>

{cta_band()}
"""
    return page(f'{s["title"]} | KhadimSoft', s["blurb"] + " " + s["headline"], f'/services/{s["slug"]}/', body, active="services")


def build_about():
    body = f"""
{phead("About KhadimSoft", "A young software and creative studio from Islamabad. We build AI systems, apps, web platforms and content for clients, and launch products of our own.")}

<section class="band"><div class="wrap meaning">
  <div class="meaning__card">
    <span class="meaning__word" lang="ur" dir="rtl">خادم</span>
    <span class="meaning__roman">khādim</span>
    <span class="meaning__def">one who serves</span>
  </div>
  <div>
    <h2>Why “Khadim”</h2>
    <p>In Urdu and Arabic, <i>khadim</i> means one who serves. It's a reminder of what software is for: it should serve the people who use it, not the other way round.</p>
    <p>So we build things that save people time, make them money or simply make their day a little better. That goes for client work and for our own products: a Quran &amp; Hadith reader for daily reflection, Geek Scorer, a live quiz duel game, and a strategy game about running a spy network.</p>
  </div>
</div></section>

<section class="band band--rule"><div class="wrap">
  {sec_head("What we believe")}
  {values_html()}
</div></section>

<section class="band band--rule" id="team"><div class="wrap">
  {sec_head("The team", "Engineers and builders who like shipping real things.")}
  <div class="team-full">{"".join(member(m, full=True) for m in TEAM)}{join_row()}</div>
</div></section>

{cta_band()}
"""
    return page("About | KhadimSoft", "KhadimSoft is a software and creative studio. Khadim means “one who serves”. Meet the team.", "/about/", body, active="about")


BUDGETS = ["Not sure yet", "Under $1,000", "$1,000 – $5,000", "$5,000 – $15,000", "$15,000+"]


def build_contact():
    groups = ""
    for c in CATEGORIES:
        chips = "".join(f'<label class="chip"><input type="checkbox" name="services" value="{s["slug"]}" data-title="{e(s["title"])}"><span>{e(s["title"])}</span></label>'
                        for s in SERVICES if s["category"] == c["id"])
        groups += f'<div class="chips__group"><p>{e(c["name"])}</p><div class="chips">{chips}</div></div>'
    budgets = "".join(f'<label class="chip"><input type="radio" name="budget" value="{e(b)}"{" checked" if i == 0 else ""}><span>{e(b)}</span></label>'
                      for i, b in enumerate(BUDGETS))
    goals = json.dumps({g["id"]: g["label"] for g in GOALS}, ensure_ascii=False)
    body = f"""
{phead("Start a project", "Tell us about it, even if it's only an idea. We reply within a day or two.")}
<section class="band" style="padding-top:48px"><div class="wrap contact">
  <form class="form" id="contact-form" novalidate>
    <div class="form__row">
      <label class="field"><span>Your name</span><input id="f-name" name="name" type="text" autocomplete="name" required></label>
      <label class="field"><span>Email</span><input id="f-email" name="email" type="email" autocomplete="email" required></label>
    </div>
    <fieldset class="field"><legend>What do you need? <i>Pick any</i></legend>{groups}</fieldset>
    <fieldset class="field"><legend>Budget</legend><div class="chips">{budgets}</div></fieldset>
    <label class="field"><span>About the project</span><textarea id="f-message" name="message" rows="6" required placeholder="What are you building, who is it for, and when do you need it?"></textarea></label>
    <div><button class="btn" type="submit">Send message {icon("arrow", "ico ico--sm")}</button></div>
    <p class="form__note" role="status" aria-live="polite">This opens your email app with the message ready to send.</p>
  </form>
  <aside class="aside">
    <section class="brief" aria-label="Preview of your message">
      <h3>Your brief</h3>
      <dl>
        <dt>From</dt><dd id="b-from" data-empty="Your name">Your name</dd>
        <dt>Needs</dt><dd id="b-needs" data-empty="Nothing picked yet">Nothing picked yet</dd>
        <dt>Budget</dt><dd id="b-budget">Not sure yet</dd>
      </dl>
      <p id="b-msg" data-empty="Your message will appear here as you type.">Your message will appear here as you type.</p>
    </section>
    <section><h3>Email</h3><a href="mailto:{EMAIL}">{EMAIL}</a></section>
    <section><h3>What happens next</h3><ol><li>We reply within 1–2 days.</li><li>A short call about your goals.</li><li>A proposal with scope, timeline and cost.</li></ol></section>
    <section><h3>Where we are</h3><p class="muted">Islamabad, Pakistan. Working with clients worldwide, remotely.</p></section>
  </aside>
  <script type="application/json" id="goal-data">{goals}</script>
</div></section>
"""
    return page("Contact | KhadimSoft", "Start a project with KhadimSoft: AI systems, apps, websites, AI ads and video.", "/contact/", body, active="contact")


def build_privacy():
    body = f"""
{phead("Privacy policy", "Last updated December 13, 2026.")}
<section class="band" style="padding-top:48px"><div class="wrap prose">
  <p>This policy explains how KhadimSoft ("we", "us") handles information on <a href="{SITE}">khadimsoft.tech</a> and in the apps we publish. Some apps may have their own section or page; where one exists, it adds to this policy.</p>
  <h2>Information we collect</h2>
  <ul>
    <li><strong>Information you give us.</strong> If you email us or use the contact form (which opens your own email app), we receive your name, email address and whatever you include in your message.</li>
    <li><strong>Website.</strong> This website doesn't use accounts. It shows ads served by Google AdSense, which may use cookies and similar technologies (see "Advertising" below). Our hosting provider may keep standard server logs (such as IP address, browser type and pages requested) for security and reliability.</li>
    <li><strong>Apps.</strong> Each app collects only what it needs to work. Any personal or device data an app collects is listed in that app's Google Play "Data safety" section and in its own section of this policy.</li>
  </ul>
  <h2>How we use information</h2>
  <ul><li>To reply to your messages and provide our services.</li><li>To run, secure and improve our website and apps.</li><li>To meet legal obligations.</li></ul>
  <p>We do not sell your personal information.</p>
  <h2>Third-party services</h2>
  <p>Our website loads fonts from Google Fonts, shows ads from Google AdSense and is hosted on GitHub Pages. Our apps may use third-party services such as Google Play services, analytics or crash reporting. Those providers handle data under their own privacy policies.</p>
  <h2>Advertising</h2>
  <p>We use Google AdSense to show ads on this website. Google and its partners use cookies to serve ads based on your previous visits to this and other websites. Google's use of advertising cookies lets it and its partners serve ads to you based on those visits.</p>
  <p>You can opt out of personalised advertising in <a href="https://adssettings.google.com" target="_blank" rel="noopener">Google's Ads Settings</a>, or opt out of some third-party vendors' cookies at <a href="https://www.aboutads.info/choices/" target="_blank" rel="noopener">aboutads.info</a>. To learn more, see <a href="https://policies.google.com/technologies/partner-sites" target="_blank" rel="noopener">how Google uses information from sites that use its services</a>.</p>
  <h2>Data retention</h2>
  <p>We keep information only as long as we need it for the purposes above, or as long as the law requires.</p>
  <h2>Children</h2>
  <p>Our services are not directed at children under 13, and we do not knowingly collect personal information from them.</p>
  <h2>Your choices</h2>
  <p>You can ask us to access, correct or delete personal information we hold about you by emailing <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
  <h2>Changes</h2>
  <p>We may update this policy from time to time. When we do, we'll change the "Last updated" date at the top of this page.</p>
  <h2>Contact</h2>
  <p>Questions? Email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
</div></section>
"""
    return page("Privacy Policy | KhadimSoft", "Privacy policy for KhadimSoft's website and apps.", "/privacy.html", body)


def build_404():
    body = f"""
<section class="nf"><div class="wrap">
  <b>404</b>
  <h1>This page doesn't exist.</h1>
  <p>It may have moved, or the link may be wrong.</p>
  <div class="hero__cta"><a class="btn" href="/">Back home</a><a class="go" href="/services/">Browse services</a></div>
</div></section>
"""
    return page("Page not found | KhadimSoft", "This page doesn't exist.", "/404.html", body, extra_head='<meta name="robots" content="noindex">\n')


def write(rel, content):
    path = ROOT / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8", newline="\n")
    return rel


def main():
    out = [
        write("index.html", build_home()),
        write("services/index.html", build_services_hub()),
        write("about/index.html", build_about()),
        write("contact/index.html", build_contact()),
        write("privacy.html", build_privacy()),
        write("404.html", build_404()),
    ]
    for s in SERVICES:
        out.append(write(f'services/{s["slug"]}/index.html', build_service(s)))
    today = datetime.date.today().isoformat()
    urls = ["/", "/services/", "/about/", "/contact/", "/privacy.html"] + [f'/services/{s["slug"]}/' for s in SERVICES]
    sitemap = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    sitemap += "".join(f"  <url><loc>{SITE}{u}</loc><lastmod>{today}</lastmod></url>\n" for u in urls)
    sitemap += "</urlset>\n"
    out.append(write("sitemap.xml", sitemap))
    print(f"Built {len(out)} files")


if __name__ == "__main__":
    main()
