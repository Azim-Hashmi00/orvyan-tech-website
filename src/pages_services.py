from core import *

SERVICES = [
    dict(
        slug="ai-voice-agents", name="AI voice agents", ico="phone", tone="",
        title="AI Voice Agents for Business Calls | Orvyan Tech",
        desc="Custom AI voice agents that answer calls, book appointments and hand over to your team. Built, connected to your tools and supported by Orvyan Tech.",
        h1="AI voice agents that answer, book and <span class=\"hl\">hand over cleanly</span>",
        lede="A voice agent picks up every call, understands what the caller wants, takes action in your calendar or CRM, and passes the call to a person when it should. We build it around your business and stay on to run it.",
        answer="An AI voice agent is software that answers phone calls and talks with callers in natural speech, then completes tasks such as booking an appointment or logging a request. When a call needs a person, it hands the call over with the details already collected.",
        body="""
<h2>What a voice agent does on a call</h2>
<p>A single call moves through four steps in a fraction of a second, so the caller just hears a conversation. The agent turns speech into text, an AI model works out what the caller wants and decides the next step, the reply is turned back into natural speech, and a separate layer handles pauses and interruptions so the agent knows when to talk and when to stop.</p>
<p>Around that sits the part that makes it useful for a business: access to your calendar, your CRM or your ticketing tool, and a set of rules about what the agent may and may not do. Without those, it is a chatbot with a voice. With them, it is a front desk.</p>

<h2>The calls we build for</h2>
<ul>
<li><b>Appointment booking and rescheduling.</b> Check availability, book, move and confirm, with a text confirmation after the call.</li>
<li><b>Routine questions.</b> Hours, location, services, insurance or application basics, answered from information you approve.</li>
<li><b>Lead qualification.</b> Ask a few fixed questions, capture the details and pass hot leads to your team straight away.</li>
<li><b>Urgent and sensitive calls.</b> Flag them, collect the essentials and route to a person instead of improvising.</li>
<li><b>After-hours calls.</b> Cover evenings, weekends and busy periods when nobody can pick up.</li>
<li><b>Outbound reminders and follow-ups.</b> Confirmations and recalls, where the rules in your region allow it.</li>
</ul>

<h2>Handover is part of the design</h2>
<p>The most common reason a voice agent disappoints is that nobody planned what happens when it cannot help. We design the handover first. When a call goes to a person, they receive a transcript, the caller's reason for calling and everything already collected, so the caller never starts over. You decide which call types always go to a human, such as complaints or anything sensitive.</p>

<h2>How we build one</h2>
<ol>
<li><b>Map your calls.</b> We list your most repetitive call types and mark the ones that need a person.</li>
<li><b>Connect your tools.</b> Calendar, CRM, practice or property software and your phone line, wherever an integration or API exists.</li>
<li><b>Test on real examples.</b> We run your own call scenarios, including interruptions and awkward requests, before anything goes live.</li>
<li><b>Launch and tune.</b> Go live with a support window, then improve it using what real callers actually say.</li>
</ol>

<div class="note"><p><b>Honest limits.</b> A voice agent does not replace human judgment in new situations, and it is only as accurate as the information it is connected to. If your calendar or price list is wrong, the agent will be wrong too. Calls you make to people, rather than receive, often come with extra rules that differ by region, so check with your own legal advisor before using any agent for outbound calls or call recording.</p></div>

<h2>Try it before you talk to us</h2>
<p>The demo on our <a href="/">home page</a> is a working voice agent with two invented businesses. Interrupt it, ask it something awkward, ask for a person. That is the fastest way to judge whether this fits your business.</p>
""",
        faqs=[
            ("What is an AI voice agent in simple terms?", "It is software that answers phone calls and talks like a person, then completes simple tasks such as booking an appointment. It hands the call to a human when needed."),
            ("How is a voice agent different from an IVR phone menu?", "An IVR guides callers through preset menus using keypad presses or single-word commands and cannot handle open-ended questions. A voice agent understands natural speech and can respond to open-ended requests. See our <a href=\"/blog/what-is-an-ai-voice-agent\">plain-English guide</a>."),
            ("Can it hand a call to a human?", "Yes. A good setup passes along the transcript, the caller's reason for calling and the details already collected, so the caller does not have to repeat themselves."),
            ("What should I check before using one?", "Ask for a live demo of a real task from your business, try interrupting the agent mid-sentence, ask to see a record of what it heard and did, and ask exactly how and when it hands a call to a person."),
            ("Which phone systems does it work with?", "We connect to your existing number and tools wherever an integration or API exists. Tell us what you use on the consultation call and we will say plainly what is and is not possible."),
        ],
        related=[("AI receptionist", "/services/ai-receptionist"), ("Missed calls", "/use-cases/missed-calls"), ("Appointment booking", "/use-cases/appointment-booking"), ("Pricing", "/pricing")],
    ),
    dict(
        slug="ai-receptionist", name="AI receptionist", ico="mic", tone="i",
        title="AI Receptionist for Small Business | Orvyan Tech",
        desc="An AI receptionist that answers every call, books appointments and covers after hours, with a clean handover to your team. Custom built by Orvyan Tech.",
        h1="An AI receptionist that <span class=\"hl\">never misses a call</span>",
        lede="Your front desk is busy, on another line or closed, and the next caller hangs up. An AI receptionist answers every call, handles the routine ones and sends the rest to the right person with the details already taken.",
        answer="An AI receptionist is a voice agent set up as your front desk. It answers calls, books and moves appointments, answers routine questions, takes messages and passes anything it cannot handle to a person.",
        body="""
<h2>What changes at the front desk</h2>
<p>Most small businesses lose calls for ordinary reasons: the team is with a customer, the phone rings after closing, or two calls arrive at once. A caller who reaches voicemail often calls the next business instead. An AI receptionist removes that gap without adding a salary.</p>

<h2>What it handles, and what it passes on</h2>
<div class="grid g2" style="margin:18px 0">
<div class="card"><h3>It handles</h3><ul class="list"><li>Booking, moving and confirming appointments</li><li>Hours, location, services and basic policy questions</li><li>Taking a clear message with name, number and reason</li><li>Collecting details from a new enquiry</li><li>Calls outside working hours</li></ul></div>
<div class="card"><h3>It passes to a person</h3><ul class="list no"><li>Complaints and upset callers</li><li>Anything sensitive or medical, legal or financial</li><li>Unusual requests it has no rule for</li><li>A caller who simply asks for a human</li><li>Anything you mark as always human</li></ul></div>
</div>

<h2>AI receptionist vs answering service vs voicemail</h2>
<div class="tbl-wrap"><table class="tbl">
<thead><tr><th></th><th>Voicemail</th><th>Answering service</th><th>AI receptionist</th></tr></thead>
<tbody>
<tr><td>Answers the call</td><td>No, takes a message</td><td>Yes, by a person</td><td>Yes, instantly</td></tr>
<tr><td>Books into your calendar</td><td>No</td><td>Depends on the plan</td><td>Yes, when connected</td></tr>
<tr><td>Handles several calls at once</td><td>Records them</td><td>Limited by staff</td><td>Yes</td></tr>
<tr><td>Works after hours</td><td>Yes</td><td>Often at a higher rate</td><td>Yes</td></tr>
<tr><td>Judgment in new situations</td><td>None</td><td>Good</td><td>Limited, so it hands over</td></tr>
</tbody></table></div>
<p style="margin-top:14px">The honest summary: people are better at judgment, empathy and exceptions. An AI receptionist is better at being there every time, for every routine call. Many businesses use both, with the agent taking the routine load and people handling the rest. We cover this in more depth in <a href="/compare/ai-receptionist-vs-answering-service">AI receptionist vs answering service</a>.</p>

<h2>Set up around your business</h2>
<p>We do not hand you a template. We map your call types, connect your calendar and tools, write the rules for what the agent can say, and test it with your own scenarios before it answers a real caller. After launch we stay on, because the first weeks of real calls always show something worth tuning.</p>
""",
        faqs=[
            ("What is an AI receptionist?", "It is a voice agent set up as your front desk. It answers calls, books and moves appointments, answers routine questions and passes anything it cannot handle to a person."),
            ("Will callers know it is an AI?", "We build the agent to say so if asked. Honest agents tend to build more trust, and some regions have rules about disclosing automated calls."),
            ("What happens to calls it cannot handle?", "It hands them to a person with a transcript, the reason for the call and the details collected, or takes a clear message if nobody is available."),
            ("Does it work outside business hours?", "Yes. After-hours cover is one of the most common reasons businesses set one up."),
            ("Can it replace my receptionist?", "That is your decision, not ours. Most teams use it to take the routine call load so their people can focus on patients, tenants or customers in front of them."),
        ],
        related=[("AI voice agents", "/services/ai-voice-agents"), ("Industries we build for", "/industries"), ("Missed calls", "/use-cases/missed-calls")],
    ),
    dict(
        slug="whatsapp-ai-agents", name="WhatsApp AI agents", ico="chat", tone="a",
        title="WhatsApp AI Agents for Business | Orvyan Tech",
        desc="WhatsApp AI agents that answer enquiries, take bookings and follow up inside the chat your customers already use. Custom built by Orvyan Tech.",
        h1="WhatsApp AI agents that <span class=\"hl\">reply while you work</span>",
        lede="Customers message on WhatsApp because it is easy, then wait. A WhatsApp agent answers common questions, takes bookings and collects details, and brings in a person when the conversation needs one.",
        answer="A WhatsApp AI agent is software that replies to customer messages inside WhatsApp, answers common questions, takes bookings and captures lead details, then hands the chat to a person when needed.",
        body="""
<h2>Why WhatsApp</h2>
<p>For many businesses, WhatsApp is where customers already are. They ask about prices, availability and order status, often outside working hours, and expect a quick reply. A slow reply usually means a lost sale. An agent keeps the conversation moving while your team is busy.</p>

<h2>What a WhatsApp agent can do</h2>
<ul>
<li><b>Answer common questions</b> from information you approve, such as services, hours and how to book.</li>
<li><b>Take bookings</b> and write them into your calendar, with reminders to reduce no-shows.</li>
<li><b>Qualify new enquiries</b> by asking a few set questions and passing the good ones to your team.</li>
<li><b>Send follow-ups</b> and confirmations, using approved message templates where WhatsApp requires them.</li>
<li><b>Hand over to a person</b> with the full chat history when the customer asks or the topic is sensitive.</li>
</ul>

<h2>Rules that matter</h2>
<p>WhatsApp has its own rules for business messaging, including approved templates for messages that start a conversation and consent for marketing messages. We build within those rules and tell you plainly what a number can and cannot do. Setup runs through the official WhatsApp Business platform, and the cost of messages depends on your provider and region.</p>

<div class="note"><p><b>Honest limits.</b> A WhatsApp agent answers from the information it is given. If your price list or opening hours change, it needs updating. We set that up so you can change it yourself, and we are available when you need help.</p></div>

<h2>Voice and WhatsApp together</h2>
<p>Many businesses pair the two: a voice agent for calls and a WhatsApp agent for chats, both writing into the same calendar and CRM. A caller who reaches voicemail can get a text confirmation and carry on in WhatsApp. See <a href="/services/ai-voice-agents">AI voice agents</a> for the phone side.</p>
""",
        faqs=[
            ("Do I need the WhatsApp Business API?", "For an automated agent, usually yes. We set it up through the official WhatsApp Business platform and explain the costs and approvals involved before you commit."),
            ("Can it take bookings inside the chat?", "Yes, when connected to your calendar. The customer picks a time, the booking is created and a reminder is sent."),
            ("What if the customer wants a human?", "The agent hands the chat to your team with the full history, so the customer does not repeat anything."),
            ("Can it send messages to customers first?", "Only within WhatsApp's rules, which require approved templates and consent for many outbound messages. We build to those rules."),
            ("Does it speak other languages?", "It can reply in the languages your customers use. Tell us which ones on the consultation call and we will test them before launch."),
        ],
        related=[("AI voice agents", "/services/ai-voice-agents"), ("Workflow automation", "/services/workflow-automation"), ("Appointment booking", "/use-cases/appointment-booking"), ("Pricing", "/pricing")],
    ),
    dict(
        slug="workflow-automation", name="Workflow automation", ico="bolt", tone="",
        title="Business Workflow Automation (n8n, Make) | Orvyan Tech",
        desc="Workflow automation that connects your tools and removes repeat work, built in n8n, Make or Zapier. Mapped, tested and supported by Orvyan Tech.",
        h1="Workflow automation that <span class=\"hl\">connects your tools</span>",
        lede="The same task, done by hand, every day. Lead details copied between tabs, reminders sent late, reports built on Friday afternoon. We map one workflow, build it, test it and expand only after it works.",
        answer="Workflow automation uses software to complete routine, repeatable business tasks across your tools without someone doing each step by hand. Rules handle the predictable steps, AI handles the steps that need understanding, and people handle judgment and exceptions.",
        body="""
<h2>Start with one workflow, not a tool</h2>
<p>The most common mistake is starting with a tool. We start with one repetitive task, write down every step, mark each step as a fixed rule, something that needs AI to understand, or something that needs a person, and look for waste before automating anything. Reports nobody reads and approval steps nobody remembers the reason for should be removed, not automated.</p>

<h2>Rules or AI?</h2>
<p>Automation follows a rule you set in advance: when X happens, do Y. AI looks at information and makes a judgment at a step, such as deciding whether a message is a sales lead or a support request. A simple rule is often enough. If an invoice is 30 days overdue and you want a reminder to go out, you need a rule, not AI. We use AI only where a rule cannot capture what is going on.</p>

<h2>Examples we build</h2>
@@WORKFLOW_CARDS@@

<h2>Custom or off-the-shelf</h2>
<p>If your workflow is common and simple, a ready-made tool may be all you need, and we will say so. If it is specific to your business, spans several systems or keeps breaking the tools you have tried, custom work may be worth discussing. Our guide <a href="/blog/ai-automation-for-small-business">AI automation for small business</a> walks through how to choose.</p>

<div class="note"><p><b>Honest limits.</b> Automation is not set-and-forget. High-stakes work such as payroll or accounting needs a person involved, AI steps need checking and upkeep, and messy records produce messy automation, so we clean up first.</p></div>
""",
        faqs=[
            ("What is the difference between automation and AI?", "Automation follows rules you set in advance: when something happens, do something else. AI looks at information and makes a decision or prediction at a step. Many workflows use both."),
            ("Where should a small business start?", "Start with one repetitive task. Map every step, decide which are rules, which need AI and which need a person, and get that one workflow working before adding more."),
            ("Which tools do you build in?", "n8n, Make and Zapier, plus custom code where those are not enough. We choose based on your tools and who will maintain it."),
            ("What can't be automated?", "Decisions that depend on experience, goals and market context, such as long-term strategy, are not something automation can fully evaluate. High-stakes work also needs a person involved."),
            ("Who maintains it after launch?", "We offer ongoing support, and every build comes with documentation and a walkthrough so your team understands what it does."),
        ],
        related=[("WhatsApp AI agents", "/services/whatsapp-ai-agents"), ("AI voice agents", "/services/ai-voice-agents"), ("How it works", "/how-it-works"), ("Pricing", "/pricing")],
    ),
]


