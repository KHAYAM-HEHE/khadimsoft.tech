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


def logo_mark(uid, cls="logo-mark"):
    return (
        f'<svg class="{cls}" viewBox="0 0 40 40" aria-hidden="true">'
        f'<defs><linearGradient id="lg-{uid}" x1="14" y1="6" x2="36" y2="34" gradientUnits="userSpaceOnUse">'
        '<stop offset="0" stop-color="#5EEAD4"/><stop offset=".55" stop-color="#38BDF8"/><stop offset="1" stop-color="#818CF8"/>'
        "</linearGradient></defs>"
        '<rect class="lm-bar" x="6" y="6" width="6.5" height="28" rx="3.25" fill="currentColor"/>'
        f'<path class="lm-chev" d="M32.5 7.5L18.5 20l14 12.5" fill="none" stroke="url(#lg-{uid})" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round" pathLength="1"/>'
        f'<circle class="lm-dot" cx="31" cy="20" r="3.4" fill="url(#lg-{uid})"/>'
        "</svg>"
    )


def brand(uid):
    return f'<a class="brand" href="/" aria-label="KhadimSoft home">{logo_mark(uid)}<span class="brand__name">Khadim<span>Soft</span></span></a>'


# --------------------------------------------------------------------------- layout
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
<meta name="theme-color" content="#07090D">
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
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Space+Grotesk:wght@500;600;700&display=swap" media="print" onload="this.media='all'">
<noscript><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Space+Grotesk:wght@500;600;700&display=swap"></noscript>
{extra}</head>"""


def header(active=""):
    cols = ""
    for c in CATEGORIES:
        links = "".join(
            f'<a class="mega__link" href="/services/{s["slug"]}/">{icon(s["icon"])}<span>{e(s["title"])}</span></a>'
            for s in SERVICES if s["category"] == c["id"]
        )
        cols += f'<div class="mega__col" style="--c:{c["color"]}"><p class="mega__title">{e(c["name"])}</p>{links}</div>'

    def cur(key):
        return ' aria-current="page"' if active == key else ""

    return f"""<a class="skip" href="#main">Skip to content</a>
<div class="progress" aria-hidden="true"></div>
<header class="nav">
  <div class="container nav__inner">
    {brand("nav")}
    <nav class="nav__menu" id="nav-menu" aria-label="Primary">
      <div class="nav__item has-mega">
        <a class="nav__link" href="/services/"{cur("services")}>Services {icon("chev", "ico ico--xs")}</a>
        <div class="mega"><div class="mega__inner">{cols}
          <a class="mega__all" href="/services/">View all {len(SERVICES)} services {icon("arrow", "ico ico--sm")}</a>
        </div></div>
      </div>
      <a class="nav__link" href="/#products">Products</a>
      <a class="nav__link" href="/about/"{cur("about")}>About</a>
      <a class="nav__link" href="/about/#team">Team</a>
      <a class="btn btn--sm nav__cta" href="/contact/"{cur("contact")}>Start a project</a>
    </nav>
    <button class="nav__toggle" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="nav-menu"><span></span><span></span></button>
  </div>
</header>"""


def footer():
    cols = ""
    for c in CATEGORIES:
        links = "".join(f'<a href="/services/{s["slug"]}/">{e(s["title"])}</a>' for s in SERVICES if s["category"] == c["id"])
        cols += f'<div class="footer__col"><p class="footer__title">{e(c["name"])}</p>{links}</div>'
    return f"""<footer class="footer">
  <div class="container">
    <div class="footer__top">
      <div class="footer__brand">
        {brand("foot")}
        <p>Software built to serve. AI systems, apps, web platforms and creative work from one team.</p>
        <a class="footer__mail" href="mailto:{EMAIL}">{icon("mail", "ico ico--sm")}{EMAIL}</a>
      </div>
      {cols}
      <div class="footer__col"><p class="footer__title">Company</p>
        <a href="/about/">About</a><a href="/about/#team">Team</a><a href="/#products">Products</a><a href="/contact/">Contact</a><a href="/privacy.html">Privacy policy</a>
      </div>
    </div>
    <div class="footer__bottom">
      <p>© <span data-year>{datetime.date.today().year}</span> KhadimSoft. All rights reserved.</p>
      <p>khadimsoft.tech</p>
    </div>
  </div>
