from core import *

CASES = [
    {
        "slug": "missed-calls",
        "title": "Missed calls: what they cost and how to stop them",
        "desc": "What a missed call really costs a service business, why voicemail does not fix it, and how an AI receptionist answers instead. Honest limits included.",
        "h1": "Every missed call is <span class=\"hl\">someone else's customer</span>",
        "lede": "A missed call is rarely a message waiting. It is usually a caller ringing the next business on the list. Here is what that costs, and what actually stops it.",
        "answer": ("How much does a missed call cost?",
                   "It costs whatever that caller was about to spend, plus the chance of them coming back. If a business misses calls during the working day and after hours, the loss compounds quietly: no complaint, no record, just fewer bookings than the phone traffic should produce. The fix is to answer every call, or to answer it in seconds with something that can book, not to add another voicemail box."),
        "body": """
<h2>Why voicemail does not solve it</h2>
<p>Voicemail assumes the caller wants to leave a message and wait. Most do not. They are standing in a kitchen with a leak, or between meetings, or comparing three quotes. The path of least resistance is to ring the next number, and that decision takes about four seconds.</p>
<p>The same is true of a callback promise. "We will ring you back" is only reassuring if the caller believes it, and after one unanswered call they usually do not.</p>

<h2>Where the calls actually go missing</h2>
<ul class="list">
  <li><b>While the team is with a customer.</b> One person, one phone, a queue of people in front of them. The call rings out.</li>
  <li><b>Outside opening hours.</b> Evenings, weekends, the lunch hour that never quite happens.</li>
  <li><b>During a rush.</b> Three calls at once, two answered, one gone.</li>
  <li><b>On a second number nobody watches.</b> The mobile in the van, the WhatsApp business line, the old landline still on the website.</li>
</ul>

<h2>What "answering everything" really requires</h2>
<p>There are three honest options, and they differ in cost and in how they feel to the caller.</p>
<ol class="list">
  <li><b>More people.</b> Effective, expensive, and hard to staff at 8pm on a Sunday.</li>
  <li><b>An answering service.</b> A person picks up, reads from a script, and passes a message on. Good for a friendly voice; limited if the caller wants a real slot in the diary.</li>
  <li><b>An AI receptionist.</b> Answers on the first ring, works out what the call is, books into the calendar, and hands the odd ones to a person with a summary. Cheaper per call than either of the above, and it never has a bad day.</li>
</ol>

<h2>What the agent should do with a call it cannot finish</h2>
<p>This is the part most demos skip. A call where the caller is upset, or the job is unusual, or the question needs a judgement should reach a person quickly, with the details already captured: name, number, what they wanted, what has been said. The caller should never have to start again. If a system cannot do that cleanly, it will annoy more people than it helps.</p>

<h2>How to tell whether it worked</h2>
<p>Track four things before and after: calls answered, calls that became a booking, time to first response on messages, and the number of callers who ring twice. If answered calls rise but bookings do not, the problem is not the phone. It is the booking rules, the availability, or the offer.</p>

<h2>What it will not fix</h2>
<p>An agent cannot create demand, cannot fix a price that is wrong for the market, and cannot rescue a business that never calls anyone back. It removes the missed call. What happens next is still your operation.</p>
""",
        "faqs": [
            ("Do I need a new phone number?", "No. A live deployment connects to the number you already advertise, through a telephony provider. Callers dial the same number and the agent answers when your team cannot."),
            ("What if the caller insists on a person?", "The agent hands over. If nobody is free, it takes the details and gives a realistic time for the callback rather than a vague promise."),
            ("Does it work after hours?", "Yes, and that is usually where the quickest return is. You set the hours, the emergency rules and who gets woken up."),
        ],
        "related": [("AI receptionist", "/services/ai-receptionist"), ("Appointment booking", "/use-cases/appointment-booking"), ("Watch the demo", "/demo")],
    },
    {
        "slug": "appointment-booking",
        "title": "Appointment booking without the phone tag",
        "desc": "How AI booking works: real availability, deposits, reminders and rescheduling, on the phone and on WhatsApp. What it handles and what still needs a person.",
        "h1": "Bookings that <span class=\"hl\">finish in one conversation</span>",
        "lede": "Most booking friction is not the booking. It is the three calls before it: is that slot free, can I move it, will anyone confirm. Here is how to remove that.",
        "answer": ("Can an AI agent book real appointments?",
                   "Yes, when it is connected to the calendar or booking system you already use. It reads real availability, offers two or three options, books the slot, sends the confirmation and can move or cancel it later. It cannot invent availability, so the connection matters more than the script."),
        "body": """
<h2>The three calls before the booking</h2>
<p>A booking that takes one conversation feels effortless. A booking that takes four feels like admin, and some of those callers give up in the middle. The usual pattern is: ask about availability, wait for a callback, confirm, then chase a reminder. Each step is a chance to lose the customer.</p>

<h2>What the agent does in one go</h2>
<ol class="list">
  <li>Reads real availability from your calendar or booking system.</li>
  <li>Offers two or three slots that actually exist, rather than a hopeful "sometime Thursday".</li>
  <li>Captures the details the booking needs: name, contact, what it is for, anything the team must know.</li>
  <li>Books it, then sends the confirmation by SMS or WhatsApp while the caller is still on the line.</li>
  <li>Schedules the reminder, and handles the reply if the customer needs to move it.</li>
</ol>

<h2>Deposits, cancellations and no-shows</h2>
<p>Where a business takes deposits, the agent can send a payment link and only hold the slot once it is paid. For cancellations, it can offer the freed slot to the waiting list instead of letting it rot. Reminders cut no-shows, but the honest version is that they cut them, not remove them.</p>

<h2>On WhatsApp as well as the phone</h2>
<p>The same booking logic works in a chat: the customer picks a slot from a short list, pays if needed, and gets the confirmation in the thread. Voice is better for urgent calls and older customers; WhatsApp is better for the quiet majority who would rather not ring at all.</p>

<h2>What still needs a person</h2>
<p>Complex jobs that need a site visit first, bookings that need a judgement about urgency, and customers who want to negotiate. The agent's job is to spot those and pass them on with the details, not to improvise.</p>

<h2>How to measure it</h2>
<p>Count bookings completed in one conversation, average time from first contact to confirmed slot, no-show rate, and how often a slot has to be moved twice. Those four numbers tell you whether the booking system is working far better than any demo does.</p>
""",
        "faqs": [
            ("Which calendars does it work with?", "Google Calendar, Outlook and most booking systems with an API. Where there is no API, we look at what can be synced safely before promising anything."),
            ("Can it take payments?", "Yes, by sending a payment link and holding the slot until it is paid. Card details are never taken over the phone by the agent."),
            ("What about double bookings?", "The agent writes to the same calendar your team uses, so a slot booked by a person is unavailable to the agent and the other way round."),
        ],
        "related": [("AI voice agents", "/services/ai-voice-agents"), ("WhatsApp agents", "/services/whatsapp-ai-agents"), ("Missed calls", "/use-cases/missed-calls")],
    },
]


