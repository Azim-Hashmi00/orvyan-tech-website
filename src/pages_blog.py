import glob, re, html as H, zipfile
from core import *

INC = ROOT.parent.parent / "incoming_files"

POSTS = [
    dict(slug="what-is-an-ai-voice-agent", match="AIVoiceAgent",
         title="What Is an AI Voice Agent? Plain-English Guide",
         desc="What an AI voice agent is, how it works, where it helps and where it does not, in plain English for business owners.",
         cat="Voice agents", read="6 min read", published="2026-11-21",
         next=("AI automation for small business", "/blog/ai-automation-for-small-business")),
    dict(slug="ai-automation-for-small-business", match="AIAutomationforSmallBusiness",
         title="AI Automation for Small Business: Where to Start",
         desc="AI automation for small business explained: examples, limits and how to pick a first workflow without wasting money.",
         cat="Automation", read="6 min read", published="2026-11-21",
         next=("What is an AI voice agent?", "/blog/what-is-an-ai-voice-agent")),
]


def read_docx(path):
    z = zipfile.ZipFile(path)
    x = z.read("word/document.xml").decode("utf8")
    body = re.search(r"<w:body>(.*)</w:body>", x, re.S).group(1)
    blocks = []
    pos = 0
    for m in re.finditer(r"<w:tbl>.*?</w:tbl>|<w:p[ >].*?</w:p>", body, re.S):
        s = m.group(0)
        if s.startswith("<w:tbl>"):
            rows = []
            for tr in re.findall(r"<w:tr[ >].*?</w:tr>", s, re.S):
                cells = []
                for tc in re.findall(r"<w:tc>.*?</w:tc>", tr, re.S):
                    cells.append(" ".join(H.unescape("".join(re.findall(r"<w:t[^>]*>(.*?)</w:t>", p, re.S))).strip() for p in re.findall(r"<w:p[ >].*?</w:p>", tc, re.S)).strip())
                rows.append(cells)
            blocks.append(("table", rows))
        else:
            style = re.search(r'<w:pStyle w:val="([^"]+)"', s)
            txt = H.unescape("".join(re.findall(r"<w:t[^>]*>(.*?)</w:t>", s, re.S))).strip()
            bold_lead = None
            runs = re.findall(r"<w:r[ >].*?</w:r>", s, re.S)
            if runs and "<w:b/>" in runs[0] or (runs and re.search(r"<w:b [^>]*/>|<w:b/>", runs[0] or "")):
                lead = H.unescape("".join(re.findall(r"<w:t[^>]*>(.*?)</w:t>", runs[0], re.S))).strip()
                if lead and len(lead) < len(txt):
                    bold_lead = lead
            if txt:
                blocks.append((style.group(1) if style else "p", txt, bold_lead))
    return blocks


def linkify(t):
    t = esc(t)
    t = re.sub(r"(https?://[^\s<)]+[^\s<).,;])", r'<a href="\1" rel="noopener nofollow" target="_blank">\1</a>', t)
    return t


def inline_links(t):
    """Internal links for known phrases."""
    t = t.replace("our guide to what an AI voice agent is", '<a href="/blog/what-is-an-ai-voice-agent">our guide to what an AI voice agent is</a>')
    t = t.replace("AI Automation for Small Business", '<a href="/blog/ai-automation-for-small-business">AI Automation for Small Business</a>')
    t = t.replace("visit our services", '<a href="/services">visit our services</a>')
    return t