</footer>
<script src="/js/main.js" defer></script>
</body>
</html>
"""


def page(title, desc, path, body, active="", extra_head=""):
    return head(title, desc, path, extra_head) + "\n<body>\n" + header(active) + '\n<main id="main">\n' + body + "\n</main>\n" + footer()


# --------------------------------------------------------------------------- components
def orbs():
    return '<div class="orbs" aria-hidden="true"><span></span><span></span><span></span></div><div class="gridbg" aria-hidden="true"></div>'


def cta_band():
    return f"""<section class="section"><div class="container">
  <div class="cta reveal">
    <div class="cta__glow" aria-hidden="true"></div>
    <div class="cta__text">
      <p class="eyebrow">Let's build</p>
      <h2>Have a project in mind?</h2>
      <p>Tell us what you're building. We'll get back to you within a day or two with next steps.</p>
    </div>
    <div class="cta__actions">
      <a class="btn btn--lg" href="/contact/">Start a project {icon("arrow", "ico ico--sm")}</a>
      <a class="btn btn--ghost btn--lg" href="mailto:{EMAIL}">Email us</a>
    </div>
  </div>
</div></section>"""


def section_head(eyebrow, title, sub="", center=False):
    cls = "section__head reveal" + (" section__head--center" if center else "")
    sub_html = f'<p class="section__sub">{sub}</p>' if sub else ""
    return f'<header class="{cls}"><p class="eyebrow">{eyebrow}</p><h2>{title}</h2>{sub_html}</header>'


def service_card(s, delay=0):
    c = CATS[s["category"]]
    return f"""<a class="svc-card spot reveal" href="/services/{s["slug"]}/" data-cat="{s["category"]}" style="--c:{c["color"]};--d:{delay}">
  <span class="svc-card__icon">{icon(s["icon"])}</span>
  <span class="svc-card__cat">{e(c["name"])}</span>
  <h3>{e(s["title"])}</h3>
  <p>{e(s["blurb"])}</p>
  <span class="svc-card__more">Learn more {icon("arrow", "ico ico--sm")}</span>
</a>"""


def member_card(m, full=False, delay=0):
    if m.get("photo"):
        avatar = f'<img class="member__photo" src="{e(m["photo"])}" alt="{e(m["name"])}" loading="lazy">'
    else:
        avatar = f'<div class="member__avatar" aria-hidden="true"><span>{e(m["initials"])}</span></div>'
    links = ""
    labels = {"linkedin": "LinkedIn", "github": "GitHub", "website": "Website"}
    for key, label in labels.items():
        url = m.get("links", {}).get(key)
        if url:
            links += f'<a href="{e(url)}" target="_blank" rel="noopener">{label} {icon("ext", "ico ico--xs")}</a>'
    links_html = f'<div class="member__links">{links}</div>' if links else ""
    text = m["bio"] if full else m["short"]
    skills = "".join(f"<li>{e(x)}</li>" for x in (m["skills"] if full else m["skills"][:4]))
    skills_html = f'<ul class="chips chips--sm">{skills}</ul>' if skills else ""
    cls = "member spot reveal" + (" member--full" if full else "")
    return f"""<article class="{cls}" id="{e(m["id"])}" style="--d:{delay}">
  {avatar}
  <div class="member__body">
    <h3>{e(m["name"])}</h3>
    <p class="member__role">{e(m["role"])}</p>
    <p class="member__text">{e(text)}</p>
    {skills_html}
    {links_html}
  </div>
