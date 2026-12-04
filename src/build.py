"""Build the Bridgepoint Contracting static site.

Usage: python3 build.py            -> writes ../site/ (deployable site)
       python3 build.py --preview  -> writes ../preview/ (Claude Artifact preview;
                                      index.html has no document wrapper)

Edit the FACTS dict and the page bodies below, then rebuild.
Anything wrapped in ph("...") renders as a highlighted placeholder that still
needs real information from Christian.
"""
import pathlib
import sys

PREVIEW = "--preview" in sys.argv
HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE.parent / ("preview" if PREVIEW else "site")
OUT.mkdir(exist_ok=True)


def ph(text):
    return f'<span class="ph">[{text}]</span>'


FACTS = {
    "legal": "Bridgepoint Contracting LLC",
    "uei": "DYKYP1L8X4M5",
    "cage": "21FB2",
    "sam": "Active, all awards",
    "sam_exp": "Jun 5, 2027",
    "location": "Highland, UT",
    "domain": "bridgepointcontracting.com",
    "primary_naics": "541614",
    "setaside": "None currently",
    "email": '<a href="mailto:christian@bridgepointcontracting.com">christian@bridgepointcontracting.com</a>',
    "phone": '<a href="tel:+18014042161">(801) 404-2161</a>',
    "founder": "Christian Smith",
}

NAV = [
    ("index.html", "Home"),
    ("about.html", "Company"),
    ("leadership.html", "Founder"),
    ("capabilities.html", "Capabilities"),
    ("experience.html", "Experience"),
    ("contracting.html", "Contracting Info"),
    ("contact.html", "Contact"),
]

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500'
         '&family=IBM+Plex+Sans+Condensed:wght@400;600;700&family=IBM+Plex+Sans:wght@400;600&display=swap">')


def wordmark():
    return '<a class="wordmark" href="index.html" aria-label="Bridgepoint Contracting home"><b>BRIDGEPOINT</b><span>CONTRACTING</span></a>'


def header(current):
    items = "".join(
        f'<li><a href="{href}"{" aria-current=\"page\"" if href == current else ""}>{label}</a></li>'
        for href, label in NAV[1:])
    panel = "".join(
        f'<a href="{href}"{" aria-current=\"page\"" if href == current else ""}>{label}</a>' for href, label in NAV)
    return f"""<a class="skip" href="#main">Skip to content</a>
<header class="site-header"><div class="wrap">
  {wordmark()}
  <nav class="nav" aria-label="Main"><ul>{items}</ul>
    <a class="btn" href="capability-statement.html">Capability Statement</a></nav>
  <details class="menu"><summary>Menu</summary><div class="menu-panel">{panel}
    <a class="btn" href="capability-statement.html">Capability Statement</a></div></details>
</div></header>"""


def footer():
    f = FACTS
    return f"""<footer class="site-footer"><div class="wrap">
  <div class="footer-grid">
    <div class="stack">{wordmark()}
      <p style="color:var(--band-soft)">Engineering, fabrication, facilities, and logistics support for federal programs.</p></div>
    <div><h2>Registration</h2><div class="facts">
      <span>UEI {f['uei']}</span><span>CAGE {f['cage']}</span>
      <span>SAM.gov: {f['sam']}</span><span>Primary NAICS: {f['primary_naics']}</span></div></div>
    <div><h2>Contact</h2><ul>
      <li>{f['location']}</li><li>{f['email']}</li><li>{f['phone']}</li>
      <li><a href="contact.html">Send a message</a></li></ul></div>
    <div><h2>Company</h2><ul>
      <li><a href="capability-statement.html">Capability Statement</a></li>
      <li><a href="teaming.html">Teaming &amp; Partners</a></li>
      <li><a href="https://sam.gov/" rel="noopener">Verify us on SAM.gov</a></li>
      <li><a href="privacy.html">Privacy Policy</a></li>
      <li><a href="accessibility.html">Accessibility</a></li></ul></div>
  </div>
  <div class="fine"><span>&copy; 2026 {f['legal']}. All rights reserved.</span><span>{f['domain']}</span></div>
</div></footer>"""