WORKFLOW_CARDS = ('<div class="grid g2" style="margin:18px 0">'
    + card("Lead sorting and routing", "New enquiries are read, sorted by type and sent to the right person, with the details logged in your CRM.", ico="inbox")
    + card("Appointment reminders", "Confirmations and reminders sent automatically, with easy rescheduling to cut no-shows.", ico="calendar", tone="a", delay=1)
    + card("Invoice and document logging", "Details pulled from invoices or forms and recorded, so nobody retypes them.", ico="doc", tone="i")
    + card("Reporting and handoffs", "Weekly summaries assembled on a schedule and passed between teams with context.", ico="link", delay=1)
    + '</div>')


def service_page(s):
    path = f"/services/{s['slug']}"
    trail = [("Home", "/"), ("Services", "/services"), (s["name"], path)]
    schemas = [
        breadcrumbs(trail),
        {"@context": "https://schema.org", "@type": "Service", "name": s["name"], "serviceType": s["name"], "provider": {"@id": SITE + "/#org"},
         "areaServed": "Worldwide", "description": s["desc"], "url": SITE + path},
        faq_schema(s["faqs"]),
    ]
    h = head(s["title"], s["desc"], path, schemas)
    related = "".join(f'<a class="chip" href="{p}">{esc(n)}</a>' for n, p in s["related"])
    h += page_head(trail, s["h1"], s["lede"])
    h += f"""<section class="tight"><div class="wrap"><div class="layout">
<article class="prose">
<div class="answer"><p><b>In short:</b> {s['answer']}</p></div>
{s['body'].replace('@@WORKFLOW_CARDS@@', WORKFLOW_CARDS)}
<h2>Related</h2><div class="chips" style="margin-top:8px">{related}</div>
</article>
<aside class="side">
<div class="card"><div class="ico {s['tone']}">{icon(s['ico'])}</div><h3>Get a written quote</h3><p>Tell us the task and the tools. You get scope, price and timeline within 24 hours of the call.</p><p style="margin-top:14px"><a class="cta sm" href="/contact">Book a consultation {icon('arrow')}</a></p></div>
<div class="card"><h3>Try the live demo</h3><p>Talk to a working voice agent right now. No signup.</p><a class="more" href="/#demo" style="display:inline-flex;gap:6px;font-weight:600;color:var(--teal);text-decoration:none">Open the demo {icon('arrow')}</a></div>
</aside>
</div></div></section>
{faq_block(s['faqs'])}
{cta_band("Want this built for your business?", "A short call is enough for us to say what is possible, what is not, and what it would cost.")}
"""
    write(path, h + foot(), "0.9")


