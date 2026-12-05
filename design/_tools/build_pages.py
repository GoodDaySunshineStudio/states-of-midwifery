"""Writes index.html, florida.html, glossary.html from shared pieces.
The output is plain static HTML; this script is only a convenience for the mockup."""
import re, html, pathlib
D = pathlib.Path(__file__).resolve().parent.parent
ROOT = D.parent
import json
OUT = json.loads((D/"assets"/"states-outlines.json").read_text())
FINE = json.loads((D/"assets"/"states-outlines-fine.json").read_text())
TINY = {"RI","DE","CT"}

def quilt_block(cls="", stitch=True):
    """Ohio Star quilt block, drawn as fine lines (300 x 300 grid)."""
    pts = "M100 0L150 50L100 100ZM200 0L150 50L200 100ZM100 200L150 250L100 300ZM200 200L150 250L200 300ZM0 100L50 150L100 100ZM0 200L50 150L100 200ZM200 100L250 150L300 100ZM200 200L250 150L300 200Z"
    diag = "M100 0L200 100M200 0L100 100M100 200L200 300M200 200L100 300M0 100L100 200M0 200L100 100M200 100L300 200M200 200L300 100"
    corners = "".join(f"M{x} {y-22}L{x+22} {y}L{x} {y+22}L{x-22} {y}Z" for x,y in [(50,50),(250,50),(50,250),(250,250)])
    st = '<rect x="-14" y="-14" width="328" height="328" fill="none" stroke="currentColor" stroke-dasharray="5 6" opacity=".55" vector-effect="non-scaling-stroke"/>' if stitch else ""
    vb = "-20 -20 340 340" if stitch else "-2 -2 304 304"
    return (f'<svg class="{cls}" viewBox="{vb}" aria-hidden="true" focusable="false"><g fill="none" stroke="currentColor" stroke-width="1.1" vector-effect="non-scaling-stroke" stroke-linejoin="round">'
            f'<path d="{pts}" fill="currentColor" fill-opacity=".16" stroke="none"/>'
            f'<rect x="0" y="0" width="300" height="300" vector-effect="non-scaling-stroke"/>'
            f'<path d="M100 0V300M200 0V300M0 100H300M0 200H300" vector-effect="non-scaling-stroke"/>'
            f'<path d="{diag}" vector-effect="non-scaling-stroke"/>'
            f'<path d="M150 100L200 150L150 200L100 150Z" vector-effect="non-scaling-stroke"/>'
            f'<path d="M150 122L178 150L150 178L122 150Z" fill="currentColor" fill-opacity=".22" vector-effect="non-scaling-stroke"/>'
            f'<path d="{corners}" vector-effect="non-scaling-stroke"/>'
            f'</g><circle cx="150" cy="150" r="7" fill="currentColor"/>{st}</svg>')

def outline(name, cls="state-outline", fine=False):
    v = (FINE if fine else OUT)[name]
    ab = v["abbr"]
    if ab in TINY and not fine:
        return (f'<svg class="{cls} tiny" viewBox="0 0 100 100" aria-hidden="true" focusable="false"><path transform="translate(18 2) scale(.64)" d="{v["d"]}" vector-effect="non-scaling-stroke"/>'
                f'<text x="50" y="96" text-anchor="middle">{ab}</text></svg>')
    vb = "0 0 400 400" if fine else "0 0 100 100"
    return f'<svg class="{cls}" viewBox="{vb}" aria-hidden="true" focusable="false"><path d="{v["d"]}" vector-effect="non-scaling-stroke"/></svg>'