def cta_band():
    return """<section class="cta-band"><div class="wrap">
  <div class="stack" style="gap:.3rem"><h2 style="font-size:var(--step-2)">Doing market research or building a team?</h2>
  <p class="muted">Get the one-page capability statement, or reach Bridgepoint directly.</p></div>
  <div class="actions"><a class="btn" href="capability-statement.html">Capability Statement</a>
  <a class="btn btn-ghost" href="contact.html">Contact</a></div></div></section>"""


def page_head(eyebrow, title, lede):
    return f"""<section class="page-head"><div class="wrap">
  <span class="eyebrow">{eyebrow}</span><h1>{title}</h1><p class="lede">{lede}</p></div></section>"""


def titleblock(extra_class=""):
    f = FACTS
    return f"""<dl class="titleblock {extra_class}">
  <div class="wide"><dt>Entity</dt><dd>{f['legal']}</dd></div>
  <div><dt>UEI</dt><dd>{f['uei']}</dd></div>
  <div><dt>CAGE</dt><dd>{f['cage']}</dd></div>
  <div><dt>SAM.gov</dt><dd>{f['sam']}</dd></div>
  <div><dt>Primary NAICS</dt><dd>{f['primary_naics']}</dd></div>
  <div><dt>Location</dt><dd>{f['location']}</dd></div>
  <div><dt>Set-aside</dt><dd>{f['setaside']}</dd></div>
</dl>"""


# Registered NAICS codes from SAM.gov (all show Bridgepoint as small). 541614 is primary.
NAICS = [
    ("541614", "Process, Physical Distribution, and Logistics Consulting Services", True),
    ("541330", "Engineering Services", False),
    ("332710", "Machine Shops", False),
    ("236220", "Commercial and Institutional Building Construction", False),
    ("561210", "Facilities Support Services", False),
    ("541611", "Administrative Management and General Management Consulting Services", False),
    ("541690", "Other Scientific and Technical Consulting Services", False),
]

# Capability areas built from the registered codes: (name, codes, description, typical services)
CAPS = [
    ("Process and logistics consulting", ["541614"],
     "Improving how material, parts, and work move through a production or supply operation.",
     ["Process mapping and improvement", "Material flow and plant layout", "Inventory and distribution planning", "Supply chain and sourcing support"]),
    ("Engineering services", ["541330"],
     "Mechanical and manufacturing engineering, from design through production support.",
     ["Mechanical design and drawing packages", "Design for manufacturing and assembly", "Tooling and fixture design", "Engineering change and BOM management"]),
    ("Machining and fabrication", ["332710"],
     "Machined and fabricated parts delivered to print, from prototype to small production runs.",
     ["Machined components to drawing", "Prototype and replacement parts", "Supplier coordination and inspection", "First article support"]),
    ("Construction and facilities support", ["236220", "561210"],
     "Facility projects and ongoing support services for government buildings and sites.",
     ["Commercial and institutional building projects", "Facility maintenance and support services", "Small installs and improvements", "Subcontractor coordination"]),
    ("Management and technical consulting", ["541611", "541690"],
     "Practical advice on operations, programs, and technical questions from an engineer's point of view.",
     ["Operations and program assessments", "Technical evaluations and recommendations", "Procedures and work instructions", "Cost and schedule improvement"]),
]


# What the founder brings to each capability area (no employers, dates, or credentials).
EXP = {
    "Process and logistics consulting": "Experience on manufacturing floors working out how parts, material, and paperwork flow from receiving to shipping, and where that flow stalls.",
    "Engineering services": "Mechanical and manufacturing engineering across product design, drawing packages, bills of materials, and engineering change control.",
    "Machining and fabrication": "Hands-on work with machined and fabricated metal parts, plus shop experience in woodworking and cabinetry, and the supplier network to get parts built to print.",
    "Construction and facilities support": "Practical building and install work, from shelving and fixtures to small metal and hardware installs, managed with an engineer's attention to spec.",
    "Management and technical consulting": "Building practical tools for product data, BOM management, sourcing, and product configuration, and helping teams adopt better processes.",
}


def codes_label(codes):
    return " · ".join(codes)


def cap_cards(link=True):
    out = []
    for i, (name, codes, desc, _) in enumerate(CAPS, 1):
        more = f'<a class="more" href="capabilities.html#cap-{i}">See details</a>' if link else ""
        out.append(f"""<article class="card"><span class="code">NAICS {codes_label(codes)}</span>
  <h3>{name}</h3><p class="muted">{desc}</p>{more}</article>""")
    return "".join(out)


