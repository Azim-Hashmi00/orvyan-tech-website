from core import *

INDUSTRIES = [
    ("Home services", "bolt", "Plumbing, HVAC, electrical, roofing, locksmiths, pest control and cleaning. Book the visit, capture the address, flag the emergency.", "book the visit, capture the address, flag emergencies"),
    ("Clinics and practices", "users", "Medical, physio, chiropractic, veterinary and specialist practices. Book and move appointments, note the reason, pass urgent cases to a person.", "book appointments, note the reason, hand urgent cases over"),
    ("Salons, spas and studios", "spark", "Hair, beauty, nails, massage and fitness studios. Fill the diary, take deposits, cut no-shows with reminders.", "fill the diary, take deposits, cut no-shows"),
    ("Professional firms", "shield", "Law, accounting, bookkeeping, consulting and insurance brokers. Qualify the enquiry, book the consultation, log the details.", "qualify the enquiry, book the consultation, log details"),
    ("Trades and contractors", "bolt", "Builders, electricians, landscapers and installers. Capture the job, schedule the quote, chase the follow-up.", "capture the job, schedule the quote, chase follow-up"),
    ("Real estate agents", "building", "Sales, lettings and buyer agents. Book viewings, capture criteria, route the caller to the right negotiator.", "book viewings, capture criteria, route the call"),
    ("Restaurants and takeaways", "chat", "Reservations, large parties and the usual questions, answered without the phone ringing through service.", "take bookings, answer the usual questions"),
    ("Automotive", "bolt", "Garages, tyre shops, body shops and dealerships. Service bookings, parts enquiries and collection reminders.", "book the service, capture the vehicle, send reminders"),
    ("Education and tutoring", "spark", "Tutoring centres, driving schools, nurseries and course providers. Enrolments, trial lessons and term questions.", "book trials, capture the course, answer questions"),
    ("Gyms and studios", "users", "Memberships, class bookings, cancellations and freeze requests, without a queue at the desk.", "take class bookings, handle freezes"),
    ("E-commerce and retail", "chat", "Order status, returns and delivery questions over WhatsApp, with the exceptions handed to a person.", "answer order questions, take returns, escalate"),
    ("Recruitment agencies", "shield", "Candidate screening, interview scheduling and client intake, with notes written into your system.", "screen candidates, book interviews, log notes"),
    ("Travel and hospitality", "spark", "Bookings, changes, itinerary questions and after-hours enquiries for agencies and small hotels.", "take bookings, handle changes, answer questions"),
    ("Logistics and couriers", "bolt", "Delivery windows, failed deliveries, collection requests and proof-of-delivery questions.", "answer delivery questions, rebook, flag exceptions"),
    ("Manufacturing and B2B", "shield", "Quote requests, order updates, supplier questions and stock enquiries, routed to the right desk.", "capture quote requests, route by product"),
    ("Charities and public services", "users", "Enquiries, volunteer sign-ups, donation questions and appointment lines, with a clear handover.", "answer enquiries, capture sign-ups, hand over"),
]