HEAD = '''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="icon" href="assets/brand/favicon.ico" sizes="16x16 32x32 48x48">
<link rel="icon" href="assets/brand/favicon-32.png" type="image/png" sizes="32x32">
<link rel="icon" href="assets/brand/favicon-16.png" type="image/png" sizes="16x16">
<link rel="icon" href="assets/brand/favicon-48.png" type="image/png" sizes="48x48">
<link rel="apple-touch-icon" href="assets/brand/apple-touch-icon.png">
<meta property="og:type" content="website">
<meta property="og:site_name" content="States of Midwifery">
<meta property="og:title" content="{ogtitle}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="https://statesofmidwifery.com/{url}">
<meta property="og:image" content="https://statesofmidwifery.com/assets/og/{ogimg}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{ogalt}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{ogtitle}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="https://statesofmidwifery.com/assets/og/{ogimg}">
<meta name="theme-color" content="#3E1D3A">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght,SOFT,WONK@0,9..144,300..700,0..100,0..1;1,9..144,300..700,0..100,0..1&family=Nunito+Sans:ital,opsz,wght@0,6..12,400..800;1,6..12,400..800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="styles.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="mock-flag">Design mockup · draft content, waiting for Maria’s okay</div>
'''
import sys; sys.path.insert(0, str(pathlib.Path(__file__).parent)); from brand import star_svg
from state_pages import (WRITTEN, footer_html, more_written, render_state,
                         og_meta_for, DESC, file_for, abbr_for)
LOGO = star_svg("logo-star")
HEADER = f'''<header class="site-header">
  <div class="wrap">
    <a class="brand" href="index.html">{LOGO}<span class="full">States of Midwifery</span></a>
    <nav class="nav" aria-label="Main">
      <a href="index.html#states">States</a>
      <a href="glossary.html">Glossary</a>
      <a class="hide-sm" href="index.html#about">About</a>
    </nav>
  </div>
</header>
'''
WAVE = '<svg class="wave" viewBox="0 0 1440 90" preserveAspectRatio="none" aria-hidden="true"><path d="M0 52 C240 8 480 92 720 56 C960 20 1200 84 1440 38 V90 H0Z" fill="currentColor"/></svg>'
DIVIDER = '<span class="qdiv-line"></span>' + star_svg("qdiv-star") + '<span class="qdiv-line"></span>'
LEAF_ICON = '<svg viewBox="0 0 26 26" aria-hidden="true"><rect x="3" y="3" width="20" height="20" fill="none" stroke="currentColor" stroke-width="1.3"/><path d="M13 3L23 13L13 23L3 13Z" fill="currentColor" fill-opacity=".18" stroke="currentColor" stroke-width="1.3" stroke-linejoin="round"/><circle cx="13" cy="13" r="2" fill="currentColor"/></svg>'
FOOTER = None  # built by footer_html() so every page lists all seven written states


OGMETA = {
  "index.html":    dict(url="", ogtitle="States of Midwifery: midwifery laws in every state", ogimg="og-default.png",
                        ogalt="Midwifery laws in every state, gathered in one place. A gold Ohio Star quilt block on plum."),
  "florida.html":  dict(url="florida.html", ogtitle="Florida midwifery laws · States of Midwifery", ogimg="og-FL.png",
                        ogalt="Florida: midwifery laws in plain words, with a gold outline of Florida."),
  "glossary.html": dict(url="glossary.html", ogtitle="Midwifery glossary · States of Midwifery", ogimg="og-default.png",
                        ogalt="Midwifery laws in every state, gathered in one place. A gold Ohio Star quilt block on plum."),
}
for _ab, _n, _fn, _sub in WRITTEN:
    if _fn not in OGMETA:
        OGMETA[_fn] = og_meta_for(_ab, _n, _fn)

def page(name, title, desc, body):
    (D/name).write_text(HEAD.format(title=title, desc=desc, **OGMETA[name]) + HEADER + body + footer_html())

# ---------- Glossary (verbatim from approved glossary.md) ----------
def slug(t):
    s = t.lower()
    s = re.sub(r"[^a-z0-9 \-]", "", s)
    return s.replace(" ", "-")
gl = (ROOT/"glossary.md").read_text()
entries = re.findall(r"^## (.+?)\n\n(.+?)(?=\n\n## |\Z)", gl, re.S | re.M)
G = {t: d.strip() for t, d in entries}
items = "\n".join(f'<article class="gl-item" id="{slug(t)}"><h2>{html.escape(t)}</h2><p>{html.escape(d)}</p></article>' for t, d in entries)
page("glossary.html", "Glossary · States of Midwifery", "Plain-English definitions of midwifery terms.", f'''
<section class="state-hero" style="padding-bottom:5rem">{quilt_block("hero-quilt")}
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a> / Glossary</nav>
    <span class="eyebrow">Plain-English definitions</span>
    <h1>Glossary</h1>
    <p class="law-title">Midwifery has a lot of titles and acronyms. Here is what each one means. <i>Educational only.</i></p>
  </div>{WAVE}
</section>
<main id="main" class="wrap" style="padding:1rem 0 4rem">
<div class="gl-list">
{items}
</div>
{more_written('')}
</main>
''')

