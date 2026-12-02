from core import *


def home():
    h = head(
        "AI Voice Agents & Receptionists | Orvyan Tech",
        "Orvyan Tech builds AI voice agents that answer every call and book the appointment, plus WhatsApp agents and workflow automation. Try the live demo.",
        "/", schemas=[ORG, WEBSITE],
    )
    h += f"""
<section class="hero"><div class="wrap hero-grid">
  <div>
    <span class="eyebrow"><i></i> Live demo below. Talk to it, no signup</span>
    <h1>An AI receptionist that <span class="hl">answers every call</span> and books the job.</h1>
    <p class="lede">We build AI voice agents, WhatsApp agents and workflow automation for service businesses of any size. It answers, books, qualifies and follows up, connected to the tools you already use. We set it up and stay on to run it.</p>
    <div class="hero-actions">
      <a class="cta" href="/contact">Book a free consultation {icon('arrow')}</a>
      <a class="cta ghost" href="/how-it-works">See how it works</a>
    </div>
    <div class="chips">
      <span class="chip">{icon('phone')} Voice agents</span>
      <span class="chip">{icon('chat')} WhatsApp agents</span>
      <span class="chip">{icon('bolt')} Workflow automation</span>
    </div>
    <p class="fine">Free 30-minute call. No obligation. Written quote within 24 hours.</p>
  </div>

  <div class="demo reveal" id="demo" aria-label="Live voice agent demo">
    <div class="demo-top"><span class="dot"></span><span class="dot"></span><span class="dot"></span><b>Call Eric</b><span class="tag">Live demo</span></div>
    <div class="seg" role="group" aria-label="Choose a business">
      <button type="button" data-sc="home" aria-pressed="true">Home services</button>
      <button type="button" data-sc="salon" aria-pressed="false">Salon and spa</button>
      <button type="button" data-sc="clinic" aria-pressed="false">Clinic front desk</button>
    </div>
    <div class="log" id="dm-log" aria-live="polite"></div>
    <div class="status"><div class="bars" id="dm-bars" aria-hidden="true"></div><span id="dm-stt">Ready</span><span class="timer" id="dm-tm">2:00</span></div>
    <div class="ctrl"><button class="cta teal" id="dm-go" type="button">Start call</button><span class="form-note">Allow the microphone, or just type.</span></div>
    <form id="dm-form" autocomplete="off"><input id="dm-in" type="text" placeholder="Or type a message" aria-label="Type a message to the agent"><button type="submit">Send</button></form>
    <ul class="try" id="dm-try"></ul>
    <div class="demo-note">This is a demo agent with invented businesses. Nothing you say is saved or sent to anyone. Calls stop after two minutes.</div>
  </div>
</div></section>

<section class="logos"><div class="wrap"><div class="strip">
  <small>Works with the tools you already use</small>
  <span>WhatsApp</span><span>Google Workspace</span><span>HubSpot</span><span>Twilio</span><span>Zapier</span><span>n8n</span><span>Make</span><span>Airtable</span><span>Slack</span>
</div></div></section>

<section><div class="wrap">
  <div class="sec-head reveal"><span class="kicker">What we build</span><h2>Four systems, one goal: work that finishes itself</h2>
  <p>Everything is custom-built around how your business already runs. No template, no forcing you into someone else's workflow.</p></div>
  <div class="grid g4">
    {card("AI voice agents", "Answer inbound calls, qualify the caller, book the slot and write the notes to your CRM. Hand over to a person when it should.", "/services/ai-voice-agents", "phone")}
    {card("AI receptionist", "A front desk that never misses a call, runs after hours and keeps your team on the work in front of them.", "/services/ai-receptionist", "mic", "i", delay=1)}
    {card("WhatsApp AI agents", "Enquiries, bookings and follow-ups inside the chat app your customers already open every day.", "/services/whatsapp-ai-agents", "chat", "a", delay=2)}
    {card("Workflow automation", "Lead routing, reminders, reporting and handoffs between your tools, built in n8n, Make or Zapier.", "/services/workflow-automation", "bolt", delay=3)}
  </div>
</div></section>

<section class="band"><div class="wrap">
  <div class="sec-head reveal"><span class="kicker">Any business that lives on the phone</span><h2>If a missed call costs you money, it fits</h2>
  <p>The same build adapts to any trade where someone has to pick up: home services, clinics, salons, professional firms and trades. The script, the calendar and the handover rules change. The engine does not.</p></div>
  <div class="grid g3">
    {card("Home services", "Repairs, quotes and callouts: book the visit, capture the address, flag the emergencies.", "/industries", "bolt")}
    {card("Clinics and practices", "Book, move and confirm appointments, note the reason for the visit, hand urgent cases to a person.", "/industries", "users", "i", delay=1)}
    {card("Salons, spas and studios", "Fill the diary, take deposits, cut no-shows with reminders and easy rebooking.", "/industries", "spark", "a", delay=2)}
  </div>
  <p class="center" style="margin-top:28px"><a class="cta ghost" href="/industries">See all the industries we build for {icon("arrow")}</a></p>
</div></section>

<section><div class="wrap">
  <div class="sec-head reveal"><span class="kicker">Why it works</span><h2>Automation that fits your business, not the other way round</h2></div>
  <div class="grid g3">
    {card("Live in days, not quarters", "Simple workflows go live in a few days. Bigger agents take two to four weeks, and you see progress every week.", ico="clock")}
    {card("Your data stays yours", "Encrypted connections, secure credential storage and role-based access. Nothing leaves your stack that does not need to.", ico="shield", tone="i", delay=1)}
    {card("A team that stays reachable", "Documentation, a walkthrough and a real person to call after launch. No black box, no disappearing act.", ico="users", tone="a", delay=2)}
  </div>
</div></section>

<section class="band"><div class="wrap">
  <div class="sec-head reveal center"><span class="kicker">How a project runs</span><h2>From first call to live agent in four steps</h2></div>
  <div class="steps">
    <div class="step reveal"><h3>Discovery call</h3><p>You tell us the task that keeps repeating. We tell you honestly whether automation is worth it.</p><span class="when">30 minutes, free</span></div>
    <div class="step reveal d1"><h3>Written scope and quote</h3><p>Workflows, tools, channels, price and timeline on one page. You approve it before any work starts.</p><span class="when">Within 24 hours</span></div>
    <div class="step reveal d2"><h3>Build and test</h3><p>We build it, then test it against real calls and messages from your business, not a polished script.</p><span class="when">Days to 4 weeks</span></div>
    <div class="step reveal d3"><h3>Launch and support</h3><p>Go live, a walkthrough for your team, and a support window while we tune it with real conversations.</p><span class="when">Ongoing</span></div>
  </div>
</div></section>

{faq_block(HOME_FAQ)}
{cta_band("Tell us what eats your week.", "A short call is enough for us to tell you what can be automated, what cannot, and what it would cost.")}
<script defer src="/assets/js/demo.js"></script>
"""
    h = h.replace("</head>", "")  # no-op guard
    write("/", h + foot(), "1.0")


HOME_FAQ = [
    ("What does Orvyan Tech build?", "AI voice agents and AI receptionists that answer calls, WhatsApp agents that handle enquiries and bookings, and workflow automation that connects your tools. Everything is built around how your business already works."),
    ("How long does a project take?", "Simple workflows go live in a few days. Voice and WhatsApp agents usually take two to four weeks, with a progress update every week."),
    ("Do I need to change my existing tools?", "No. We connect to what you already use, such as your calendar, CRM, WhatsApp number or practice and property software, wherever an integration or API exists."),
    ("What happens when the agent cannot help?", "It hands the call or chat to a person and passes along who the caller is, why they called and what has already been said, so nobody has to repeat themselves."),
    ("How much does it cost?", "Every project is quoted after a free consultation because price depends on workflows, tools, channel and volume. You get a written scope and price before any work starts. See <a href=\"/pricing\">how pricing works</a>."),
]