</article>"""


def join_card(delay=0):
    return f"""<article class="member member--open reveal" style="--d:{delay}">
  <div class="member__avatar member__avatar--open" aria-hidden="true">{icon("plus")}</div>
  <div class="member__body">
    <h3>This could be you</h3>
    <p class="member__role">We're growing</p>
    <p class="member__text">Developers, designers, editors and creators who like shipping real things: <a href="/contact/">get in touch</a>.</p>
  </div>
</article>"""


def product_card(p, delay=0):
    feats = "".join(f'<li>{icon("check", "ico ico--xs")}{e(f)}</li>' for f in p["features"])
    if p.get("link"):
        foot_right = f'<a class="btn btn--sm" href="{e(p["link"])}" target="_blank" rel="noopener">Get it on Google Play</a>'
    else:
        foot_right = f'<span class="product__platform">{e(p["platform"])}</span>'
    return f"""<article class="product tilt reveal" id="{e(p["id"])}" style="--c:{p["color"]};--c2:{p["color2"]};--d:{delay}">
  <div class="product__art" aria-hidden="true">
    <div class="product__ring"></div><div class="product__ring product__ring--2"></div>
    <span class="product__icon">{icon(p["icon"])}</span>
  </div>
  <div class="product__body">
    <p class="product__tag">{e(p["tag"])}</p>
    <h3>{e(p["name"])}</h3>
    <p class="product__desc">{e(p["desc"])}</p>
    <ul class="product__feats">{feats}</ul>
    <div class="product__foot"><span class="status"><span class="status__dot"></span>{e(p["status"])}</span>{foot_right}</div>
  </div>
</article>"""


def process_steps(steps):
    items = "".join(
        f'<li class="step reveal" style="--d:{i}"><span class="step__num">{i + 1:02d}</span><h3>{e(s["t"])}</h3><p>{e(s["d"])}</p></li>'
        for i, s in enumerate(steps)
    )
    return f'<div class="process"><div class="process__line" aria-hidden="true"></div><ol class="steps">{items}</ol></div>'


# --------------------------------------------------------------------------- pages
TECH = ["Python", "FastAPI", "ASP.NET Core", "React", "Node.js", "PostgreSQL", "MongoDB", "Docker", "RabbitMQ",
        "Kafka", "Claude", "OpenAI", "Ollama", "Android", "Flutter", "Figma", "Premiere Pro", "After Effects"]

WHY = [
    ("sparkles", "AI-first, not AI-washed", "We use AI where it genuinely saves time or adds value, and we'll tell you honestly when it doesn't."),
    ("users", "One team, end to end", "Strategy, design, engineering and content under one roof, so nothing gets lost between agencies."),
    ("rocket", "We ship our own products", "We build and launch our own apps, so we know what it takes to reach the store and keep going."),
    ("key", "You own everything", "Code, designs and assets are yours, with documentation and a clean handover."),
]

HOME_PROCESS = [
    {"t": "Discover", "d": "We learn your goals, users and constraints, and agree on what success looks like."},
    {"t": "Design", "d": "Flows, architecture and visuals, reviewed with you before we build."},
    {"t": "Build", "d": "Short iterations with working demos, so you see progress every week."},
    {"t": "Launch & grow", "d": "We ship, measure and keep improving, with support after launch."},
]


def build_home():
    marquee_items = "".join(f"<li>{e(t)}</li>" for t in TECH)
    practices = ""
    for i, c in enumerate(CATEGORIES):
        svcs = [s for s in SERVICES if s["category"] == c["id"]]
        links = "".join(f'<li><a href="/services/{s["slug"]}/">{icon(s["icon"], "ico ico--sm")}<span>{e(s["title"])}</span>{icon("arrow", "ico ico--xs arrow")}</a></li>' for s in svcs)
        practices += f"""<article class="practice spot reveal" style="--c:{c["color"]};--d:{i}">
  <div class="practice__head"><span class="practice__num">0{i + 1}</span><span class="practice__count">{len(svcs)} services</span></div>
  <h3>{e(c["name"])}</h3>
  <p class="practice__tag">{e(c["tagline"])}</p>
  <p class="practice__desc">{e(c["description"])}</p>
  <ul class="practice__list">{links}</ul>
  <a class="practice__more" href="/services/#{c["id"]}">Explore {e(c["name"])} {icon("arrow", "ico ico--sm")}</a>
