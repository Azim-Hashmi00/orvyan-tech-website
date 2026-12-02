import pathlib

p = pathlib.Path("src/pages_home.py")
s = p.read_text(encoding="utf-8")

s = s.replace(
    "We build AI voice agents for dental clinics and property teams, plus the WhatsApp agents and workflows that keep the rest of the work moving. We set it up, connect it to your tools and stay on to run it.",
    "We build AI voice agents, WhatsApp agents and workflow automation for service businesses of any size. It answers, books, qualifies and follows up, connected to the tools you already use. We set it up and stay on to run it.",
)

s = s.replace(
    '<button type="button" data-sc="dental" aria-pressed="true">Dental clinic</button>\n      <button type="button" data-sc="prop" aria-pressed="false">Property management</button>',
    '<button type="button" data-sc="home" aria-pressed="true">Home services</button>\n      <button type="button" data-sc="salon" aria-pressed="false">Salon and spa</button>\n      <button type="button" data-sc="clinic" aria-pressed="false">Clinic front desk</button>',
)

i = s.index('<section class="band"><div class="wrap">')
j = s.index("<section><div class=\"wrap\">", i)
new_band = (
    '<section class="band"><div class="wrap">\n'
    '  <div class="sec-head reveal"><span class="kicker">Any business that lives on the phone</span>'
    "<h2>If a missed call costs you money, it fits</h2>\n"
    "  <p>The same build adapts to any trade where someone has to pick up: home services, clinics, salons, "
    "professional firms and trades. The script, the calendar and the handover rules change. The engine does not.</p></div>\n"
    '  <div class="grid g3">\n'
    '    {card("Home services", "Repairs, quotes and callouts: book the visit, capture the address, flag the emergencies.", "/industries", "bolt")}\n'
    '    {card("Clinics and practices", "Book, move and confirm appointments, note the reason for the visit, hand urgent cases to a person.", "/industries", "heart", "i", delay=1)}\n'
    '    {card("Salons, spas and studios", "Fill the diary, take deposits, cut no-shows with reminders and easy rebooking.", "/industries", "spark", "a", delay=2)}\n'
    "  </div>\n"
    '  <p class="center" style="margin-top:28px"><a class="cta ghost" href="/industries">See all the industries we build for {icon("arrow")}</a></p>\n'
    "</div></section>\n\n"
)
s = s[:i] + new_band + s[j:]
p.write_text(s, encoding="utf-8")
print("home: dental =", s.lower().count("dental"), "| property management =", s.lower().count("property management"))