def case_page(c):
    trail = [("Home", "/"), ("Use cases", c["h1"].replace('<span class="hl">', "").replace("</span>", "")), ]
    trail = [("Home", "/"), (c["title"].split(":")[0], "/use-cases/" + c["slug"])]
    rel = "".join(f'<a href="{h}">{n}</a>' for n, h in c["related"])
    body = f"""
{page_head(trail, c["h1"], c["lede"])}
<section class="tight"><div class="wrap">
  <div class="answer reveal"><h2>{esc(c["answer"][0])}</h2><p>{esc(c["answer"][1])}</p></div>
</div></section>
<section><div class="wrap"><div class="prose reveal">{c["body"]}</div></div></section>
{faq_block(c["faqs"])}
<section class="band"><div class="wrap"><div class="sec-head reveal"><span class="kicker">Keep reading</span><h2>Related</h2></div>
  <div class="pills reveal">{rel}</div></div></section>
{cta_band("Tell us how your bookings work today.", "We will tell you what can be automated, what should stay with a person, and what it would cost.")}
"""
    schemas = [breadcrumbs(trail), faq_schema(c["faqs"])]
    write("/use-cases/" + c["slug"], head(c["title"], c["desc"], "/use-cases/" + c["slug"], schemas) + body + foot(), "0.8")


def build():
    for c in CASES:
        case_page(c)
