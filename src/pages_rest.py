import re
from core import *

# ---------------------------------------------------------------- pricing
PRICING_FAQ = [
    ("How much does an AI voice agent cost?", "It depends on the number of workflows, the tools involved, the channel and your call volume, so we quote each project in writing after a free consultation. You see scope, price and timeline before any work starts."),
    ("Why don't you publish fixed prices?", "Two businesses asking for a voice agent can need very different work: one calendar or five systems, one call type or twelve. A fixed price would either overcharge the simple case or hide extras in the complex one. We would rather quote the real thing."),
    ("Is the consultation really free?", "Yes. It is a 30-minute call, with no obligation. You approve a written scope and quote before any work starts."),
    ("Are there running costs after launch?", "Usually yes. Voice and messaging providers charge for usage, and you may want ongoing support. We list these separately in the quote so nothing is a surprise."),
    ("Can I start small?", "Yes. Many projects start with a single workflow or one call type and grow once it works. That is how we recommend starting."),
]


def pricing():
    trail = [("Home", "/"), ("Pricing", "/pricing")]
    h = head("AI Voice Agent Pricing: How We Quote | Orvyan Tech",
             "How Orvyan Tech prices AI voice agents, WhatsApp agents and automation: three project tiers, what moves the price, and a written quote in 24 hours.",
             "/pricing", [breadcrumbs(trail), faq_schema(PRICING_FAQ)])
    h += page_head(trail, "Pricing: a written quote for your case",
                   "Every project is quoted after a free consultation, because the price depends on how many workflows, which tools and whether an agent is involved. What does not change is the structure.")
    h += f"""<section class="tight"><div class="wrap"><div class="grid g3" style="align-items:stretch">
<div class="card price reveal"><h2 style="font-size:1.15rem">Starter</h2><p class="for">One workflow or one agent. For a single, well-defined task that repeats every day.</p><div class="amt">Written quote</div>
<ul class="list"><li>One automation or agent</li><li>Up to two tools connected</li><li>Testing and launch support</li><li>Documentation and walkthrough</li></ul><a class="cta ghost" href="/contact">Get a quote</a></div>
<div class="card price hot reveal d1"><span class="badge">Most common</span><h2 style="font-size:1.15rem">Core</h2><p class="for">A connected system. An agent plus the workflows that feed it.</p><div class="amt">Written quote</div>
<ul class="list"><li>AI agent on one channel, voice or WhatsApp</li><li>Multiple workflow steps</li><li>Calendar or CRM integration</li><li>Human handover rules</li><li>Support window after launch</li></ul><a class="cta" href="/contact">Get a quote {icon('arrow')}</a></div>
<div class="card price reveal d2"><h2 style="font-size:1.15rem">Custom</h2><p class="for">Built around your operation. Several integrations, voice, or internal tooling.</p><div class="amt">Written quote</div>
<ul class="list"><li>Multi-channel agents</li><li>Voice or WhatsApp at scale</li><li>Custom integrations and internal tools</li><li>Rollout plan and team training</li></ul><a class="cta ghost" href="/contact">Get a quote</a></div>
</div>
<p class="fine" style="text-align:center;margin-top:20px">Consultation is free. You approve a written scope and quote before any work starts.</p></div></section>

<section class="band"><div class="wrap">
<div class="sec-head reveal"><span class="kicker">What moves the number</span><h2>Four things decide the price</h2></div>
<div class="grid g4">
{card("Number of workflows", "One clean path costs less than five that branch into each other.", ico="gear")}
{card("Tools involved", "Native integrations are quick. Systems without an API take longer.", ico="link", tone="a", delay=1)}
{card("Channel", "Web chat is simplest. WhatsApp and voice add setup and compliance work.", ico="phone", tone="i", delay=2)}
{card("Volume and edge cases", "High traffic and unusual cases need more guardrails and testing.", ico="shield", delay=3)}
</div></div></section>

<section><div class="wrap"><div class="sec-head reveal"><span class="kicker">What a quote includes</span><h2>No surprises, in writing</h2></div>
<div class="grid g2"><div class="card"><h3>Inside the quote</h3><ul class="list"><li>Scope: exactly what will be built</li><li>Price for the build</li><li>Timeline with weekly progress updates</li><li>What you need to provide</li></ul></div>
<div class="card"><h3>Listed separately</h3><ul class="list"><li>Provider usage costs, such as calls and messages</li><li>Any third-party subscriptions</li><li>Optional ongoing support and tuning</li></ul></div></div></div></section>
{faq_block(PRICING_FAQ)}
{cta_band("Want a number for your case?", "Tell us the process and the tools. You get a written quote with scope, price and timeline.")}
"""
    write("/pricing", h + foot(), "0.9")