PAGES = {}

PAGES["index.html"] = ("Bridgepoint Contracting", "Home", f"""
<section class="hero"><div class="wrap">
  <div class="stack-lg">
    <span class="eyebrow">Federal engineering, fabrication &amp; facilities support</span>
    <h1>Engineering know-how for the work government programs need done.</h1>
    <p class="lede">Bridgepoint Contracting brings hands-on mechanical and manufacturing engineering experience to logistics, fabrication, and facilities work for federal agencies, military installations, and prime contractors. From an engineering study to a delivered part or a finished install, one accountable small business handles it.</p>
    <div class="actions"><a class="btn" href="capability-statement.html">Capability Statement</a>
      <a class="btn btn-ghost" href="contact.html">Contact us</a></div>
  </div>
  {titleblock()}
</div></section>

<section class="section"><div class="wrap stack-lg">
  <div class="stack"><span class="eyebrow">Capabilities</span><h2>What we do</h2>
  <p class="muted">Each capability maps to a NAICS code Bridgepoint is registered under in SAM.gov.</p></div>
  <div class="grid">{cap_cards()}</div>
</div></section>

<section class="section"><div class="wrap split">
  <img class="founder-photo" src="images/christian-smith.webp" alt="Christian Smith, founder and principal engineer of Bridgepoint Contracting" width="1254" height="1254">
  <div class="stack">
    <span class="eyebrow">Founder-led</span><h2>Work done by the engineer you talk to</h2>
    <p>Bridgepoint is led by {FACTS['founder']}, a mechanical and manufacturing engineer. When you contract with Bridgepoint, the person who scopes the work is the person who does it.</p>
    <p>Christian has spent his career designing products, structuring bills of materials, and improving how things get built. He started Bridgepoint to bring that practical, shop-floor engineering to government buyers who need work done right the first time.</p>
    <p><a href="leadership.html">Read the founder's background</a></p>
  </div>
</div></section>

<section class="section"><div class="wrap stack-lg">
  <div class="stack"><span class="eyebrow">Why Bridgepoint</span><h2>What contracting officers and primes get</h2></div>
  <div class="grid">
    <article class="card"><h3>Registered and ready</h3><p class="muted">Active in SAM.gov for all awards, with UEI {FACTS['uei']} and CAGE {FACTS['cage']}.</p></article>
    <article class="card"><h3>Engineering depth</h3><p class="muted">Practical mechanical and manufacturing experience applied directly to program needs.</p></article>
    <article class="card"><h3>Small and responsive</h3><p class="muted">One accountable point of contact, quick turnaround on sources sought and RFQs.</p></article>
  </div>
</div></section>
{cta_band()}
""")

PAGES["about.html"] = ("Company | Bridgepoint Contracting", "Company", page_head(
    "Company", "About Bridgepoint Contracting",
    "A small business built to work exclusively with the federal government, grounded in real engineering and manufacturing experience.") + f"""
<section class="section"><div class="wrap grid-2">
  <div class="stack"><h2>Mission</h2>
    <p>Bridgepoint Contracting connects government programs with the practical engineering skill it takes to design, build, and support physical products. Government buyers often need a partner who understands both the drawing and the shop floor. Bridgepoint was founded to be that partner.</p>
    <h3 style="margin-top:1rem">Why "Bridgepoint"</h3>
    <p>A bridge point is where two structures meet and carry load together. Bridgepoint sits where engineering meets fabrication and field work, so a requirement on paper turns into something delivered and installed.</p></div>
  <div class="stack"><h2>Company data</h2>{titleblock()}
    <p class="muted">Legal name {FACTS['legal']}. No DBA. Based in Highland, Utah.</p></div>
</div></section>
<section class="section"><div class="wrap stack-lg">
  <h2>How we work</h2>
  <div class="grid">
    <article class="card"><h3>Engineering first</h3><p class="muted">Recommendations come from how parts are actually designed, made, and inspected.</p></article>
    <article class="card"><h3>Compliance built in</h3><p class="muted">Documentation, revision control, and traceability are part of the deliverable, not an afterthought.</p></article>
    <article class="card"><h3>Clear communication</h3><p class="muted">Plain status updates and early warning on risks to cost or schedule.</p></article>
  </div>
</div></section>
{cta_band()}""")

