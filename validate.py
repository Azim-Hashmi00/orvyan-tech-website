"""Validator: every rule in the SEO brief, checked against the built files."""
import re, json, pathlib, html, sys
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent
# The deployed site lives in the repo root. If an old generator build exists in out/, check that instead.
OUT = ROOT / "out" if (ROOT / "out" / "index.html").exists() else ROOT
SITE = "https://www.orvyantech.com"


def run():
    errs, warns = [], []
    files = sorted(OUT.rglob("*.html"))
    routes = set()
    for f in files:
        rel = f.relative_to(OUT).as_posix()
        routes.add("/" if rel == "index.html" else "/" + rel[:-5])
    titles, descs = Counter(), Counter()
    static = {p.relative_to(OUT).as_posix() for p in OUT.rglob("*") if p.is_file()}
    stats = []
    for f in files:
        rel = f.relative_to(OUT).as_posix()
        t = f.read_text(encoding="utf-8")
        page = "/" if rel == "index.html" else "/" + rel[:-5]
        m = re.search(r"<title>(.*?)</title>", t, re.S)
        title = html.unescape(m.group(1)).strip() if m else ""
        d = re.search(r'<meta name="description" content="(.*?)"', t, re.S)
        desc = html.unescape(d.group(1)).strip() if d else ""
        if not title: errs.append(f"{page}: no title")
        elif len(title) > 60: errs.append(f"{page}: title {len(title)} chars")
        if not desc: errs.append(f"{page}: no description")
        elif len(desc) > 155: errs.append(f"{page}: description {len(desc)} chars")
        titles[title] += 1; descs[desc] += 1
        h1 = re.findall(r"<h1[ >]", t)
        if len(h1) != 1: errs.append(f"{page}: {len(h1)} h1 tags")
        if not re.search(r'<link rel="canonical" href="' + re.escape(SITE) + r'[^"]*">', t): errs.append(f"{page}: bad canonical")
        for need in ('property="og:title"', 'property="og:image"', 'name="twitter:card"', 'name="viewport"'):
            if need not in t: errs.append(f"{page}: missing {need}")
        # json-ld
        for blob in re.findall(r'<script type="application/ld\+json">(.*?)</script>', t, re.S):
            try: json.loads(blob)
            except Exception as e: errs.append(f"{page}: bad JSON-LD ({e})")
        if page != "/404" and 'application/ld+json' not in t: errs.append(f"{page}: no schema")
        # heading order: no h3 before first h2 inside main
        main = re.search(r"<main.*?</main>", t, re.S).group(0)
        hs = [int(x) for x in re.findall(r"<h([1-4])[ >]", main)]
        for a, b in zip(hs, hs[1:]):
            if b - a > 1: warns.append(f"{page}: heading jump h{a}->h{b}")
        # internal links
        for href in re.findall(r'href="(/[^"#]*)', t):
            if href == "/": continue
            if href.startswith("/assets/") or href.lstrip("/") in static: continue
            if href not in routes and href.rstrip("/") not in routes:
                errs.append(f"{page}: broken link {href}")
        for src in re.findall(r'(?:src|href)="(/assets/[^"?]+)(?:\?[^"]*)?"', t):
            if src.lstrip("/") not in static: errs.append(f"{page}: missing asset {src}")
        # duplicate ids break anchors, labels and screen readers
        ids = re.findall(r'\sid="([^"]+)"', t)
        for k, v in Counter(ids).items():
            if v > 1: errs.append(f"{page}: duplicate id '{k}'")
        # inline grid overrides beat the mobile CSS and cause sideways scrolling
        if re.search(r'style="[^"]*grid-template-columns', t): errs.append(f"{page}: inline grid-template-columns (use a CSS class)")
        # links that open a new tab must not hand the new page control of this one
        for tag in re.findall(r'<a [^>]*target="_blank"[^>]*>', t):
            if "noopener" not in tag: errs.append(f"{page}: target=_blank without rel=noopener")
        # leftover template braces
        if re.search(r"\{icon\(|\{card\(|\{esc\(|\{SITE", t): errs.append(f"{page}: unrendered template code")
        # banned claims
        text = re.sub(r"<[^>]+>", " ", main)
        for bad in ("SOC 2", "Fortune 500", "Y Combinator", "guaranteed ROI", "money back", "300%", "312%", "847+", "100% satisfaction", "#1 "):
            if bad.lower() in text.lower(): errs.append(f"{page}: banned claim '{bad}'")
        words = len(text.split())
        stats.append((page, len(title), len(desc), words))
        if page not in ("/404", "/contact", "/privacy-policy", "/terms-of-service") and words < 380:
            warns.append(f"{page}: thin ({words} words)")
        if "alt=" not in t and "<img" in main: warns.append(f"{page}: image without alt")
    for k, v in titles.items():
        if v > 1: errs.append(f"duplicate title: {k}")
    for k, v in descs.items():
        if v > 1: errs.append(f"duplicate description: {k[:50]}")
    # sitemap vs pages
    sm = (OUT / "sitemap.xml").read_text(encoding="utf-8")
    sm_urls = set(re.findall(r"<loc>(.*?)</loc>", sm))
    for r in routes:
        if r == "/404": continue
        u = SITE + ("/" if r == "/" else r)
        if u not in sm_urls: errs.append(f"sitemap missing {u}")
    for u in sm_urls:
        r = u.replace(SITE, "") or "/"
        if r not in routes: errs.append(f"sitemap lists missing page {u}")
    rb = (OUT / "robots.txt").read_text(encoding="utf-8")
    for bot in ("GPTBot", "ClaudeBot", "PerplexityBot"):
        if f"User-agent: {bot}" not in rb: errs.append(f"robots missing {bot}")
    if "Sitemap:" not in rb: errs.append("robots missing sitemap")
    if not (OUT / "llms.txt").exists(): errs.append("no llms.txt")
    print(f"\n{'page':58} {'title':>5} {'desc':>4} {'words':>5}")
    for p, a, b, w in sorted(stats):
        print(f"{p:58} {a:>5} {b:>4} {w:>5}")
    print(f"\n{len(files)} html files | {len(sm_urls)} sitemap urls")
    for w in warns: print("WARN ", w)
    for e in errs: print("ERROR", e)
    print("\nRESULT:", "FAIL" if errs else "PASS", f"({len(errs)} errors, {len(warns)} warnings)")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(run())