# ---------------------------------------------------------- how it works
STEPS = [
    ("Discovery call", "30 minutes, free", "You describe the task that keeps repeating and the tools involved. We ask about call volume, edge cases and who should take over when the agent cannot help. If automation is not worth it, we say so."),
    ("Written scope and quote", "Within 24 hours", "Workflows, tools, channels, price and timeline on one page. You approve it before any work starts, and nothing is built on a handshake."),
    ("Design and connect", "Days to 2 weeks", "We map the flow, write the rules for what the agent may and may not do, and connect your calendar, CRM, phone line or WhatsApp number."),
    ("Build and test", "Days to 4 weeks", "We build it, then test it against your own scenarios, including interruptions and awkward requests, before it touches a real customer. You see progress every week."),
    ("Launch and walkthrough", "Launch day", "Go live, with a walkthrough for your team and documentation they can keep. A named person to call, not a ticket queue."),
    ("Support and tuning", "Ongoing", "The first weeks of real conversations always show something worth improving. We review them with you and tune the agent."),
]


def how():
    trail = [("Home", "/"), ("How it works", "/how-it-works")]
    h = head("How an AI Agent Project Runs | Orvyan Tech",
             "How an Orvyan Tech project runs: discovery call, written quote, build and test, launch and support. Simple workflows in days, agents in two to four weeks.",
             "/how-it-works", [breadcrumbs(trail)])
    h += page_head(trail, "How a project runs, start to finish",
                   "Six steps, a written scope before any work and a progress update every week. Simple workflows go live in a few days. Bigger agents take two to four weeks.")
    rows = "".join(f'<div class="step reveal d{i%4}"><h2 style="font-size:1.15rem">{esc(t)}</h2><p>{esc(d)}</p><span class="when">{esc(w)}</span></div>' for i, (t, w, d) in enumerate(STEPS))
    h += f"""<section class="tight"><div class="wrap"><div class="steps" style="grid-template-columns:repeat(3,1fr)">{rows}</div></div></section>
<section><div class="wrap"><div class="sec-head reveal"><span class="kicker">What we test before launch</span><h2>The checks every agent passes first</h2></div>
<div class="grid g2">
<div class="card reveal"><h3>The calls you actually get</h3><p>We run your own call and message scenarios through the agent, including the messy ones, instead of a polished script.</p></div>
<div class="card reveal d1"><h3>Interruptions and silence</h3><p>Callers talk over agents, pause and change their mind. We test how the agent copes.</p></div>
<div class="card reveal"><h3>Handover to a person</h3><p>We check the transcript, the reason for the call and the collected details all arrive, so nobody starts over.</p></div>
<div class="card reveal d1"><h3>Wrong or missing information</h3><p>If the agent does not have an approved answer, it says the team will confirm rather than guess.</p></div>
<div class="card reveal"><h3>Your tools and calendar</h3><p>We confirm bookings land in the right place, with no double-booking and the right slot length.</p></div>
<div class="card reveal d1"><h3>Urgent and sensitive topics</h3><p>We check that emergencies, complaints and sensitive requests are flagged and passed on correctly.</p></div>
</div></div></section>

<section class="band"><div class="wrap"><div class="sec-head reveal"><span class="kicker">What we need from you</span><h2>Less than you might expect</h2></div>
<div class="grid g3">
{card("A walkthrough of the task", "Show us how the task works today, even if it is messy. We will map it.", ico="doc")}
{card("Access to your tools", "A calendar, CRM or phone number to connect to, shared safely.", ico="link", tone="a", delay=1)}
{card("A named person", "Someone who can answer questions during the build and approve the result.", ico="users", tone="i", delay=2)}
</div></div></section>
{cta_band("Ready to map the highest-value workflow?", "A short call is enough to identify the opportunity, define the outcome and establish the investment.")}
"""
    write("/how-it-works", h + foot(), "0.8")