PAGES["leadership.html"] = ("Founder | Bridgepoint Contracting", "Founder", page_head(
    "Founder", FACTS["founder"],
    "Founder and principal engineer, Bridgepoint Contracting.") + f"""
<section class="section"><div class="wrap split">
  <div class="stack"><img class="founder-photo" src="images/christian-smith.webp" alt="Christian Smith, founder and principal engineer of Bridgepoint Contracting" width="1254" height="1254">
    <dl class="titleblock"><div class="wide"><dt>Discipline</dt><dd>Mechanical &amp; manufacturing engineering</dd></div>
      <div><dt>Focus</dt><dd>Design, BOMs, process</dd></div><div><dt>Based in</dt><dd>Highland, UT</dd></div></dl></div>
  <div class="stack-lg">
    <div class="stack"><h2>Background</h2>
      <p>{FACTS['founder']} is a mechanical and manufacturing engineer who works where design meets production. His experience covers product design and drawing packages, bill of materials structure, engineering change control, and the shop-floor processes that turn a design into a finished part.</p>
      <p>He also builds practical software tools around product data, including product lifecycle and BOM management, sourcing, and product configuration, and does hands-on making, including metal parts, woodworking, and cabinetry. He founded Bridgepoint Contracting to put that combination of engineering judgment and practical build experience to work for government programs.</p></div>
    <div class="stack"><h2>How this background serves your program</h2>
      <div class="table-wrap"><table><thead><tr><th>Capability</th><th>NAICS</th><th>Relevant experience</th></tr></thead><tbody>
        {''.join(f'<tr><td>{n}</td><td class="num">{codes_label(c)}</td><td>{EXP[n]}</td></tr>' for n, c, _, _ in CAPS)}
      </tbody></table></div></div>
  </div>
</div></section>
{cta_band()}""")

cap_sections = "".join(f"""
<section class="section" id="cap-{i}"><div class="wrap grid-2">
  <div class="stack"><span class="eyebrow">NAICS {codes_label(c)}</span><h2>{n}</h2><p>{d}</p>
    <p class="muted">Founder experience: {EXP[n]}</p></div>
  <div class="card"><h3>Typical services</h3><ul class="list">{''.join(f'<li>{s}</li>' for s in svc)}</ul></div>
</div></section>""" for i, (n, c, d, svc) in enumerate(CAPS, 1))

PAGES["capabilities.html"] = ("Capabilities | Bridgepoint Contracting", "Capabilities", page_head(
    "Capabilities", "Capabilities",
    "Five capability areas, built on the seven NAICS codes Bridgepoint is registered under in SAM.gov.") + f"""
<section class="section"><div class="wrap stack-lg"><div class="grid">{cap_cards(link=False)}</div></div></section>
{cap_sections}
<section class="section" id="codes"><div class="wrap stack-lg">
  <div class="stack"><span class="eyebrow">Codes</span><h2>NAICS codes</h2>
  <p class="muted">As registered in SAM.gov. Bridgepoint is a small business under every code listed.</p></div>
  <div class="table-wrap"><table><thead><tr><th>NAICS</th><th>Title</th><th>Small</th><th>Primary</th></tr></thead><tbody>
    {''.join(f'<tr><td class="num">{code}</td><td>{title}</td><td>Yes</td><td>{"Primary" if prim else ""}</td></tr>' for code, title, prim in NAICS)}
  </tbody></table></div>
</div></section>
{cta_band()}""")

PAGES["experience.html"] = ("Experience | Bridgepoint Contracting", "Experience", page_head(
    "Experience", "Relevant experience",
    "Bridgepoint is a new firm. The work below is the founder's individual engineering experience before Bridgepoint, shown so evaluators can judge the capability behind the company.") + f"""
<section class="section"><div class="wrap stack-lg">
  <p class="muted" style="max-width:65ch">This experience belongs to {FACTS['founder']} as an individual, not to Bridgepoint Contracting LLC. Company past performance will be listed here as contracts are completed.</p>
  <div class="grid-2">
    {''.join(f"""<article class="card"><span class="code">NAICS {codes_label(c)}</span><h3>{n}</h3>
      <p>{EXP[n]}</p>
      <ul class="list">{''.join(f'<li>{x}</li>' for x in svc[:3])}</ul></article>""" for n, c, _, svc in CAPS)}
  </div>
</div></section>
{cta_band()}""")

