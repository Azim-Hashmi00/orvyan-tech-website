import pathlib

# 1) footer: no vertical links, add work + demo
p = pathlib.Path("src/core.py")
s = p.read_text(encoding="utf-8")
s = s.replace(
    '      <div><h4>Industries</h4>\n        <a href="/industries/dental-clinics">Dental clinics</a>\n        <a href="/industries/property-management">Property management</a>\n        <a href="/use-cases/missed-calls">Missed calls</a>\n        <a href="/use-cases/appointment-booking">Appointment booking</a>\n      </div>',
    '      <div><h4>Industries</h4>\n        <a href="/industries">Industries we build for</a>\n        <a href="/use-cases/missed-calls">Missed calls</a>\n        <a href="/use-cases/appointment-booking">Appointment booking</a>\n      </div>',
)
s = s.replace(
    '      <div><h4>Company</h4>\n        <a href="/how-it-works">How it works</a>',
    '      <div><h4>Company</h4>\n        <a href="/portfolio">Our work</a>\n        <a href="/demo">Watch the demo</a>\n        <a href="/how-it-works">How it works</a>',
)
p.write_text(s, encoding="utf-8")
print("footer links updated:", "dental-clinics" not in s, "property-management" not in s)

# 2) nav: add Work
s = p.read_text(encoding="utf-8")
print([l for l in s.splitlines() if "NAV" in l][:6])