def g(term, text=None):
    return f'<a class="g" href="glossary.html#{slug(term)}">{html.escape(text or term)}</a>'

# ---------- Home ----------
done = WRITTEN
all50 = "Alabama Alaska Arizona Arkansas California Colorado Connecticut Delaware Florida Georgia Hawaii Idaho Illinois Indiana Iowa Kansas Kentucky Louisiana Maine Maryland Massachusetts Michigan Minnesota Mississippi Missouri Montana Nebraska Nevada|New Hampshire|New Jersey|New Mexico|New York|North Carolina|North Dakota|Ohio Oklahoma Oregon Pennsylvania|Rhode Island|South Carolina|South Dakota|Tennessee Texas Utah Vermont Virginia Washington|West Virginia|Wisconsin Wyoming"
states = []
for chunk in all50.split("|"):
    parts = chunk.split(" ")
    # multi-word names are separated by | ; single words by spaces
    if chunk in ("New Hampshire","New Jersey","New Mexico","New York","North Carolina","North Dakota","Rhode Island","South Carolina","South Dakota","West Virginia"):
        states.append(chunk)
    else:
        states.extend(p for p in parts if p)
assert len(states) == 50, len(states)
donenames = {n for _, n, _, _ in done}
cards = []
for ab, n, fn, sub in done:
    cards.append(f'<a class="state-card" href="{fn}"><span class="badge">{outline(n)}</span><div><span class="abbr">{ab}</span><h3>{n}</h3><p>{sub}</p></div><span class="go">Read the {n} profile <span aria-hidden="true">→</span></span></a>')
pills = " ".join(f'<li>{s}</li>' for s in states if s not in donenames)

def ex(term):  # first sentence of an approved glossary entry
    return html.escape(re.split(r"(?<=\.)\s", G[term])[0])