# -------------------------------------------------------------------- FAQ
FAQ_ALL = [
    ("What does Orvyan Tech do?", "We build AI voice agents, AI receptionists, WhatsApp AI agents and workflow automation for businesses. Everything is custom built around how your business already works, and we stay on to support it."),
    ("Who do you build for?", "We start with appointment-based businesses where missed calls cost money, such as dental clinics and property management teams. We also build for other businesses that run on calls or repeated messages."),
    ("How long does a project take?", "Simple workflows go live in a few days. Voice and WhatsApp agents usually take two to four weeks. You see progress every week."),
    ("What happens when the agent cannot handle a request?", "It hands the call or chat to a person, passing along who the customer is, why they contacted you and what has already been said. You choose which topics always go to a human."),
    ("Do you work with my existing tools?", "Yes. We connect to your calendar, CRM, WhatsApp number or other software wherever an integration or API exists, and we tell you up front when one does not."),
    ("Is my data safe?", "We use encrypted connections, store credentials securely and limit what the agent can access. Privacy rules differ by country, so check requirements with your own advisor."),
    ("How much does it cost?", "Every project is quoted in writing after a free consultation. See <a href=\"/pricing\">pricing</a> for what moves the price."),
    ("Do you publish client case studies?", "We share client results only with written permission and verified outcomes. The examples on this site are clearly identified as demo builds, so you can evaluate the approach without mistaking an example for a client result."),
    ("Where are you based?", "We are based in India and work remote-first, serving clients worldwide. You can reach us by WhatsApp or email, and we reply within 24 hours."),
    ("Can I try an agent before I commit?", "Yes. The live demo on our <a href=\"/\">home page</a> lets you talk to a working voice agent right now, with no signup."),
]


def faq():
    trail = [("Home", "/"), ("FAQ", "/faq")]
    h = head("FAQ: AI Voice Agents & Automation | Orvyan Tech",
             "Answers about Orvyan Tech: what we build, timelines, handover to humans, integrations, data safety, pricing and case studies.",
             "/faq", [breadcrumbs(trail), faq_schema(FAQ_ALL)])
    h += page_head(trail, "Frequently asked questions", "Straight answers about what we build, how long it takes, what it costs and what it cannot do.")
    rows = "".join(f'<details><summary>{esc(q)}</summary><div class="ans"><p>{a}</p></div></details>' for q, a in FAQ_ALL)
    h += f'''<section class="tight"><div class="wrap"><div class="faq reveal">{rows}</div></div></section>
<section class="band"><div class="wrap"><div class="sec-head reveal"><span class="kicker">Judging any provider</span><h2>Four things to ask before you buy</h2>
<p>This applies to us and to anyone else you talk to. A provider who is comfortable with these is usually a good sign.</p></div>
<div class="grid g2">
<div class="card reveal"><h3>Can I see a live demo of a real task?</h3><p>Not a polished recording. A live agent doing something from your business.</p></div>
<div class="card reveal d1"><h3>Can I interrupt it mid-sentence?</h3><p>Real callers do. Try it, and see how the agent copes.</p></div>
<div class="card reveal"><h3>Can I see what it heard and did?</h3><p>A record of each call lets you check the agent and improve it.</p></div>
<div class="card reveal d1"><h3>How and when does it hand over to a person?</h3><p>A clear answer here matters more than any feature list.</p></div>
</div></div></section>''' + cta_band("Still have a question?", "Ask us on WhatsApp or book a short call. We reply within 24 hours.")
    write("/faq", h + foot(), "0.7")