</article>"""
    products = "".join(product_card(p, i) for i, p in enumerate(PRODUCTS))
    why = "".join(
        f'<div class="why__item reveal" style="--d:{i}"><span class="why__icon">{icon(ic)}</span><h3>{e(t)}</h3><p>{e(d)}</p></div>'
        for i, (ic, t, d) in enumerate(WHY)
    )
    team = "".join(member_card(m, delay=i) for i, m in enumerate(TEAM))

    body = f"""
<section class="hero">
  <canvas class="hero__canvas" aria-hidden="true"></canvas>
  {orbs()}
  <div class="container hero__inner">
    <a class="badge load-in" href="#products" style="--d:0"><span class="badge__dot"></span>3 apps coming soon to Google Play {icon("arrow", "ico ico--xs")}</a>
    <h1 class="hero__title">
      <span class="line load-in" style="--d:1">Software built</span>
      <span class="line load-in" style="--d:2">to serve <span class="rotator" data-words='["businesses.","creators.","communities.","you."]'><span class="rotator__word">businesses.</span></span></span>
    </h1>
    <p class="hero__lead load-in" style="--d:3">KhadimSoft is a software and creative studio. We build AI systems, mobile apps and web platforms, and produce AI-powered ads and video, end to end, with one team.</p>
    <div class="hero__cta load-in" style="--d:4">
      <a class="btn btn--lg magnetic" href="/contact/">Start a project {icon("arrow", "ico ico--sm")}</a>
      <a class="btn btn--ghost btn--lg" href="/services/">Explore services</a>
    </div>
    <ul class="hero__tags load-in" style="--d:5">
      {"".join(f'<li style="--c:{c["color"]}"><span></span>{e(c["name"])}</li>' for c in CATEGORIES)}
    </ul>
  </div>
  <a class="scroll-cue" href="#stats" aria-label="Scroll down"><span></span></a>
</section>

<section class="marquee" aria-label="Technologies we work with">
  <div class="marquee__track"><ul>{marquee_items}</ul><ul aria-hidden="true">{marquee_items}</ul></div>
</section>

<section class="section section--tight" id="stats">
  <div class="container">
    <div class="stats reveal">
      <div class="stat"><span class="stat__num" data-count="{len(SERVICES)}">{len(SERVICES)}</span><span class="stat__label">Services across AI, engineering and creative</span></div>
      <div class="stat"><span class="stat__num" data-count="{len(CATEGORIES)}">{len(CATEGORIES)}</span><span class="stat__label">Practices under one roof</span></div>
      <div class="stat"><span class="stat__num" data-count="{len(PRODUCTS)}">{len(PRODUCTS)}</span><span class="stat__label">In-house apps in development</span></div>
      <div class="stat"><span class="stat__num">24/7</span><span class="stat__label">AI systems that never clock out</span></div>
    </div>
  </div>
</section>

<section class="section" id="services">
  <div class="container">
    {section_head("What we do", "Three practices. <span class='grad'>One team.</span>", "From the AI behind your operations to the app in your customer's pocket and the ad that brings them in.")}
    <div class="practices">{practices}</div>
    <div class="center reveal"><a class="btn btn--ghost" href="/services/">See all {len(SERVICES)} services {icon("arrow", "ico ico--sm")}</a></div>
  </div>
</section>