PAGES["contracting.html"] = ("Contracting Info | Bridgepoint Contracting", "Contracting Info", page_head(
    "Contracting info", "Contracting information",
    "Registration details for contracting officers, small business specialists, and prime contractors.") + f"""
<section class="section"><div class="wrap grid-2">
  <div class="stack"><h2>Registration</h2>
    <div class="table-wrap"><table><tbody>
      <tr><th>Legal name</th><td>{FACTS['legal']}</td></tr>
      <tr><th>UEI</th><td class="num">{FACTS['uei']}</td></tr>
      <tr><th>CAGE</th><td class="num">{FACTS['cage']}</td></tr>
      <tr><th>SAM.gov status</th><td>{FACTS['sam']}, through {FACTS['sam_exp']}</td></tr>
      <tr><th>Location</th><td>{FACTS['location']}</td></tr>
      <tr><th>Primary NAICS</th><td>{FACTS['primary_naics']}</td></tr>
      <tr><th>All NAICS</th><td><a href="capabilities.html#codes">See the codes table</a></td></tr>
    </tbody></table></div></div>
  <div class="stack"><h2>Socioeconomic status</h2>
    <p>Bridgepoint is a small business under all seven of its registered NAICS codes. It does not currently hold a socioeconomic set-aside certification such as 8(a), WOSB, HUBZone, or SDVOSB.</p>
    <h2 style="margin-top:1rem">Contract vehicles</h2>
    <p>None at this time. Bridgepoint can be awarded open-market contracts, purchase orders, and subcontracts.</p>
    <h2 style="margin-top:1rem">Payment</h2>
    <p>Contact Bridgepoint about payment by government purchase card for micro-purchases.</p>
    <h2 style="margin-top:1rem">Points of contact</h2>
    <p>Contracts and technical: {FACTS['founder']}<br>{FACTS['email']} · {FACTS['phone']}</p></div>
</div></section>
{cta_band()}""")

PAGES["teaming.html"] = ("Teaming | Bridgepoint Contracting", "Teaming", page_head(
    "Teaming & partners", "Teaming with Bridgepoint",
    "For prime contractors that need engineering and manufacturing depth on a federal pursuit or program.") + f"""
<section class="section"><div class="wrap grid-2">
  <div class="stack"><h2>What Bridgepoint brings to a team</h2>
    <ul class="list"><li>Mechanical and manufacturing engineering capacity on short notice</li>
      <li>Active SAM.gov registration (UEI {FACTS['uei']}, CAGE {FACTS['cage']})</li>
      <li>A founder who writes and performs the technical work</li>
      <li>Sourcing support for parts, materials, and industrial supplies</li></ul></div>
  <div class="stack"><h2>Start a conversation</h2>
    <p>Send the opportunity name, agency, and the scope you need covered. Bridgepoint will reply with fit and availability.</p>
    <div class="actions"><a class="btn" href="contact.html">Send a teaming inquiry</a></div></div>
</div></section>
{cta_band()}""")

PAGES["capability-statement.html"] = ("Capability Statement | Bridgepoint Contracting", "Capability Statement", page_head(
    "Capability statement", "Capability statement",
    "The one-page summary agencies and primes ask for. A downloadable PDF version will be added here.") + f"""
<section class="section"><div class="wrap stack-lg">
  <p class="muted">Need a PDF copy for your files? Email {FACTS['email']} and one will be sent the same day.</p>
  <div class="grid-2">
    <div class="card"><h3>Core competencies</h3><ul class="list">{''.join(f'<li>{n}</li>' for n, _, _, _ in CAPS)}</ul></div>
    <div class="card"><h3>Differentiators</h3><ul class="list"><li>Founder-led engineering</li><li>Hands-on manufacturing experience</li><li>Fast, direct communication</li></ul></div>
    <div class="card"><h3>Relevant experience</h3><ul class="list"><li>Mechanical design, drawing packages, and BOM control</li><li>Manufacturing process and material-flow improvement</li><li>Hands-on fabrication, woodworking, and install work</li></ul></div>
    <div class="card"><h3>Company data</h3>{titleblock()}
      <p class="muted">NAICS: {', '.join(c for c, _, _ in NAICS)} (primary 541614)<br>{FACTS['email']} · {FACTS['phone']} · {FACTS['domain']}</p></div>
  </div>
</div></section>
{cta_band()}""")