# ---------------------------------------------------------------- contact
def contact():
    trail = [("Home", "/"), ("Contact", "/contact")]
    h = head("Book a Free Consultation | Orvyan Tech",
             "Book a free 30-minute consultation with Orvyan Tech. Tell us the task that keeps repeating and we will say whether automation is worth it.",
             "/contact", [breadcrumbs(trail), {"@context": "https://schema.org", "@type": "ContactPage", "url": SITE + "/contact", "name": "Contact Orvyan Tech"}])
    h += page_head(trail, "Book a free consultation",
                   "Thirty minutes, no obligation. Tell us the task that keeps repeating and we will tell you whether automation is worth it.")
    h += f"""<section class="tight"><div class="wrap" style="display:grid;grid-template-columns:1.15fr .85fr;gap:36px;align-items:start" id="cgrid">
<form class="form card" id="contactForm" action="{FORM}" method="post">
  <div class="row2"><label>Your name<input name="name" type="text" autocomplete="name" required></label><label>Email<input name="email" type="email" autocomplete="email" required></label></div>
  <div class="row2"><label>Business name<input name="company" type="text" autocomplete="organization"></label>
  <label>What do you need?<select name="interest"><option>AI voice agent</option><option>AI receptionist</option><option>WhatsApp agent</option><option>Workflow automation</option><option>Not sure yet</option></select></label></div>
  <label>What would you like to automate?<textarea name="message" required placeholder="A sentence or two is enough."></textarea></label>
  <input class="hp" type="text" name="_gotcha" tabindex="-1" autocomplete="off" aria-hidden="true">
  <input type="hidden" name="source" value="orvyantech.com">
  <button class="cta" type="submit" style="justify-content:center">Send request {icon('arrow')}</button>
  <p class="form-note">We reply within 24 hours. If the form does not go through, email {EMAIL} or message us on WhatsApp.</p>
</form>
<div style="display:grid;gap:16px">
  <div class="card"><div class="ico">{icon('chat')}</div><h2 style="font-size:1.15rem">WhatsApp</h2><p>The fastest route if you just have a question.</p><a class="more" href="{WHATSAPP}" target="_blank" rel="noopener">Message us {icon('arrow')}</a></div>
  <div class="card"><div class="ico a">{icon('inbox')}</div><h2 style="font-size:1.15rem">Email</h2><p>For longer briefs or documents.</p><a class="more" href="mailto:{EMAIL}">{EMAIL} {icon('arrow')}</a></div>
  <div class="card"><div class="ico i">{icon('phone')}</div><h2 style="font-size:1.15rem">Call</h2><p>Prefer to talk? <a href="tel:{PHONE_E164}" style="color:var(--teal)">{PHONE_DISPLAY}</a></p></div>
</div></div></section>
<style>@media (max-width:900px){{#cgrid{{grid-template-columns:1fr!important}}}}</style>
"""
    write("/contact", h + foot(), "0.8")


