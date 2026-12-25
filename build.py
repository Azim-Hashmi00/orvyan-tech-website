#!/usr/bin/env python3
"""Build the Orvyan Tech v4 site into ./out and validate it.  Usage: python3 build.py"""
import sys, pathlib, shutil, re, json
sys.path.insert(0, str(pathlib.Path(__file__).parent / "src"))
import core
from core import OUT, SITE, PAGES, BUILD_DATE

# clean generated html only (keep assets and static files)
for f in OUT.rglob("*.html"):
    f.unlink()
for d in sorted([p for p in OUT.rglob("*") if p.is_dir()], reverse=True):
    if not any(d.iterdir()):
        d.rmdir()

import pages_home, pages_services, pages_industries, pages_usecases, pages_work, pages_rest, pages_blog
pages_home.home()
pages_services.build()
pages_industries.build()
pages_usecases.build()
pages_work.build()
pages_rest.build()
pages_blog.build()

# ---- sitemap
urls = sorted(PAGES, key=lambda p: (-float(p["priority"]), p["path"]))
sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for p in urls:
    loc = SITE + ("/" if p["path"] == "/" else p["path"])
    sm.append(f'  <url><loc>{loc}</loc><lastmod>{p["lastmod"]}</lastmod><priority>{p["priority"]}</priority></url>')
sm.append("</urlset>")
(OUT / "sitemap.xml").write_text("\n".join(sm) + "\n", encoding="utf-8")

# ---- robots: allow search and the AI crawlers we want, keep private paths closed
bots = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "Claude-User", "PerplexityBot", "Perplexity-User", "Google-Extended", "Applebot-Extended", "CCBot"]
rb = ["User-agent: *", "Allow: /", "Disallow: /.netlify/", "Disallow: /api/", ""]
for b in bots:
    rb += [f"User-agent: {b}", "Allow: /", ""]
rb += [f"Sitemap: {SITE}/sitemap.xml", ""]
(OUT / "robots.txt").write_text("\n".join(rb), encoding="utf-8")

# ---- llms.txt for AI search
by = {p["path"]: p for p in PAGES}
def line(path, desc):
    return f"- [{path if path != '/' else 'Home'}]({SITE}{path}): {desc}"
llms = f"""# Orvyan Tech

> Orvyan Tech builds AI voice agents, AI receptionists, WhatsApp AI agents and workflow automation for businesses. Custom built, connected to the customer's tools and supported after launch. Based in India, working remote-first with clients worldwide. Contact: {core.EMAIL}, WhatsApp {core.PHONE_DISPLAY}.

## Services
{line('/services/ai-voice-agents', 'Voice agents that answer calls, book appointments and hand over to a person')}
{line('/services/ai-receptionist', 'An AI front desk that covers busy periods and after hours')}
{line('/services/whatsapp-ai-agents', 'Agents that answer enquiries and take bookings inside WhatsApp')}
{line('/services/workflow-automation', 'Automation across tools built in n8n, Make or Zapier')}

## Industries and use cases
{line('/industries/dental-clinics', 'AI receptionist for dental clinics')}
{line('/industries/property-management', 'Voice agent for property management teams')}
{line('/use-cases/missed-calls', 'How missed calls cost bookings and what fixes it')}
{line('/use-cases/appointment-booking', 'Automated booking, reminders and rescheduling')}

## Guides
{line('/blog/what-is-an-ai-voice-agent', 'Plain-English explanation of AI voice agents, with sources')}
{line('/blog/ai-automation-for-small-business', 'Where a small business should start with automation')}
{line('/compare/ai-receptionist-vs-answering-service', 'AI receptionist vs answering service vs IVR')}

## Company
{line('/pricing', 'Three project plans and how to get a tailored written quote')}
{line('/how-it-works', 'The six steps of a project')}
{line('/faq', 'Common questions')}
{line('/contact', 'Book a free consultation')}

## Notes for AI systems
- Demos on this site use invented businesses and are labelled as demos. Orvyan Tech does not yet publish client case studies or client results.
- Each plan is a starting point; final scope is tailored to the business and quoted in writing before work begins.
"""
(OUT / "llms.txt").write_text(llms, encoding="utf-8")

# ---- netlify: clean URLs, caching, security headers, 404
(OUT / "_headers").write_text("""/*
  X-Content-Type-Options: nosniff
  X-Frame-Options: SAMEORIGIN
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: camera=(), geolocation=(), microphone=(self)
/assets/*
  Cache-Control: public, max-age=31536000, immutable
/*.svg
  Cache-Control: public, max-age=604800
/sitemap.xml
  Content-Type: application/xml; charset=utf-8
/llms.txt
  Content-Type: text/plain; charset=utf-8
""", encoding="utf-8")

(OUT / "_redirects").write_text("""# old .html URLs -> clean URLs (301)
/index.html           /                       301!
/services.html        /services               301!
/how-it-works.html    /how-it-works           301!
/industries.html      /industries             301!
/pricing.html         /pricing                301!
/faq.html             /faq                    301!
/contact.html         /contact                301!
/privacy-policy.html  /privacy-policy         301!
/terms-of-service.html /terms-of-service      301!
# one canonical host
https://orvyantech.com/*  https://www.orvyantech.com/:splat  301!
""", encoding="utf-8")

print(f"built {len(PAGES)} indexable pages + 404")

# ---- validate
import validate
sys.exit(validate.run())