PAGES["contact.html"] = ("Contact | Bridgepoint Contracting", "Contact", page_head(
    "Contact", "Contact Bridgepoint",
    "Questions about an RFI, RFQ, sources sought notice, or teaming opportunity. Expect a reply within one business day.") + f"""
<section class="section"><div class="wrap split">
  <div class="stack"><h2 style="font-size:var(--step-2)">Direct</h2>
    <dl class="titleblock"><div class="wide"><dt>Email</dt><dd>{FACTS['email']}</dd></div>
      <div class="wide"><dt>Phone</dt><dd>{FACTS['phone']}</dd></div>
      <div><dt>Location</dt><dd>{FACTS['location']}</dd></div><div><dt>Hours</dt><dd>Mon to Fri, 8 to 5 MT</dd></div></dl></div>
  <div class="card"><h3>What to include</h3>
    <ul class="list"><li>Your agency or company and your role</li>
      <li>The solicitation, notice, or opportunity number, if there is one</li>
      <li>The scope, quantities, place of performance, and due date</li>
      <li>The best way to reach you</li></ul>
    <p class="muted">Email {FACTS['email']} or call {FACTS['phone']}.</p></div>
</div></section>""")

PAGES["privacy.html"] = ("Privacy Policy | Bridgepoint Contracting", None, page_head(
    "Legal", "Privacy policy", "How this website handles information you send.") + f"""
<section class="section"><div class="wrap stack">
  <p>This site collects only what you choose to send through the contact form: your name, organization, email, phone, and message. Bridgepoint uses it to reply to you and does not sell or share it.</p>
  <p>This site does not use advertising or tracking cookies.</p>
  <p>Questions about this policy can go to {FACTS['email']}.</p>
</div></section>""")

PAGES["accessibility.html"] = ("Accessibility | Bridgepoint Contracting", None, page_head(
    "Legal", "Accessibility statement", "Bridgepoint aims for this site to be usable by everyone.") + f"""
<section class="section"><div class="wrap stack">
  <p>This site is built to meet the Web Content Accessibility Guidelines (WCAG) 2.1 Level AA, consistent with Section 508. It supports keyboard navigation, screen readers, and the light or dark setting of your device.</p>
  <p>If any part of the site is hard to use, contact {FACTS['email']} or {FACTS['phone']} and Bridgepoint will provide the information another way.</p>
</div></section>""")

PAGES["404.html"] = ("Page not found | Bridgepoint Contracting", None, page_head(
    "404", "Page not found", "That page does not exist. Try the home page or the capability statement.") + """
<section class="section"><div class="wrap actions"><a class="btn" href="index.html">Home</a>
<a class="btn btn-ghost" href="capability-statement.html">Capability Statement</a></div></section>""")


def render(name, title, body):
    current = name
    inner = f"{header(current)}\n<main id=\"main\">{body}</main>\n{footer()}"
    head = (f'<title>{title}</title>\n<meta name="claude:viewport-fit-sides" content="cover">\n'
            f'<meta name="description" content="Bridgepoint Contracting LLC: engineering, fabrication, facilities, and logistics support for federal programs. UEI {FACTS["uei"]}, CAGE {FACTS["cage"]}.">\n'
            f'{FONTS}\n<link rel="stylesheet" href="style.css">')
    if PREVIEW and name == "index.html":
        return f"{head}\n{inner}\n"
    return (f'<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
            f'<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n{head}\n</head>\n'
            f'<body>\n{inner}\n</body>\n</html>\n')


for name, (title, _label, body) in PAGES.items():
    (OUT / name).write_text(render(name, title, body))
(OUT / "style.css").write_text((HERE / "style.css").read_text())
print("wrote", len(PAGES), "pages to", OUT)


# Copy static image assets (founder photo, etc.) into the output site.
import shutil
IMAGES_SRC = HERE / "images"
if IMAGES_SRC.exists():
    for _img in IMAGES_SRC.rglob("*"):
        if _img.is_file():
            _dest = OUT / "images" / _img.relative_to(IMAGES_SRC)
            _dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(_img, _dest)