# ------------------------------------------------------------- compare
def compare():
    trail = [("Home", "/"), ("Compare", "/compare/ai-receptionist-vs-answering-service"), ("AI receptionist vs answering service", "/compare/ai-receptionist-vs-answering-service")]
    faqs = [
        ("Is an AI receptionist cheaper than an answering service?", "It depends on your call volume and how each provider charges, so compare real quotes. Human answering services commonly charge by minute or by call, while an AI setup has a build cost and usage costs."),
        ("Which is better for sensitive calls?", "A trained person is usually better at judgment, empathy and unusual situations. A well-built agent hands those calls to a person rather than improvising."),
        ("Can I use both?", "Yes. Many businesses use an agent for routine calls and keep people for escalations."),
        ("Is an AI receptionist the same as an IVR menu?", "No. An IVR uses preset menus and keypad presses. A voice agent understands natural speech and can handle open-ended requests."),
    ]
    h = head("AI Receptionist vs Answering Service vs IVR | Orvyan Tech",
             "How an AI receptionist compares with a human answering service and an IVR phone menu, honestly: strengths, limits and when to use each.",
             "/compare/ai-receptionist-vs-answering-service", [breadcrumbs(trail), faq_schema(faqs)])
    h += page_head(trail, "AI receptionist vs answering service vs IVR",
                   "Three ways to handle calls you cannot pick up. Each is good at something different, and the right choice depends on your calls.")
    h += f"""<section class="tight"><div class="wrap"><div class="layout"><article class="prose">
<div class="answer"><p><b>In short:</b> An IVR routes callers with menus. A human answering service answers with a person. An AI receptionist answers with software that understands natural speech and completes routine tasks. People are better at judgment, and AI is better at being there every time.</p></div>
<h2>Side by side</h2>
<div class="tbl-wrap"><table class="tbl"><thead><tr><th></th><th>IVR menu</th><th>Answering service</th><th>AI receptionist</th></tr></thead><tbody>
<tr><td>How callers interact</td><td>Keypad presses or single words</td><td>Talk to a person</td><td>Natural speech</td></tr>
<tr><td>Open-ended questions</td><td>Cannot handle them</td><td>Handled well</td><td>Can handle many, hands off the rest</td></tr>
<tr><td>Books into your calendar</td><td>No</td><td>Depends on the plan</td><td>Yes, when connected</td></tr>
<tr><td>Several calls at once</td><td>Yes</td><td>Limited by staff</td><td>Yes</td></tr>
<tr><td>Judgment and empathy</td><td>None</td><td>Strong</td><td>Limited, so it hands over</td></tr>
<tr><td>After-hours cover</td><td>Yes</td><td>Often at a higher rate</td><td>Yes</td></tr>
<tr><td>Setup</td><td>Menu tree design</td><td>Script and handover rules</td><td>Call mapping, tool connections and testing</td></tr>
</tbody></table></div>
<h2>When each makes sense</h2>
<ul><li><b>IVR</b> suits a simple routing need, such as sending callers to billing or support, where no conversation is required.</li>
<li><b>An answering service</b> suits businesses whose calls are mostly messages, or sensitive and varied enough that a trained person should take them.</li>
<li><b>An AI receptionist</b> suits high-volume, repeatable calls such as bookings, hours and routine questions, with a handover for the rest.</li></ul>
<h2>The honest take</h2>
<p>Most businesses do not need to choose one. A common setup is an agent that takes the routine load and passes complaints, sensitive calls and unusual requests to a person. If you are comparing providers, ask for a live demo of a real task from your business, try interrupting the agent mid-sentence, and ask how handover works.</p>
<p>Learn more about the <a href="/services/ai-receptionist">AI receptionist</a>, read the <a href="/blog/what-is-an-ai-voice-agent">plain-English guide to voice agents</a>, or see <a href="/use-cases/missed-calls">how missed calls cost you bookings</a>.</p>
</article><aside class="side"><div class="card"><h3>Not sure which fits?</h3><p>Tell us your calls and we will say honestly which is worth doing.</p><p style="margin-top:14px"><a class="cta sm" href="/contact">Book a consultation {icon('arrow')}</a></p></div></aside></div></div></section>
{faq_block(faqs)}
{cta_band("Want to hear it for yourself?", "Try the live demo, then tell us about your calls.", primary=("/#demo", "Try the demo"), secondary=("/contact", "Book a consultation"))}
"""
    write("/compare/ai-receptionist-vs-answering-service", h + foot(), "0.8")


# ------------------------------------------------------------------ legal
def legal(slug, title, h1, src, desc):
    t = open(ROOT.parent / "repo" / src, encoding="utf-8").read()
    body = re.search(r'<article class="doc legal">(.*?)</article>', t, re.S).group(1)
    body = re.sub(r'<h1>.*?</h1>', "", body, count=1, flags=re.S)
    body = re.sub(r'<!--.*?-->', "", body, flags=re.S)
    trail = [("Home", "/"), (h1, f"/{slug}")]
    h = head(title, desc, f"/{slug}", [breadcrumbs(trail)])
    h += page_head(trail, h1, "How we handle your information and the terms of working with Orvyan Tech.")
    h += f'<section class="tight"><div class="wrap"><article class="prose">{body}</article></div></section>'
    write(f"/{slug}", h + foot(), "0.3")


def notfound():
    h = head("Page Not Found | Orvyan Tech", "That page could not be found. Go back to the Orvyan Tech home page.", "/404", noindex=True)
    h += f"""<section class="hero"><div class="wrap" style="max-width:720px;text-align:center"><span class="eyebrow">Error 404</span><h1>That page <span class="hl">wandered off</span>.</h1>
<p class="lede" style="margin:0 auto 24px">The link may be old or mistyped. Try one of these instead.</p>
<div class="hero-actions" style="justify-content:center"><a class="cta" href="/">Back to home {icon('arrow')}</a><a class="cta ghost" href="/services">Services</a><a class="cta ghost" href="/blog">Blog</a></div></div></section>"""
    write("/404", h + foot(), index=False)


def build():
    pricing(); how(); faq(); contact(); compare(); notfound()
    legal("privacy-policy", "Privacy Policy | Orvyan Tech", "Privacy policy", "privacy-policy.html", "How Orvyan Tech collects, uses and protects your information when you visit our website or use our services.")
    legal("terms-of-service", "Terms of Service | Orvyan Tech", "Terms of service", "terms-of-service.html", "The terms that govern use of the Orvyan Tech website and the professional services we provide.")