def render(blocks):
    out, faq, sources, toc = [], [], [], []
    mode = "body"
    i = 0
    cur_faq_q = None
    lst = None

    def close_list():
        nonlocal lst
        if lst:
            out.append(f"</{lst}>")
            lst = None

    h1 = None
    intro_done = False
    for b in blocks:
        if b[0] == "table":
            close_list()
            rows = b[1]
            if rows and rows[0] and all(c.strip() == "" for c in rows[0][:1]):
                pass
            head_cells = rows[0]
            body_rows = rows[1:]
            t = '<div class="tbl-wrap"><table class="tbl"><thead><tr>' + "".join(f"<th>{esc(c)}</th>" for c in head_cells) + "</tr></thead><tbody>"
            for r in body_rows:
                t += "<tr>" + "".join(f"<td>{esc(c)}</td>" for c in r) + "</tr>"
            t += "</tbody></table></div>"
            out.append(t)
            continue
        style, txt, lead = b
        if style == "Heading1":
            h1 = txt
            continue
        if style == "Heading2":
            close_list()
            if txt.lower() == "faq":
                mode = "faq"; continue
            if txt.lower() == "sources":
                mode = "sources"; continue
            mode = "body"
            idn = re.sub(r"[^a-z0-9]+", "-", txt.lower()).strip("-")
            toc.append((txt, idn))
            out.append(f'<h2 id="{idn}">{esc(txt)}</h2>')
            continue
        if style == "Heading3":
            if mode == "faq":
                cur_faq_q = txt
            else:
                close_list()
                out.append(f"<h3>{esc(txt)}</h3>")
            continue
        if mode == "faq":
            if cur_faq_q:
                faq.append((cur_faq_q, txt)); cur_faq_q = None
            continue
        if mode == "sources":
            sources.append(txt); continue
        if txt.startswith("By Orvyan Tech."):
            continue
        if style == "ListParagraph":
            if not lst:
                lst = "ul"; out.append("<ul>")
            if lead and txt.startswith(lead):
                out.append(f"<li><b>{esc(lead)}</b>{inline_links(esc(txt[len(lead):]))}</li>")
            else:
                out.append(f"<li>{inline_links(esc(txt))}</li>")
            continue
        close_list()
        if not intro_done and not toc:
            out.append(f'<div class="answer"><p>{inline_links(esc(txt))}</p></div>')
            intro_done = True
        else:
            out.append(f"<p>{inline_links(esc(txt))}</p>")
    close_list()
    return h1, "\n".join(out), faq, sources, toc


def post_page(p):
    f = [x for x in glob.glob(str(INC / "*.docx")) if p["match"] in x][0]
    blocks = read_docx(f)
    h1, body, faq, sources, toc = render(blocks)
    path = f"/blog/{p['slug']}"
    trail = [("Home", "/"), ("Blog", "/blog"), (h1, path)]
    article = {"@context": "https://schema.org", "@type": "Article", "headline": h1[:110], "description": p["desc"],
               "datePublished": p["published"], "dateModified": p["published"], "mainEntityOfPage": SITE + path,
               "author": {"@type": "Organization", "name": "Orvyan Tech", "@id": SITE + "/#org"},
               "publisher": {"@id": SITE + "/#org"}, "image": SITE + "/og-image.png"}
    schemas = [breadcrumbs(trail), article] + ([faq_schema(faq)] if faq else [])
    hd = head(p["title"], p["desc"], path, schemas, og_type="article", published=p["published"])
    toc_html = '<div class="toc"><b>In this guide</b><ol>' + "".join(f'<li><a href="#{i}">{esc(t)}</a></li>' for t, i in toc if t.lower() not in ("read the next post", "talk it through with us")) + "</ol></div>"
    src = "".join(f"<li>{linkify(s)}</li>" for s in sources)
    hd += f"""<section class="page-head"><div class="wrap">
<p class="crumb"><a href="/">Home</a> / <a href="/blog">Blog</a> / {esc(p['cat'])}</p>
<h1 style="max-width:24ch">{esc(h1)}</h1>
<div class="meta"><span>By Orvyan Tech</span><span>Updated {p['published']}</span><span>{p['read']}</span></div>
</div></section>
<section class="tight"><div class="wrap"><div class="layout"><article class="prose">
{toc_html}
{body}
<div class="note"><p><b>About this guide.</b> It uses invented examples, clearly labelled, and cites its sources below. Rules on calls, recording and customer data differ by place, so check with your own legal advisor.</p></div>
<h2 id="sources">Sources</h2><ul class="sources">{src}</ul>
<p style="margin-top:26px"><b>Read next:</b> <a href="{p['next'][1]}">{esc(p['next'][0])}</a></p>
</article>
<aside class="side">
<div class="card"><h3>Want this built for your business?</h3><p>Tell us the task and the tools. You get a written quote within 24 hours of the call.</p><p style="margin-top:14px"><a class="cta sm" href="/contact">Book a consultation {icon('arrow')}</a></p></div>
<div class="card"><h3>Try the live demo</h3><p>Talk to a working voice agent. No signup.</p><a class="more" href="/#demo" style="display:inline-flex;gap:6px;font-weight:600;color:var(--teal);text-decoration:none">Open the demo {icon('arrow')}</a></div>
</aside></div></div></section>
{faq_block(faq) if faq else ''}
{cta_band("Talk it through with us.", "Not sure which workflow to start with? A short call is enough to find out.")}
"""
    write(path, hd + foot(), "0.8", lastmod=p["published"])
    return h1


