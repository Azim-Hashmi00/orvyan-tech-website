from core import *

BUILDS = [
    {
        "slug": "voice-receptionist",
        "name": "Voice receptionist that books the job",
        "tag": "Voice agent",
        "problem": "A trades business misses calls while the engineer is on a roof. The caller rings the next plumber on the list, and the job is gone.",
        "built": "An inbound voice agent that answers on the first ring, works out whether the call is a booking, a question or an emergency, captures the address, books into the calendar and texts a confirmation. Emergencies are flagged and passed to the on-call engineer with a summary.",
        "tools": ["Telephony", "Speech-to-text", "LLM", "Calendar API", "SMS"],
        "shows": "Booking end to end, with a clean handover for the calls that should never be automated.",
        "status": "Demo build, run on invented businesses",
        "href": "/demo",
    },
    {
        "slug": "whatsapp-booking",
        "name": "WhatsApp agent that fills the diary",
        "tag": "WhatsApp agent",
        "problem": "Enquiries arrive on WhatsApp at 9pm, sit unread until the morning, and half of them have booked elsewhere by then.",
        "built": "A WhatsApp agent that answers the common questions, offers real slots from the calendar, takes a deposit link where needed, confirms the booking and sends a reminder 24 hours before. Anything unusual is handed to a person with the conversation attached.",
        "tools": ["WhatsApp Business API", "LLM", "Calendar API", "Payments", "CRM"],
        "shows": "The same conversation logic as voice, on the channel customers already use.",
        "status": "Demo build, run on invented businesses",
        "href": "/services/whatsapp-ai-agents",
    },
    {
        "slug": "ops-automation",
        "name": "Enquiry to follow-up, without the spreadsheet",
        "tag": "Workflow automation",
        "problem": "Every enquiry is copied by hand from an inbox into a spreadsheet, then into the CRM, and the follow-up depends on someone remembering.",
        "built": "A workflow that reads each new enquiry, pulls out the name, contact, service and urgency, creates or updates the record, sends the right first reply, and schedules the day 3 and day 7 follow-ups. Exceptions land in a queue a person actually looks at.",
        "tools": ["n8n", "LLM", "CRM", "Email", "Sheets"],
        "shows": "The unglamorous plumbing that decides whether the front of the funnel works.",
        "status": "Demo build, run on invented businesses",
        "href": "/services/workflow-automation",
    },
]


def portfolio():
    trail = [("Home", "/"), ("Our work", "/portfolio")]
    cards = ""
    for i, b in enumerate(BUILDS):
        tools = "".join(f"<li>{esc(t)}</li>" for t in b["tools"])
        cards += f"""
<article class="case reveal d{i % 3}">
  <div class="case-top"><span class="chip">{esc(b['tag'])}</span><span class="case-status">{esc(b['status'])}</span></div>
  <h2>{esc(b['name'])}</h2>
  <h3>The problem</h3><p>{esc(b['problem'])}</p>
  <h3>What we built</h3><p>{esc(b['built'])}</p>
  <h3>Tools</h3><ul class="tools">{tools}</ul>
  <h3>What it shows</h3><p>{esc(b['shows'])}</p>
  <a class="more" href="{b['href']}">See it in action {icon('arrow')}</a>
</article>"""

    body = f"""
{page_head(trail, "Our work", "Three systems we have built and run, with the thinking behind each one. Every one here is our own demo build, and we say so.")}
<section class="tight"><div class="wrap">
  <div class="answer reveal">
    <h2>Why these are demo builds</h2>
    <p>We are early, and we would rather show you working systems than borrowed logos. Everything on this page runs on invented businesses and is labelled that way. When a client project goes live, it will appear here with the client's permission and their real numbers. Until then, no invented case studies and no stock testimonials.</p>
  </div>
</div></section>

<section><div class="wrap">
  <div class="sec-head reveal"><span class="kicker">Selected builds</span><h2>Problem, build, tools, what it shows</h2>
  <p>Written the way we would want to read it: what was broken, what we built, what we used and what it proves.</p></div>
  <div class="grid g1">{cards}</div>
</div></section>

<section class="band"><div class="wrap">
  <div class="sec-head reveal"><span class="kicker">How we work</span><h2>Small, tested, then live</h2></div>
  <div class="grid g3">
    {card("One job first", "We start with the single call or message type that costs you the most. Not a platform, not a transformation programme.", None, "check")}
    {card("Tested on your calls", "The script is corrected against real conversations from your business, with you, in the first week.", None, "mic", "a", delay=1)}
    {card("Handover by default", "Anything unusual goes to a person with a summary. The agent earns more autonomy as the transcripts show it deserves it.", None, "shield", "i", delay=2)}
  </div>
</div></section>
{cta_band("Want to see one of these running on your calls?", "A short call, and we will tell you which build fits, what it would cost and what it would not be able to do.")}
"""
    faqs = [
        ("Are these real client projects?",
         "No. They are our own demo builds, clearly labelled. We do not publish invented client results, logos or testimonials. Real client work goes here once a client agrees and the numbers are theirs."),
        ("Can I see the system working before I pay?",
         "Yes. The voice demo on the home page and the recorded demo run the same logic we would build for you. For a serious enquiry we will scope a version on your own call types before you commit."),
        ("Who owns the build?",
         "You do. The account, the phone number, the workflows and the prompts are handed over at the end, with a walkthrough so your team can run it."),
    ]
    body += faq_block(faqs)
    title = "Our work: AI voice and WhatsApp builds"
    desc = "Three systems Orvyan Tech has built and runs: a voice receptionist, a WhatsApp booking agent and an enquiry-to-follow-up workflow. Demo builds, labelled."
    schemas = [breadcrumbs(trail), faq_schema(faqs), {
        "@context": "https://schema.org", "@type": "CollectionPage",
        "name": "Our work", "url": SITE + "/portfolio",
        "description": "Demo builds of AI voice agents, WhatsApp agents and workflow automation.",
    }]
    write("/portfolio", head(title, desc, "/portfolio", schemas) + body + foot(), "0.9")