<section class="section section--alt" id="products">
  {orbs()}
  <div class="container">
    {section_head("Upcoming launches", "Our <span class='grad'>products</span>", "We don't just build for clients. These are our own apps, coming soon to Google Play.")}
    <div class="products">{products}</div>
  </div>
</section>

<section class="section" id="process">
  <div class="container">
    {section_head("How we work", "From idea to launch, <span class='grad'>without the chaos.</span>", "A simple, transparent process with working software early and often.")}
    {process_steps(HOME_PROCESS)}
  </div>
</section>

<section class="section section--alt" id="why">
  <div class="container">
    {section_head("Why KhadimSoft", "Built on <span class='grad'>serving</span>, not selling.", "<em>Khadim</em> means “one who serves”. It's how we approach every project.")}
    <div class="why">{why}</div>
  </div>
</section>

<section class="section" id="team">
  <div class="container">
    {section_head("The people", "Meet the <span class='grad'>team</span>", "A small team of engineers, designers and creators.")}
    <div class="team">{team}</div>
    <div class="center reveal"><a class="btn btn--ghost" href="/about/#team">More about us {icon("arrow", "ico ico--sm")}</a></div>
  </div>
</section>

{cta_band()}
"""
    ld = json.dumps({
        "@context": "https://schema.org", "@type": "Organization", "name": "KhadimSoft",
        "url": SITE, "logo": f"{SITE}/assets/icon-512.png", "email": EMAIL,
        "description": "Software and creative studio: AI systems, app and web development, AI ads and video editing.",
    })
    return page(
        "KhadimSoft | AI Systems, App & Web Development, AI Ads & Video",
        "KhadimSoft builds AI systems, mobile apps and web platforms, and produces AI-powered ads and video. Home of Quran & Hadith Scroll, Geek Arena and MIC.",
        "/", body, extra_head=f'<script type="application/ld+json">{ld}</script>\n',
    )


def build_services_hub():
    chips = f'<button class="filter is-active" type="button" data-filter="all">All <span>{len(SERVICES)}</span></button>'
    for c in CATEGORIES:
        n = sum(1 for s in SERVICES if s["category"] == c["id"])
        chips += f'<button class="filter" type="button" data-filter="{c["id"]}" style="--c:{c["color"]}">{e(c["name"])} <span>{n}</span></button>'
    cards = "".join(service_card(s, i % 3) for i, s in enumerate(SERVICES))
    body = f"""
<section class="page-hero">
  {orbs()}
  <div class="container">
    <p class="eyebrow load-in" style="--d:0">Services</p>
    <h1 class="load-in" style="--d:1">Everything you need to <span class="grad">build, launch and grow.</span></h1>
    <p class="page-hero__lead load-in" style="--d:2">{len(SERVICES)} services across three practices. Hire us for one piece, or the whole thing.</p>
  </div>
</section>
<section class="section section--tight">
  <div class="container">
    <div class="filters reveal" role="group" aria-label="Filter services">{chips}</div>
    <div class="svc-grid" id="svc-grid">{cards}</div>
  </div>
</section>
<section class="section section--alt">
  <div class="container narrow center-text">
    {section_head("Not sure where to start?", "Tell us the problem. <span class='grad'>We'll find the fit.</span>", "Most projects mix a few services, such as an app with an AI feature and launch ads. Describe what you need and we'll suggest the right combination.", center=True)}
    <div class="center reveal"><a class="btn btn--lg" href="/contact/">Talk to us {icon("arrow", "ico ico--sm")}</a></div>
  </div>