home = f'''
<section class="hero" aria-labelledby="hero-title">{quilt_block("hero-quilt")}
  <div class="wrap">
    <span class="eyebrow">A state-by-state guide</span>
    <h1 id="hero-title">Midwifery laws in every state, <em>gathered in one place</em></h1>
    <p class="lede">Every state’s midwifery laws in plain words, with links to the official sources.</p>
    <div class="btns"><a class="btn btn-primary" href="#states">Find your state</a><a class="btn btn-ghost" href="glossary.html">Learn the terms</a></div>
  </div>{WAVE}
</section>
<main id="main">
<div class="wrap">
  <div class="pillars">
    <div class="pillar"><svg viewBox="0 0 46 46" aria-hidden="true"><circle cx="23" cy="23" r="22" fill="#F5E8D7"/><path d="M12 15c4-1.5 8-1.5 11 1v16c-3-2.5-7-2.5-11-1z" fill="#FBF4EA" stroke="#56294F" stroke-width="1.6" stroke-linejoin="round"/><path d="M34 15c-4-1.5-8-1.5-11 1v16c3-2.5 7-2.5 11-1z" fill="#E7B9A0" stroke="#56294F" stroke-width="1.6" stroke-linejoin="round"/></svg><h3>Licensing laws, in plain words</h3><p>Who licenses midwives in each state, the routes to a license, and where midwives can attend births.</p></div>
    <div class="pillar"><svg viewBox="0 0 46 46" aria-hidden="true"><circle cx="23" cy="23" r="22" fill="#E3E9DC"/><rect x="12" y="24" width="5" height="9" rx="2.5" fill="#8FA383"/><rect x="20.5" y="18" width="5" height="15" rx="2.5" fill="#B65A3C"/><rect x="29" y="13" width="5" height="20" rx="2.5" fill="#56294F"/></svg><h3>Birth numbers, with sources</h3><p>Total births and home births from CDC/NCHS final data, plus license counts, each with its source and period.</p></div>
    <div class="pillar"><svg viewBox="0 0 46 46" aria-hidden="true"><circle cx="23" cy="23" r="22" fill="#F6EBD3"/><circle cx="23" cy="23" r="10" fill="none" stroke="#56294F" stroke-width="1.6"/><path d="M23 15l3 8-3 8-3-8z" fill="#C99A45"/><circle cx="23" cy="23" r="1.8" fill="#56294F"/></svg><h3>Straight to official sources</h3><p>Every profile links to the state’s own laws and licensing boards, so you can check the details yourself.</p></div>
  </div>
</div>

<section id="states" aria-labelledby="states-title">
  <div class="wrap">
    <div class="section-head">
      <span class="eyebrow">The states</span>
      <h2 id="states-title">Choose a state</h2>
      <p>Each profile explains who licenses midwives, how to become one, home birth and birth centers, Medicaid, and the numbers.</p>
    </div>
    <div class="states-grid">{"".join(cards)}</div>
    <div class="coming">
      <h3>More states, coming soon</h3>
      <p>We’re writing each one carefully from official sources.</p>
      <ul class="quiet-list">{pills}</ul>
    </div>
  </div>
</section>

<section class="heritage" aria-labelledby="heritage-title">
  <svg class="quilt" aria-hidden="true" width="100%" height="100%"><defs><pattern id="quilt" width="64" height="64" patternUnits="userSpaceOnUse"><rect x="0.5" y="0.5" width="63" height="63" fill="none" stroke="currentColor"/><path d="M32 6L58 32L32 58L6 32Z" fill="none" stroke="currentColor"/><path d="M32 20L44 32L32 44L20 32Z" fill="currentColor"/><path d="M0 0L14 14M64 0L50 14M0 64L14 50M64 64L50 50" stroke="currentColor"/></pattern></defs><rect width="100%" height="100%" fill="url(#quilt)"/></svg>
  <div class="wrap" style="position:relative">
    <div>
      <span class="eyebrow">Our roots</span>
      <h2 id="heritage-title">Honoring the midwives <em>who came before</em></h2>
      <p>Midwifery in America has deep roots. We explain today’s laws with respect for everyone who carried this work, including the granny midwives who served their communities.</p>
    </div>
    <blockquote>{html.escape(G["Granny midwife"])}<footer>From our glossary · Granny midwife</footer></blockquote>
  </div>
</section>

<section aria-labelledby="gloss-title">
  <div class="wrap gloss">
    <div>
      <span class="eyebrow">The glossary</span>
      <h2 id="gloss-title">New to the words? Start here.</h2>
      <p>CNM, CPM, LM, direct-entry… Midwifery has a lot of titles. Our glossary explains {len(G)} of them in plain English, and every state page links to it, so you can tap any term to see what it means.</p>
      <div class="btns" style="margin-top:1.4rem"><a class="btn btn-primary" style="background:var(--plum-800);color:var(--cream)" href="glossary.html">Open the glossary</a></div>
    </div>
    <div class="terms">
      <a class="term" href="glossary.html#{slug("Direct-entry midwife")}"><b>Direct-entry midwife</b><span>{ex("Direct-entry midwife")}</span></a>
      <a class="term" href="glossary.html#{slug("Certified Nurse-Midwife (CNM)")}"><b>Certified Nurse-Midwife (CNM)</b><span>{ex("Certified Nurse-Midwife (CNM)")}</span></a>
      <a class="term" href="glossary.html#{slug("Certified Professional Midwife (CPM)")}"><b>Certified Professional Midwife (CPM)</b><span>{ex("Certified Professional Midwife (CPM)")}</span></a>
    </div>
  </div>
</section>
<div class="divider">{DIVIDER}</div>
</main>
'''
page("index.html", "States of Midwifery · Midwifery laws, state by state", "Midwifery licensing laws for every state, explained plainly, with birth numbers and official links.", home)

# ---------- Florida (text from completed-profiles-draft.md, Florida section) ----------
FS = "https://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&amp;URL="
secs = [("direct-entry","Direct-entry / Licensed Midwifery"),("cnm","Certified Nurse‑Midwives"),("homebirth","Home birth and birth centers"),
        ("pathways","Credential pathways recognized"),("moving","Moving from another state"),("medicaid","Medicaid"),
        ("numbers","The numbers"),("about-numbers","About these numbers"),("links","Official links"),("directory","Directory note")]
