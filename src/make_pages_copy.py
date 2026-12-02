"""Make a GitHub Pages friendly copy of out/ in docs/: relative links, .html suffixes, noindex.

The real site stays clean-URL for Netlify; this copy exists so the repo has a working preview at
https://<user>.github.io/<repo>/ before the domain is pointed at it.
"""
import pathlib, re, shutil

SRC = pathlib.Path("out")
DST = pathlib.Path("docs")
if DST.exists():
    shutil.rmtree(DST)
shutil.copytree(SRC, DST)

# pages that exist, to decide whether a link should get .html
pages = {p.relative_to(SRC).as_posix().replace(".html", "") for p in SRC.rglob("*.html")}
pages = {("" if p == "index" else "/" + p) for p in pages}


def depth_of(rel):
    return len(pathlib.PurePosixPath(rel).parts) - 1


def rewrite_links(html, rel):
    d = depth_of(rel)
    up = "../" * d if d else ""

    def fix(m):
        attr, url = m.group(1), m.group(2)
        if url.startswith(("http", "mailto:", "#", "//")):
            return m.group(0)
        clean = url.split("#")[0].split("?")[0]
        frag = ("#" + url.split("#", 1)[1]) if "#" in url else ""
        if clean == "/":
            return f'{attr}="{up}index.html{frag}"'
        if clean in pages:
            return f'{attr}="{up}{clean.lstrip("/")}.html{frag}"'
        if clean.startswith("/"):
            return f'{attr}="{up}{clean.lstrip("/")}{frag}"'
        return m.group(0)

    html = re.sub(r'(href|src|poster)="([^"]+)"', fix, html)
    # keep search engines off the preview so it does not compete with the real domain
    if "noindex" not in html:
        html = html.replace('<meta name="robots"', '<meta name="robots-preview"', 1)
        html = html.replace("</head>", '<meta name="robots" content="noindex,follow">\n</head>', 1)
    return html


for f in DST.rglob("*.html"):
    rel = f.relative_to(DST).as_posix()
    f.write_text(rewrite_links(f.read_text(encoding="utf-8"), rel), encoding="utf-8")

# sitemap and robots on the preview would point at the wrong host; drop them
for junk in ("sitemap.xml", "robots.txt", "llms.txt", "_headers", "_redirects", "netlify.toml"):
    p = DST / junk
    if p.exists():
        p.unlink()

(DST / ".nojekyll").write_text("", encoding="utf-8")
print("pages copy:", len(list(DST.rglob('*.html'))), "html files")