</section>
"""
    return page("Services | KhadimSoft",
                "AI agents, RAG, automation, mobile apps, websites, SaaS, backends, games, UI/UX, DevOps, AI video ads, video editing and branding.",
                "/services/", body, active="services")


def build_service(s):
    c = CATS[s["category"]]
    deliver = "".join(
        f'<div class="deliver spot reveal" style="--d:{i % 2}"><span class="deliver__num">0{i + 1}</span><h3>{e(d["t"])}</h3><p>{e(d["d"])}</p></div>'
        for i, d in enumerate(s["deliverables"])
    )
    uses = "".join(f'<li>{icon("check", "ico ico--sm")}<span>{e(u)}</span></li>' for u in s["use_cases"])
    stack = "".join(f"<li>{e(t)}</li>" for t in s["stack"])
    faqs = "".join(
        f'<details class="faq reveal"><summary>{e(f["q"])}<span class="faq__icon" aria-hidden="true"></span></summary><p>{e(f["a"])}</p></details>'
        for f in s["faqs"]
    )
    related = "".join(service_card(BY_SLUG[r], i) for i, r in enumerate(s["related"]) if r in BY_SLUG)
    body = f"""
<section class="page-hero page-hero--service" style="--c:{c["color"]}">
  {orbs()}
  <div class="container svc-hero">
    <div class="svc-hero__text">
      <nav class="crumbs load-in" style="--d:0" aria-label="Breadcrumb"><a href="/services/">Services</a><span>/</span><a href="/services/#{c["id"]}">{e(c["name"])}</a></nav>
      <p class="eyebrow load-in" style="--d:1">{e(s["title"])}</p>
      <h1 class="load-in" style="--d:2">{e(s["headline"])}</h1>
      <p class="page-hero__lead load-in" style="--d:3">{e(s["intro"])}</p>
      <div class="hero__cta load-in" style="--d:4">
        <a class="btn btn--lg magnetic" href="/contact/?service={s["slug"]}">Discuss your project {icon("arrow", "ico ico--sm")}</a>
        <a class="btn btn--ghost btn--lg" href="/services/">All services</a>
      </div>
    </div>
    <div class="svc-hero__art load-in" style="--d:2" aria-hidden="true">
      <div class="emblem"><div class="emblem__ring"></div><div class="emblem__ring emblem__ring--2"></div><div class="emblem__ring emblem__ring--3"></div><span class="emblem__icon">{icon(s["icon"])}</span></div>
    </div>
  </div>
</section>

<section class="section" style="--c:{c["color"]}">
  <div class="container">
    {section_head("What we deliver", "What's <span class='grad'>included</span>")}
    <div class="deliverables">{deliver}</div>
  </div>
</section>

<section class="section section--alt" style="--c:{c["color"]}">
  <div class="container split">
    <div class="reveal">
      <p class="eyebrow">Where it fits</p>
      <h2 class="h2">Use cases</h2>
      <ul class="checklist">{uses}</ul>
    </div>
    <div class="reveal" style="--d:1">
      <p class="eyebrow">Tools & technology</p>
      <h2 class="h2">What we build with</h2>
      <ul class="chips">{stack}</ul>
      <p class="muted small">We pick tools to fit your project, your team and your budget. This list isn't fixed.</p>
    </div>
  </div>
</section>

<section class="section" style="--c:{c["color"]}">
  <div class="container">
    {section_head("Process", "How we <span class='grad'>work</span>")}
    {process_steps(c["process"])}
  </div>
</section>

<section class="section section--alt">
  <div class="container narrow">
    {section_head("FAQ", "Questions, <span class='grad'>answered</span>")}
    <div class="faqs">{faqs}</div>
  </div>
</section>

<section class="section">
  <div class="container">
    {section_head("Related", "Often <span class='grad'>paired with</span>")}
    <div class="svc-grid">{related}</div>
  </div>
</section>

{cta_band()}
"""
    return page(f'{s["title"]} | KhadimSoft', s["blurb"] + " " + s["headline"], f'/services/{s["slug"]}/', body, active="services")


def build_about():
    team = "".join(member_card(m, full=True, delay=i) for i, m in enumerate(TEAM)) + join_card(len(TEAM))
    why = "".join(
        f'<div class="why__item reveal" style="--d:{i}"><span class="why__icon">{icon(ic)}</span><h3>{e(t)}</h3><p>{e(d)}</p></div>'
        for i, (ic, t, d) in enumerate(WHY)
    )
    body = f"""