TRANSCRIPT = [
    ("Eric", "Thanks for calling Northside Plumbing, this is Eric. How can I help?"),
    ("Caller", "Hi, my kitchen sink is leaking badly."),
    ("Eric", "Sorry to hear that. Is water flowing right now?"),
    ("Caller", "Yes, it is pooling under the cabinet."),
    ("Eric", "I am flagging this as urgent. What is your name and address?"),
    ("Caller", "Sara Malik, 14 Elm Road."),
    ("Eric", "Booked. An engineer will call you within the hour. Confirmation is on its way."),
]


def demo():
    trail = [("Home", "/"), ("Demo", "/demo")]
    rows = "".join(
        f'<tr><th scope="row">{esc(who)}</th><td>{esc(text)}</td></tr>' for who, text in TRANSCRIPT
    )
    body = f"""
{page_head(trail, "Watch the demo", "A 32-second call from the moment it rings to the booking confirmation. Then try it yourself, live, in the browser.")}
<section class="tight"><div class="wrap">
  <div class="video-wrap reveal">
    <video class="demo-video" controls preload="metadata" playsinline poster="/assets/video/orvyan-demo-poster.jpg" width="1920" height="1080">
      <source src="/assets/video/orvyan-demo.mp4" type="video/mp4">
      <track kind="captions" src="/assets/video/orvyan-demo-en.vtt" srclang="en" label="English" default>
      Your browser cannot play this video. <a href="/assets/video/orvyan-demo.mp4">Download it instead</a>.
    </video>
    <p class="fine">Recorded from our own demo agent. The business is invented; the booking logic is the same one we build for clients.</p>
  </div>
</div></section>

<section><div class="wrap">
  <div class="answer reveal">
    <h2>What you are watching</h2>
    <p>An emergency call handled in one go: the agent works out that water is flowing, marks it urgent instead of treating it as a routine booking, captures the name and address, books the visit and sends the confirmation. It does not diagnose the leak and it does not guess at a price. Both of those go to a person.</p>
  </div>
</div></section>

<section class="band"><div class="wrap">
  <div class="sec-head reveal"><span class="kicker">Try it yourself</span><h2>The live demo is on the home page</h2>
  <p>Pick a business type, press start and speak, or type if you would rather. It runs in your browser, nothing you say is stored, and calls stop after two minutes.</p></div>
  <div class="pills reveal"><a href="/#demo">Open the live demo</a><a href="/assets/video/orvyan-demo.mp4">Download the video</a><a href="/portfolio">See the builds behind it</a></div>
</div></section>

<section><div class="wrap">
  <div class="sec-head reveal"><span class="kicker">Transcript</span><h2>The call, in full</h2>
  <p>Short on time, or cannot play audio where you are? This is the whole conversation.</p></div>
  <div class="table-wrap reveal"><table class="cmp">
    <caption class="sr-only">Transcript of the demo call</caption>
    <thead><tr><th scope="col">Speaker</th><th scope="col">Said</th></tr></thead>
    <tbody>{rows}</tbody>
  </table></div>
</div></section>
{cta_band("Want this on your own number?", "We can scope it on your call types first, so you hear it handling your calls before you commit to anything.")}
"""
    faqs = [
        ("Is the demo agent a real AI?", "Yes. When the site is configured with an API key it runs on a live model. Without one it falls back to a scripted version so the page still works. Either way it is our own build, not a recording."),
        ("Does it work on a phone line?", "The recorded demo shows a phone-style call. A live deployment connects to your existing number through a telephony provider, so callers dial the same number they always have."),
        ("What happens to what I say?", "Nothing is stored or sent to anyone in the browser demo. In a client deployment, call recordings and transcripts are configured to your requirements and retention rules."),
    ]
    body += faq_block(faqs)
    video_schema = {
        "@context": "https://schema.org", "@type": "VideoObject",
        "name": "Orvyan Tech AI voice agent demo: an emergency call booked end to end",
        "description": "A 32-second demo of an AI voice agent handling an urgent plumbing call: flags the emergency, captures the address, books the visit and confirms it.",
        "thumbnailUrl": SITE + "/assets/video/orvyan-demo-poster.jpg",
        "uploadDate": "2026-12-01",
        "duration": "PT32S",
        "contentUrl": SITE + "/assets/video/orvyan-demo.mp4",
        "embedUrl": SITE + "/demo",
        "inLanguage": "en",
        "publisher": {"@type": "Organization", "name": "Orvyan Tech", "logo": {"@type": "ImageObject", "url": SITE + "/logo.png"}},
    }
    title = "Watch the demo: AI voice agent books a call"
    desc = "A 32-second demo of our AI voice agent handling an urgent call: flags it, captures the address, books the visit. Transcript and live demo inside."
    schemas = [breadcrumbs(trail), faq_schema(faqs), video_schema]
    write("/demo", head(title, desc, "/demo", schemas) + body + foot(), "0.9")


def build():
    portfolio()
    demo()