def blog_hub(titles):
    trail = [("Home", "/"), ("Blog", "/blog")]
    hd = head("Blog: AI Voice Agents & Automation | Orvyan Tech",
              "Plain-English guides on AI voice agents, receptionists and automation for business owners, with sources and honest limits.",
              "/blog", [breadcrumbs(trail)])
    hd += page_head(trail, "Guides for business owners", "Plain-English explanations of AI voice agents and automation, with cited sources and honest limits.")
    cards = ""
    for p in POSTS:
        cards += f'<a class="card reveal" href="/blog/{p["slug"]}"><span class="chip" style="margin-bottom:14px">{esc(p["cat"])}</span><h2 style="font-size:1.2rem">{esc(titles[p["slug"]])}</h2><p>{esc(p["desc"])}</p><span class="meta" style="margin-top:12px">{p["read"]} &middot; {p["published"]}</span><span class="more">Read the guide {icon("arrow")}</span></a>'
    hd += f'''<section class="tight"><div class="wrap"><div class="grid g2">{cards}</div>
<div class="sec-head reveal" style="margin-top:56px"><span class="kicker">Where to start</span><h2>Two guides, in a sensible order</h2>
<p>If you are new to this, read <a href="/blog/what-is-an-ai-voice-agent">what an AI voice agent is</a> first, so the words make sense. Then read <a href="/blog/ai-automation-for-small-business">AI automation for small business</a> to decide where to begin. Both cite their sources, label every example that is invented, and say plainly where the technology falls short.</p>
<p>You will not find invented statistics or made-up customer stories here. Where a number comes from a source, we cite it. Where an example is invented, we say so.</p>
<p>We also keep a short comparison of an <a href="/compare/ai-receptionist-vs-answering-service">AI receptionist, an answering service and an IVR menu</a>, and pages on <a href="/use-cases/missed-calls">missed calls</a> and <a href="/use-cases/appointment-booking">appointment booking</a>.</p></div>
<div class="sec-head reveal" style="margin-top:44px"><h2>How these guides are written</h2>
<p>Three rules apply to everything published here. Every claim that rests on outside research links to the source at the bottom of the page, so you can check it yourself. Every example that is invented is labelled as an example, not passed off as a customer result. Every guide includes a section on where the technology falls short, because a page that only lists benefits is not worth reading before you spend money.</p>
<p>Guides are reviewed when the underlying products change, and the date at the top of each one is the date of the last review. If you spot something out of date, write to us and we will correct it.</p>
<p>What is coming next: a guide to what an AI receptionist costs, a breakdown of how many calls a dental office misses in a normal week, and a plain explanation of why a voice agent feels slow or fast on the phone.</p></div>
<div class="sec-head reveal" style="margin-top:44px"><h2>Questions readers ask before starting</h2></div>
<div class="faq"><details><summary>Do I need to read both guides before contacting you?</summary><div class="a"><p>No. The voice agent guide is the one to read if calls are your problem. The automation guide is the one to read if the problem is paperwork, follow-up or handoffs between tools. One is enough to have a useful first conversation.</p></div></details><details><summary>Are the examples real customers?</summary><div class="a"><p>Not yet. The examples in these guides are illustrative and labelled that way. When we publish real client work it will be labelled as a real engagement, with the client's permission, and the demo agents on this site are clearly marked as demos rather than client results.</p></div></details><details><summary>Can I use these guides in my own research?</summary><div class="a"><p>Yes, with a link back to the page you used. The sources we cite are public and worth reading in full, especially the McKinsey piece on where voice agents struggle.</p></div></details></div></div></section>''' + cta_band("Have a question we have not covered?", "Ask us. If it is useful to other business owners, we will write it up.")
    write("/blog", hd + foot(), "0.7")


def build():
    titles = {p["slug"]: post_page(p) for p in POSTS}
    blog_hub(titles)