def services_hub():
    trail = [("Home", "/"), ("Services", "/services")]
    h = head("AI Voice Agents & Automation Services | Orvyan Tech",
             "Four services: AI voice agents, AI receptionists, WhatsApp AI agents and workflow automation, custom built and supported by Orvyan Tech.",
             "/services", [breadcrumbs(trail)])
    h += page_head(trail, "Services: four systems, built around your business",
                   "Answer, qualify and book on the channels your customers use, and automate the work between your tools. Everything is custom built, not off-the-shelf.")
    cards = "".join(card(s["name"], s["lede"], f"/services/{s['slug']}", s["ico"], s["tone"], delay=i % 4, h="h2") for i, s in enumerate(SERVICES))
    h += f"""<section class="tight"><div class="wrap"><div class="grid g2">{cards}</div></div></section>

<section class="band"><div class="wrap">
<div class="sec-head reveal"><span class="kicker">Which one first</span><h2>Start with the problem that costs you the most</h2>
<p>You do not need all four. Most businesses start with one, prove it works, then add another. This table is the honest shortcut.</p></div>
<div class="tbl-wrap reveal"><table class="tbl"><thead><tr><th>If this is your problem</th><th>Start with</th><th>Why</th></tr></thead><tbody>
<tr><td>Calls go to voicemail and bookings walk away</td><td><a href="/services/ai-receptionist">AI receptionist</a></td><td>It answers every call and books straight into your calendar.</td></tr>
<tr><td>You need calls handled, qualified and logged, not just answered</td><td><a href="/services/ai-voice-agents">AI voice agent</a></td><td>It takes action in your CRM and hands over with the details.</td></tr>
<tr><td>Customers message you on WhatsApp and wait for a reply</td><td><a href="/services/whatsapp-ai-agents">WhatsApp AI agent</a></td><td>It answers and books inside the chat they already use.</td></tr>
<tr><td>The same task is copied between tools every day</td><td><a href="/services/workflow-automation">Workflow automation</a></td><td>One mapped workflow removes the repeat work.</td></tr>
</tbody></table></div></div></section>

<section><div class="wrap">
<div class="sec-head reveal"><span class="kicker">What every build includes</span><h2>The same foundations, whichever service you pick</h2></div>
<div class="grid g3">
{card("A written scope first", "Workflows, tools, channels, price and timeline on one page. You approve it before any work starts.", ico="doc", h="h3")}
{card("Tested on your real cases", "We test against your own calls and messages, including interruptions and awkward requests, before launch.", ico="check", tone="a", delay=1, h="h3")}
{card("A clean handover to people", "When the agent cannot help, a person gets the caller's reason and everything collected, so nobody repeats themselves.", ico="users", tone="i", delay=2, h="h3")}
{card("Connected to your tools", "Calendar, CRM, phone line or WhatsApp number, wherever an integration or API exists. We say plainly when one does not.", ico="link", h="h3")}
{card("Documentation and a walkthrough", "Your team understands what it does and how to change it. No black box.", ico="gear", tone="a", delay=1, h="h3")}
{card("Support after launch", "The first weeks of real conversations always show something to improve. We review and tune with you.", ico="shield", tone="i", delay=2, h="h3")}
</div></div></section>
{cta_band("Tell us what eats your week.", "A short call is enough for us to tell you what can be automated, what cannot, and what it would cost.")}
"""
    write("/services", h + foot(), "0.9")


def build():
    services_hub()
    for s in SERVICES:
        service_page(s)
