"""Shared building blocks for the Orvyan Tech v4 site generator."""
import json, html, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "out"
SITE = "https://www.orvyantech.com"
WHATSAPP = "https://wa.me/917972928086"
EMAIL = "orvyan.ai@gmail.com"
PHONE_DISPLAY = "+91 79729 28086"
PHONE_E164 = "+917972928086"
FORM = "https://formtorch.com/f/t2vo9j93fa"
GA = "G-GD2M58Q7JF"
BUILD_DATE = "2026-12-01"

esc = html.escape

ICONS = {
    "arrow": '<path d="M5 12h13M12.5 6l6 6-6 6"/>',
    "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2Z"/>',
    "chat": '<path d="M21 12a8 8 0 0 1-11.6 7.1L4 21l1.9-5.4A8 8 0 1 1 21 12Z"/>',
    "bolt": '<path d="M13 2 4 14h7l-1 8 9-12h-7l1-8Z"/>',
    "gear": '<circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M4.2 4.2l2.1 2.1M17.7 17.7l2.1 2.1M2 12h3M19 12h3M4.2 19.8l2.1-2.1M17.7 6.3l2.1-2.1"/>',
    "calendar": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M8 3v4M16 3v4M3 10h18"/>',
    "shield": '<path d="M12 3 4 6v6c0 5 3.4 8 8 9 4.6-1 8-4 8-9V6l-8-3Z"/><path d="m9 12 2 2 4-4"/>',
    "tooth": '<path d="M7 3c-2 0-4 1.6-4 4.6 0 2.2.9 3.6 1.5 5.2.7 1.8.6 4.2 1.4 6.4.4 1 1.7 1.2 2.2.2.8-1.6.7-4 2.9-4s2.1 2.4 2.9 4c.5 1 1.8.8 2.2-.2.8-2.2.7-4.6 1.4-6.4.6-1.6 1.5-3 1.5-5.2C21 4.6 19 3 17 3c-2 0-3 1-5 1S9 3 7 3Z"/>',
    "building": '<rect x="4" y="3" width="16" height="18" rx="1.5"/><path d="M9 7h2M13 7h2M9 11h2M13 11h2M9 15h2M13 15h2M10 21v-3h4v3"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "spark": '<path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5 18 18M18 6l-2.5 2.5M8.5 15.5 6 18"/>',
    "mic": '<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/>',
    "check": '<path d="m5 12.5 4.5 4.5L19 7.5"/>',
    "link": '<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/>',
    "users": '<circle cx="9" cy="8" r="3.2"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6M16 5.2a3.2 3.2 0 0 1 0 5.6M18.5 14.4c1.6.8 2.5 2.6 2.5 5.6"/>',
    "doc": '<path d="M7 3h7l5 5v13H7z"/><path d="M14 3v5h5M10 13h6M10 17h6"/>',
    "wrench": '<path d="M14.7 6.3a4 4 0 0 0-5.4 5.4L3 18l3 3 6.3-6.3a4 4 0 0 0 5.4-5.4l-2.6 2.6-2.4-.6-.6-2.4 2.6-2.6Z"/>',
    "inbox": '<path d="M3 13h5l1 3h6l1-3h5M5 13 7 5h10l2 8v6H5z"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18"/>',
}


def icon(name, cls=""):
    return f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>'


NAV = [
    ("/services", "Services"),
    ("/industries", "Industries"),
    ("/portfolio", "Our work"),
    ("/how-it-works", "How it works"),
    ("/pricing", "Plans"),
    ("/blog", "Blog"),
    ("/faq", "FAQ"),
]

PAGES = []          # every generated page registers here for the sitemap and validator