<section class="page-hero">
  {orbs()}
  <div class="container">
    <p class="eyebrow load-in" style="--d:0">About KhadimSoft</p>
    <h1 class="load-in" style="--d:1">Built to <span class="grad">serve.</span></h1>
    <p class="page-hero__lead load-in" style="--d:2">We're a young software and creative studio building AI systems, apps, web platforms and content for clients, and launching products of our own.</p>
  </div>
</section>

<section class="section">
  <div class="container split split--story">
    <div class="meaning reveal">
      <span class="meaning__word" lang="ur" dir="rtl">خادم</span>
      <span class="meaning__roman">khādim</span>
      <span class="meaning__def">noun: one who serves</span>
    </div>
    <div class="reveal" style="--d:1">
      <p class="eyebrow">Our name</p>
      <h2 class="h2">Why “Khadim”?</h2>
      <p class="prose-p">In Urdu and Arabic, <em>khadim</em> means one who serves. It's a reminder of what software is for: it should serve the people who use it, not the other way round.</p>
      <p class="prose-p">So we build things that save people time, make them money or simply make their day a little better. That goes for client projects and for our own products: a Quran &amp; Hadith reader for daily reflection, a head-to-head arena for geeks, and a strategy game about running a spy network.</p>
    </div>
  </div>
</section>

<section class="section section--alt">
  <div class="container">
    {section_head("What we believe", "How we <span class='grad'>work</span>")}
    <div class="why">{why}</div>
  </div>
</section>

<section class="section" id="team">
  <div class="container">
    {section_head("The people", "Our <span class='grad'>team</span>", "Engineers, designers and creators who like shipping real things.")}
    <div class="team team--full">{team}</div>
  </div>
</section>

{cta_band()}
"""
    return page("About | KhadimSoft", "KhadimSoft is a software and creative studio. Khadim means “one who serves”. Meet the team.", "/about/", body, active="about")


def build_contact():
    options = '<option value="">Choose a service (optional)</option>'
    for c in CATEGORIES:
        opts = "".join(f'<option value="{s["slug"]}">{e(s["title"])}</option>' for s in SERVICES if s["category"] == c["id"])
        options += f'<optgroup label="{e(c["name"])}">{opts}</optgroup>'
    options += '<option value="other">Something else</option>'
    body = f"""
<section class="page-hero page-hero--short">
  {orbs()}
  <div class="container">
    <p class="eyebrow load-in" style="--d:0">Contact</p>
    <h1 class="load-in" style="--d:1">Let's build <span class="grad">something good.</span></h1>
    <p class="page-hero__lead load-in" style="--d:2">Tell us about your project, even if it's just an idea. We'll reply within a day or two.</p>
  </div>
</section>
<section class="section section--tight">
  <div class="container contact">
    <form class="form spot reveal" id="contact-form" novalidate>
      <div class="form__row">
        <label class="field"><span>Your name</span><input name="name" type="text" autocomplete="name" required></label>
        <label class="field"><span>Email</span><input name="email" type="email" autocomplete="email" required></label>
      </div>
      <div class="form__row">
        <label class="field"><span>Service</span><select name="service">{options}</select></label>
        <label class="field"><span>Budget</span><select name="budget">
          <option value="">Not sure yet</option><option>Under $1,000</option><option>$1,000 – $5,000</option><option>$5,000 – $15,000</option><option>$15,000+</option>
        </select></label>
      </div>
      <label class="field"><span>Tell us about your project</span><textarea name="message" rows="6" required placeholder="What are you building, who is it for, and when do you need it?"></textarea></label>
      <button class="btn btn--lg btn--block" type="submit">Send message {icon("arrow", "ico ico--sm")}</button>
      <p class="form__note" role="status" aria-live="polite">Your email app opens with the message ready to send.</p>
    </form>
    <aside class="contact__side reveal" style="--d:1">
      <div class="contact__card spot">
        <span class="contact__icon">{icon("mail")}</span>
        <h3>Email us directly</h3>
        <a class="contact__mail" href="mailto:{EMAIL}">{EMAIL}</a>
      </div>
      <div class="contact__card spot">
        <span class="contact__icon">{icon("clock")}</span>
        <h3>What happens next</h3>
        <ol class="mini-steps">
          <li>We read your message and reply within 1–2 days.</li>
          <li>A short call to understand your goals.</li>
          <li>A clear proposal with scope, timeline and cost.</li>
        </ol>
      </div>
      <div class="contact__card spot">
        <span class="contact__icon">{icon("pin")}</span>
        <h3>Where we are</h3>
        <p class="muted">Based in Pakistan. Working with clients worldwide, remotely.</p>
      </div>
    </aside>
  </div>