def build():
    trail = [("Home", "/"), ("Industries", "/industries")]
    cards = "".join(
        card(name, text, None, ico, "a" if i % 3 == 1 else ("i" if i % 3 == 2 else ""), delay=i % 4)
        for i, (name, ico, text, _) in enumerate(INDUSTRIES)
    )
    rows = "".join(f'<tr><th scope="row">{esc(n)}</th><td>{esc(job)}</td></tr>' for n, _, _, job in INDUSTRIES)

    body = f"""
{page_head(trail, "Industries", "Any business that lives on the phone is a fit. The build adapts to your calls; the engine stays the same.")}
<section class="tight"><div class="wrap">
  <div class="answer reveal">
    <h2>Which industries does Orvyan Tech build for?</h2>
    <p>Any business where a missed call, an unanswered message or a slow follow-up costs money. We do not specialise in one vertical. The same engine answers calls, books appointments, captures enquiries and hands over to a person, and the script, calendar and rules are built around how your business already runs.</p>
  </div>
</div></section>

<section><div class="wrap">
  <div class="sec-head reveal"><span class="kicker">Where it fits</span><h2>If someone has to pick up, the build adapts</h2>
  <p>We start from the calls you actually get, not from an industry template. Below is what the work looks like in each kind of business. If yours is not listed, the same approach applies.</p></div>
  <div class="grid g3">{cards}</div>
</div></section>

<section class="band"><div class="wrap">
  <div class="sec-head reveal"><span class="kicker">The common thread</span><h2>Different trades, the same four jobs</h2>
  <p>Whatever the business, the agent is doing one of four things on every call.</p></div>
  <div class="grid g2">
    <div class="card reveal"><div class="ico">{icon('phone')}</div><h3>Answer and qualify</h3><p>Pick up on the first ring, find out what the caller needs, and work out whether it is a booking, a question, an emergency or a job for a person.</p></div>
    <div class="card reveal d1"><div class="ico a">{icon('calendar')}</div><h3>Book or capture</h3><p>Book into the real calendar, take the details, or log the enquiry so nobody has to ask the same questions twice.</p></div>
    <div class="card reveal d2"><div class="ico i">{icon('bolt')}</div><h3>Pass on the exceptions</h3><p>Urgent, upset or unusual calls go to a person with a summary, so the caller never has to start again.</p></div>
    <div class="card reveal d3"><div class="ico">{icon('check')}</div><h3>Follow up</h3><p>Confirmations, reminders, review requests and rebooking, sent over WhatsApp or SMS without anyone having to remember.</p></div>
  </div>
</div></section>

<section><div class="wrap">
  <div class="sec-head reveal"><span class="kicker">At a glance</span><h2>What the agent handles, by industry</h2>
  <p>One line each. Every one of these is a script we build and test before it goes live.</p></div>
  <div class="table-wrap reveal"><table class="cmp">
    <caption class="sr-only">What the agent handles, by industry</caption>
    <thead><tr><th scope="col">Industry</th><th scope="col">What the agent handles</th></tr></thead>
    <tbody>{rows}</tbody>
  </table></div>
</div></section>

<section class="band"><div class="wrap">
  <div class="sec-head reveal"><span class="kicker">Next</span><h2>Pick the job, not the industry</h2>
  <p>Most projects start with one job: stop missing calls, take bookings without the phone, or automate the follow-up. These pages go into each one.</p></div>
  <div class="pills reveal">
    <a href="/use-cases/missed-calls">Missed calls</a><a href="/use-cases/appointment-booking">Appointment booking</a>
    <a href="/services/ai-voice-agents">AI voice agents</a><a href="/services/ai-receptionist">AI receptionist</a>
    <a href="/services/whatsapp-ai-agents">WhatsApp agents</a><a href="/services/workflow-automation">Workflow automation</a>
    <a href="/portfolio">Our work</a><a href="/demo">Watch the demo</a>
  </div>
</div></section>
{cta_band("Tell us what your phone is like.", "A short call is enough for us to tell you which calls to automate first, and which to leave with a person.")}
"""
    faqs = [
        ("Do you only work with certain industries?",
         "No. We build for any business where a missed call costs money. The script, calendar and handover rules are written around your calls, so the same engine fits a plumber, a salon, a law firm or a clinic."),
        ("What if my business is unusual?",
         "That is usually fine. Start with the calls you get most often and the ones you lose most often. If a call type needs a person every time, the agent routes it instead of trying to handle it."),
        ("Do you know my industry well enough?",
         "We start by learning the call types, edge cases and commercial rules that matter in your business. Then we test the agent against real scenarios and tune it until it gives a useful, predictable result."),
    ]
    body += faq_block(faqs)
    title = "Industries: AI voice agents for any business"
    desc = "AI voice agents, WhatsApp agents and workflow automation for home services, clinics, salons, firms and trades. The build adapts; the engine does not."
    html = head(title, desc, "/industries", [breadcrumbs(trail), faq_schema(faqs)]) + body + foot()
    write("/industries", html, "0.8")