def nav_links(path):
    chevron = '<svg class="chev" width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg>'

    services_cur = " aria-current=\"page\"" if path.startswith("/services") else ""
    industries_cur = " aria-current=\"page\"" if path.startswith("/industries") else ""
    services = """<div class="nav-item has-menu">
  <a href="/services"{services_cur}>Services{chevron}</a>
  <button class="nav-toggle" type="button" aria-label="Toggle Services submenu" aria-expanded="false" aria-controls="services-menu">{chevron}</button>
  <div class="nav-menu" id="services-menu">
    <a href="/services/ai-voice-agents"><b>AI voice agents</b><small>Answer, qualify, book</small></a>
    <a href="/services/ai-receptionist"><b>AI receptionist</b><small>Front desk, 24/7</small></a>
    <a href="/services/whatsapp-ai-agents"><b>WhatsApp AI agents</b><small>Bookings inside chat</small></a>
    <a href="/services/workflow-automation"><b>Workflow automation</b><small>Your tools, connected</small></a>
  </div>
</div>"""
    industries = """<div class="nav-item has-menu">
  <a href="/industries"{industries_cur}>Industries{chevron}</a>
  <button class="nav-toggle" type="button" aria-label="Toggle Industries submenu" aria-expanded="false" aria-controls="industries-menu">{chevron}</button>
  <div class="nav-menu" id="industries-menu">
    <a href="/industries/healthcare"><b>Healthcare</b><small>Clinics and practices</small></a>
    <a href="/industries/real-estate"><b>Real estate</b><small>Rentals and property management</small></a>
    <a href="/industries/professional-services"><b>Professional services</b><small>Law, accounting, consultancy</small></a>
    <a href="/industries/saas-technology"><b>SaaS and technology</b><small>Product and support teams</small></a>
    <a href="/industries/construction"><b>Construction</b><small>Contractors and suppliers</small></a>
  </div>
</div>"""

    out = [services.format(services_cur=services_cur, chevron=chevron),
           industries.format(industries_cur=industries_cur, chevron=chevron)]
    for href, label in NAV:
        if href in ("/", "/services", "/industries"):
            continue
        cur = " aria-current=\"page\"" if (path == href or (href != "/" and path.startswith(href + "/"))) else ""
        out.append(f'<a href="{href}"{cur}>{label}</a>')
    out.append('<a class="cta sm nav-cta" href="/contact">Book a consultation</a>')
    return "".join(out)


def jsonld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, separators=(",", ":")) + "</script>"


ORG = {
    "@context": "https://schema.org",
    "@type": "ProfessionalService",
    "@id": SITE + "/#org",
    "name": "Orvyan Tech",
    "url": SITE + "/",
    "logo": SITE + "/logo.png",
    "image": SITE + "/og-image.png",
    "email": EMAIL,
    "telephone": PHONE_E164,
    "description": "Orvyan Tech builds AI voice agents, AI receptionists, WhatsApp agents and workflow automation for businesses.",
    "areaServed": "Worldwide",
    "address": {"@type": "PostalAddress", "addressCountry": "IN"},
    "contactPoint": [{"@type": "ContactPoint", "contactType": "sales", "email": EMAIL, "telephone": PHONE_E164, "availableLanguage": ["English"]}],
}
WEBSITE = {"@context": "https://schema.org", "@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": "Orvyan Tech", "publisher": {"@id": SITE + "/#org"}}


def breadcrumbs(trail):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + p} for i, (n, p) in enumerate(trail)]}


def head(title, desc, path, schemas=(), og_type="website", noindex=False, published=None):
    assert len(title) <= 60, f"title too long ({len(title)}): {title}"
    assert len(desc) <= 155, f"description too long ({len(desc)}): {desc}"
    canon = SITE + (path if path != "/" else "/")
    robots = '<meta name="robots" content="noindex,follow">' if noindex else '<meta name="robots" content="index,follow,max-image-preview:large">'
    extra_og = f'<meta property="article:published_time" content="{published}">' if published else ""
    sch = "".join(jsonld(s) for s in schemas)
    return f"""<!DOCTYPE html>
<html lang="en" class="no-js">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
{robots}
<link rel="canonical" href="{canon}">
<meta name="theme-color" content="#fbfaf7">
<meta name="color-scheme" content="light">
<meta name="supported-color-schemes" content="light">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon.ico" sizes="32x32">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="Orvyan Tech">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{SITE}/og-image.png">
<meta property="og:locale" content="en_US">
{extra_og}
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{SITE}/og-image.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@600;700;800&display=swap">
<link rel="stylesheet" href="/assets/css/site.css">
{sch}
<script async src="https://www.googletagmanager.com/gtag/js?id={GA}"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag('js',new Date());gtag('config','{GA}');</script>
<script defer src="/assets/js/site.js"></script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-head">
  <div class="wrap head-inner">
    <a class="brand" href="/" aria-label="Orvyan Tech home"><img src="/logo.svg" alt="" width="30" height="30"> Orvyan Tech</a>
    <button class="menu-btn" id="menuBtn" aria-expanded="false" aria-controls="nav" aria-label="Open menu">{icon('gear').replace('viewBox','width="22" height="22" viewBox')}</button>
    <nav class="nav" id="nav" aria-label="Main">{nav_links(path)}</nav>
    <a class="cta sm" href="/contact">Book a consultation {icon('arrow')}</a>
  </div>
</header>
<main id="main">
"""