</section>
"""
    return page("Contact | KhadimSoft", "Start a project with KhadimSoft: AI systems, apps, websites, AI ads and video.", "/contact/", body, active="contact")


def build_privacy():
    body = f"""
<section class="page-hero page-hero--short">
  {orbs()}
  <div class="container">
    <p class="eyebrow load-in" style="--d:0">Legal</p>
    <h1 class="load-in" style="--d:1">Privacy Policy</h1>
    <p class="page-hero__lead load-in" style="--d:2">Last updated: December 5, 2026</p>
  </div>
</section>
<section class="section section--tight">
  <div class="container prose">
    <p>This policy explains how KhadimSoft ("we", "us") handles information on <a href="{SITE}">khadimsoft.tech</a> and in the apps we publish. Some apps may have their own section or page; where one exists, it adds to this policy.</p>
    <h2>Information we collect</h2>
    <ul>
      <li><strong>Information you give us.</strong> If you email us or use the contact form (which opens your own email app), we receive your name, email address and whatever you include in your message.</li>
      <li><strong>Website.</strong> This website doesn't use accounts, advertising trackers or analytics cookies. Our hosting provider may keep standard server logs (such as IP address, browser type and pages requested) for security and reliability.</li>
      <li><strong>Apps.</strong> Each app collects only what it needs to work. Any personal or device data an app collects is listed in that app's Google Play "Data safety" section and in its own section of this policy.</li>
    </ul>
    <h2>How we use information</h2>
    <ul>
      <li>To reply to your messages and provide our services.</li>
      <li>To run, secure and improve our website and apps.</li>
      <li>To meet legal obligations.</li>
    </ul>
    <p>We do not sell your personal information.</p>
    <h2>Third-party services</h2>
    <p>Our website loads fonts from Google Fonts and is hosted on GitHub Pages. Our apps may use third-party services such as Google Play services, analytics or crash reporting. Those providers handle data under their own privacy policies.</p>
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
  </div>
</section>
"""
    return page("Privacy Policy | KhadimSoft", "Privacy policy for KhadimSoft's website and apps.", "/privacy.html", body)


def build_404():
    body = f"""
<section class="page-hero nf">
  {orbs()}
  <div class="container center-text">
    <p class="nf__code load-in" style="--d:0">404</p>
    <h1 class="load-in" style="--d:1">This page wandered off.</h1>
    <p class="page-hero__lead load-in" style="--d:2">It doesn't exist, or it has moved.</p>
    <div class="hero__cta hero__cta--center load-in" style="--d:3"><a class="btn btn--lg" href="/">Back home</a><a class="btn btn--ghost btn--lg" href="/services/">Browse services</a></div>
  </div>
</section>
"""
    return page("Page not found | KhadimSoft", "This page doesn't exist.", "/404.html", body,
                extra_head='<meta name="robots" content="noindex">\n')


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
    print(f"Built {len(out)} files:")
    for o in out:
        print("  " + o)


if __name__ == "__main__":
    main()