toc = "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in secs)
def H(i): t = dict(secs)[i]; return f'<h2 id="{i}-h">{LEAF_ICON}{t}</h2>'
fl = f'''
<section class="state-hero" aria-labelledby="state-title">{outline("Florida", "hero-state", fine=True)}
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a> / <a href="index.html#states">States</a> / Florida</nav>
    <span class="eyebrow">State profile</span>
    <div class="state-name-row"><h1 id="state-title">Florida</h1>{outline("Florida", "state-mark")}</div>
    <p class="law-title"><b>Licensed Midwives</b> <span class="cite">(Chapter 467, Florida Statutes; 1982, major revisions 1992)</span> and <b>Certified Nurse‑Midwives</b> <span class="cite">(Florida Board of Nursing)</span></p>
    <span class="updated">Last updated: October 2026</span>
  </div>{WAVE}
</section>
<main id="main">
<div class="wrap">
  <aside class="glance" aria-labelledby="glance-title">
    <div class="glance-head">{star_svg("glance-star")}<h2 id="glance-title">At a glance</h2></div>
    <ul>
      <li><span class="lbl"><i></i>Direct-entry midwives</span><span class="val">Licensed Midwives (LMs), licensed by the Florida Department of Health</span></li>
      <li><span class="lbl"><i></i>Nurse-midwives (CNMs)</span><span class="val">Licensed as Advanced Practice Registered Nurses (APRNs) by the Florida Board of Nursing</span></li>
      <li><span class="lbl"><i></i>Home birth with a midwife</span><span class="val">Legal with a Licensed Midwife; no specific rule stops CNMs from attending</span></li>
      <li><span class="lbl"><i></i>Medicaid covers</span><span class="val">Licensed Midwives and CNMs, for eligible clients, depending on the plan</span></li>
    </ul>
    <p class="fine">A quick summary. The details, with sources, are below.</p>
  </aside>
</div>
<div class="wrap state-layout">
  <nav class="toc" aria-label="On this page"><p>On this page</p><ol>{toc}</ol>{star_svg("toc-star")}</nav>
  <div class="prose">
    <details class="mtoc" style="margin-bottom:2rem"><summary>On this page</summary><ol>{toc}</ol></details>

    <section id="direct-entry" aria-labelledby="direct-entry-h">{H("direct-entry")}
      <p>In Florida, direct-entry midwives are licensed as {g("Licensed Midwife (LM)")} under <a href="{FS}0400-0499/0467/0467.html">Chapter 467, Florida Statutes</a> (the Midwifery Practice Act). Approved programs are at least three years and include specific clinical requirements. Most people complete a state-approved program and then pass the exam given by the {g("North American Registry of Midwives (NARM)")}. Licensed Midwives can provide prenatal, birth, and postpartum care for normal pregnancies, and they can attend {g("Home birth","home births")} and births in licensed {g("Birth center","birth centers")}.</p>
    </section>

    <section id="cnm" aria-labelledby="cnm-h">{H("cnm")}
      <p>{g("Certified Nurse-Midwife (CNM)","Certified Nurse‑Midwives (CNMs)")} are licensed separately as {g("Advanced Practice Registered Nurse (APRN)","Advanced Practice Registered Nurses (APRNs)")} by the Florida Board of Nursing. They hold national certification from the {g("American Midwifery Certification Board (AMCB)")} and can practice across the state. There’s no specific rule that stops CNMs from attending home births beyond the usual {g("Scope of practice","scope of practice")} limits.</p>
    </section>

    <section id="homebirth" aria-labelledby="homebirth-h">{H("homebirth")}
      <p>{g("Home birth")} with a Licensed Midwife is legal and regulated. {g("Birth center","Birth centers")} are also regulated and can be staffed by Licensed Midwives or CNMs.</p>
    </section>

    <section id="pathways" aria-labelledby="pathways-h">{H("pathways")}
      <ul>
        <li>{g("Licensed Midwife (LM)")}: state-approved three-year midwifery education plus the exam (usually NARM).</li>
        <li>{g("Certified Nurse-Midwife (CNM)")}: nursing license + graduate midwifery education + AMCB certification.</li>
        <li>{g("Certified Midwife (CM)")}: the CM credential is not a route to licensure in Florida. Midwives here are licensed as Licensed Midwives under Chapter 467 or as Certified Nurse‑Midwives, who must first hold a nursing license to become an APRN (<a href="{FS}0400-0499/0467/Sections/0467.002.html">s. 467.002</a> and <a href="{FS}0400-0499/0464/Sections/0464.012.html">s. 464.012, Florida Statutes</a>).</li>
      </ul>
      <p>Many people hold the {g("Certified Professional Midwife (CPM)")} credential on the way to becoming an LM, but the CPM itself is not the Florida license.</p>
    </section>

    <section id="moving" aria-labelledby="moving-h">{H("moving")}
      <p>Florida offers {g("Reciprocity / Endorsement","reciprocity / endorsement")} for midwives licensed elsewhere through the state’s MOBILE Act (<a href="{FS}0400-0499/0456/Sections/0456.0145.html">section 456.0145, Florida Statutes</a>). In general, you’ll need an active, unencumbered license in a profession with a similar scope of practice, a passing score on a national exam (NARM), active practice for at least two of the last four years, no discipline in the past five years, and a background check.</p>
    </section>

    <section id="medicaid" aria-labelledby="medicaid-h">{H("medicaid")}
      <p>Florida {g("Medicaid")} covers services from both Licensed Midwives and CNMs for eligible clients, depending on the plan.</p>
    </section>

    <div class="divider">{DIVIDER}</div>

    <section id="numbers" aria-labelledby="numbers-h">{H("numbers")}
      <div class="stats">
        <div class="stat"><div class="num">221,410</div><div class="what">Total births (2023)</div><div class="src">CDC/NCHS</div></div>
        <div class="stat"><div class="num">2,833</div><div class="what">Home births (2023)</div><div class="src">1.3% of births; CDC/NCHS</div></div>
        <div class="stat"><div class="num">285</div><div class="what">Licensed Midwives: active licenses</div><div class="src">Florida Department of Health, 2025 Midwifery Report covering FY 2024-25</div></div>
        <div class="stat"><div class="num">930</div><div class="what">CNMs/CMs</div><div class="src">American Midwifery Certification Board, February 2026: 928 CNMs and 2 CMs. The 2 CMs are a national certification count, not Florida licenses.</div></div>
      </div>
    </section>

    <section id="about-numbers" aria-labelledby="about-numbers-h">{H("about-numbers")}
      <div class="note">
        <p>Workforce and birth-setting figures, when included, are updated when new official data are released. License counts come from the relevant state licensing board or certifying organization. Home-birth percentages and total births come from CDC/NCHS final natality data.</p>
        <p>The site is reviewed at least annually and updated when newer source data become available. All figures show the source and the period they cover. License totals reflect individuals who hold a current license and do not indicate how many are actively attending births.</p>
      </div>
    </section>

    <section id="links" aria-labelledby="links-h">{H("links")}
      <ul class="links">
        <li><a href="{FS}0400-0499/0467/0467.html">Florida Midwifery Practice Act (Chapter 467) <span class="arrow" aria-hidden="true">↗</span></a></li>
        <li><a href="https://www.floridahealth.gov/licensing-regulations/regulated-professions/midwife/">Florida Department of Health – Midwifery <span class="arrow" aria-hidden="true">↗</span></a></li>
        <li><a href="https://floridasnursing.gov/">Florida Board of Nursing (for CNMs) <span class="arrow" aria-hidden="true">↗</span></a></li>
      </ul>
    </section>

    <section id="directory" aria-labelledby="directory-h">{H("directory")}
      <p>Any practice listings are opt-in, independently provided, and do not constitute endorsement or verification of current licensure. Confirm license status directly with the Florida Department of Health or Board of Nursing.</p>
    </section>
  </div>
</div>
{more_written('Florida')}</main>
'''
page("florida.html", "Florida · States of Midwifery", "How Florida licenses Licensed Midwives and Certified Nurse‑Midwives, with birth numbers and official links.", fl)

helpers = dict(outline=outline, star_svg=star_svg, WAVE=WAVE, DIVIDER=DIVIDER, LEAF_ICON=LEAF_ICON)
for ab, n, fn, sub in WRITTEN:
    if n == "Florida":
        continue
    body = render_state(n, helpers)
    page(fn, f"{n} · States of Midwifery", DESC[n], body)
print("ok", len(G), "glossary terms; wrote", ", ".join(fn for _, _, fn, _ in WRITTEN))