def foot():
    return f"""</main>
<footer class="site-foot">
  <div class="wrap">
    <div class="foot-grid">
      <div>
        <a class="brand" href="/"><img src="/logo.svg" alt="" width="30" height="30"> Orvyan Tech</a>
        <p style="margin-top:12px;max-width:34ch;font-size:.94rem">AI voice agents, WhatsApp agents and workflow automation, built around the tools your business already uses.</p>
        <p style="font-size:.86rem;color:var(--muted)">Based in India. Working remote-first.</p>
      </div>
      <div><h4>Services</h4>
        <a href="/services/ai-voice-agents">AI voice agents</a>
        <a href="/services/ai-receptionist">AI receptionist</a>
        <a href="/services/whatsapp-ai-agents">WhatsApp AI agents</a>
        <a href="/services/workflow-automation">Workflow automation</a>
      </div>
      <div><h4>Industries</h4>
        <a href="/industries">Industries we build for</a>
        <a href="/use-cases/missed-calls">Missed calls</a>
        <a href="/use-cases/appointment-booking">Appointment booking</a>
      </div>
      <div><h4>Company</h4>
        <a href="/portfolio">Our work</a>
        <a href="/demo">Watch the demo</a>
        <a href="/how-it-works">How it works</a>
        <a href="/pricing">Plans</a>
        <a href="/blog">Blog</a>
        <a href="/contact">Contact</a>
        <a href="mailto:{EMAIL}">{EMAIL}</a>
      </div>
    </div>
    <div class="foot-bottom">
      <span>&copy; <span data-year>2026</span> Orvyan Tech. All rights reserved.</span>
      <span><a href="/privacy-policy">Privacy policy</a><a href="/terms-of-service">Terms of service</a></span>
    </div>
  </div>
</footer>
<a class="wa-dock" href="{WHATSAPP}" target="_blank" rel="noopener" aria-label="Message us on WhatsApp"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm5.5 14.1c-.2.6-1.2 1.2-1.7 1.2-.5.1-1 .1-1.6-.1a11 11 0 0 1-4.4-3.1c-1-1.2-1.6-2.4-1.6-3.2 0-.7.4-1.4.8-1.7.2-.2.4-.2.6-.2h.5c.2 0 .3 0 .5.4l.6 1.5c.1.2 0 .4-.1.5l-.4.5c-.1.2-.2.3 0 .5.4.7 1.5 1.9 2.4 2.3.2.1.4.1.5 0l.6-.7c.1-.2.3-.2.5-.1l1.5.7c.2.1.4.2.4.4 0 .1 0 .5-.1.9Z"/></svg><span>Chat on WhatsApp</span></a>
</body>
</html>
"""


def cta_band(title, text, primary=("/contact", "Book a free consultation"), secondary=(WHATSAPP, "Message us on WhatsApp")):
    ext = ' target="_blank" rel="noopener"' if secondary[0].startswith("http") else ""
    return f"""<section class="tight"><div class="wrap"><div class="cta-band reveal">
  <div><h2>{title}</h2><p>{text}</p></div>
  <div style="display:flex;gap:12px;flex-wrap:wrap">
    <a class="cta" href="{primary[0]}">{primary[1]} {icon('arrow')}</a>
    <a class="cta ghost" href="{secondary[0]}"{ext}>{secondary[1]}</a>
  </div>
</div></div></section>"""


def faq_block(items, heading="Frequently asked questions"):
    rows = "".join(f'<details><summary>{esc(q)}</summary><div class="ans"><p>{a}</p></div></details>' for q, a in items)
    return f'<section class="band"><div class="wrap"><div class="sec-head reveal"><span class="kicker">FAQ</span><h2>{heading}</h2></div><div class="faq reveal">{rows}</div></div></section>'


def faq_schema(items):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}} for q, a in items]}


def page_head(crumbs, h1, lede):
    trail = " / ".join(f'<a href="{p}">{esc(n)}</a>' for n, p in crumbs[:-1]) + (" / " if len(crumbs) > 1 else "") + esc(crumbs[-1][0])
    return f"""<section class="page-head"><div class="wrap">
  <p class="crumb">{trail}</p>
  <h1>{h1}</h1>
  <p class="lede">{lede}</p>
</div></section>
"""


def write(path, html_text, priority="0.7", lastmod=BUILD_DATE, index=True):
    """path like '/services/ai-voice-agents' or '/' -> out/<path>/index.html would add folders; use flat .html with clean URLs via Netlify."""
    name = "index.html" if path == "/" else path.strip("/") + ".html"
    target = OUT / name
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(html_text, encoding="utf-8")
    if index:
        PAGES.append({"path": path, "file": name, "priority": priority, "lastmod": lastmod})


def card(title, text, href=None, ico="spark", tone="", more="Learn more", delay=0, h="h3"):
    inner = f'<div class="ico {tone}">{icon(ico)}</div><{h}>{esc(title)}</{h}><p>{text}</p>'
    if href:
        return f'<a class="card reveal d{delay}" href="{href}">{inner}<span class="more">{more} {icon("arrow")}</span></a>'
    return f'<div class="card reveal d{delay}">{inner}</div>'
