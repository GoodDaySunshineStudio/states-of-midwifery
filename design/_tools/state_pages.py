"""Builds the six additional state pages (and shared bits) from completed-profiles-draft.md.

Florida was originally written by hand in build_pages.py from the same draft file.
These pages follow that structure, with glance lines taken only from facts already
in the draft. Headings use the plainer names already used on the Florida page.
"""
from __future__ import annotations

import html as htmlmod
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
DRAFT = (ROOT / "completed-profiles-draft.md").read_text()

# Home-page / filename order (same order as the draft).
WRITTEN = [
    ("FL", "Florida", "florida.html", "Licensed Midwives and Certified Nurse‑Midwives"),
    ("CA", "California", "california.html", "Licensed Midwives and Certified Nurse‑Midwives"),
    ("NY", "New York", "new-york.html", "Licensed Midwives, including Certified Nurse‑Midwives (CNMs)"),
    ("WA", "Washington", "washington.html", "Licensed Midwives and Certified Nurse‑Midwives"),
    ("AL", "Alabama", "alabama.html", "Licensed Midwives and Certified Nurse‑Midwives"),
    ("AK", "Alaska", "alaska.html", "Certified Direct‑Entry Midwives and Certified Nurse‑Midwives"),
    ("AZ", "Arizona", "arizona.html", "Licensed Midwives and Certified Nurse‑Midwives"),
]
FOOT_STATES = sorted(WRITTEN, key=lambda row: row[1])

HEADING_MAP = {
    "Direct-entry / Licensed Midwifery": ("direct-entry", "Direct-entry / Licensed Midwifery"),
    "Certified Nurse-Midwives": ("cnm", "Certified Nurse‑Midwives"),
    "Home birth and birth centers": ("homebirth", "Home birth and birth centers"),
    "Credential pathways recognized": ("pathways", "Credential pathways recognized"),
    "Reciprocity / Endorsement": ("moving", "Moving from another state"),
    "Medicaid": ("medicaid", "Medicaid"),
    "Workforce and birth setting": ("numbers", "The numbers"),
    "About these numbers": ("about-numbers", "About these numbers"),
    "Key official links": ("links", "Official links"),
    "Directory note": ("directory", "Directory note"),
}

# Same 10-section table of contents as Florida, in the same order and names.
SECS = [
    ("direct-entry", "Direct-entry / Licensed Midwifery"),
    ("cnm", "Certified Nurse‑Midwives"),
    ("homebirth", "Home birth and birth centers"),
    ("pathways", "Credential pathways recognized"),
    ("moving", "Moving from another state"),
    ("medicaid", "Medicaid"),
    ("numbers", "The numbers"),
    ("about-numbers", "About these numbers"),
    ("links", "Official links"),
    ("directory", "Directory note"),
]

# Plural display when a glossary link in the draft has a trailing "s"
# (same rule Florida already uses: "Certified Nurse-Midwife (CNM)s" → "Certified Nurse‑Midwives (CNMs)").
GLOSSARY_PLURALS = {
    "Certified Nurse-Midwife (CNM)": "Certified Nurse‑Midwives (CNMs)",
    "Certified Midwife (CM)": "Certified Midwives (CMs)",
    "Licensed Midwife (LM)": "Licensed Midwives (LMs)",
    "Advanced Practice Registered Nurse (APRN)": "Advanced Practice Registered Nurses (APRNs)",
    "birth center": "birth centers",
    "Birth center": "Birth centers",
    "home birth": "home births",
    "Home birth": "Home births",
}

# At-a-glance lines: only facts already in the draft, same four labels as Florida.
GLANCE = {
    "California": [
        ("Direct-entry midwives", "Licensed Midwives (LMs), licensed by the Medical Board of California"),
        ("Nurse-midwives (CNMs)", "Hold a registered nurse license plus a Nurse-Midwife certificate from the California Board of Registered Nursing (California doesn’t issue a separate “APRN license”)"),
        ("Home birth with a midwife", "Legal with a Licensed Midwife or CNM"),
        ("Medicaid covers", "Licensed Midwives and CNMs, including home birth, for eligible clients"),
    ],
    "New York": [
        ("Direct-entry midwives", "One Licensed Midwife (LM) credential, licensed by the New York State Education Department (covers both nurse-midwifery and direct-entry pathways)"),
        ("Nurse-midwives (CNMs)", "Licensed as Licensed Midwives; CNMs also have a nursing license (CMs do not)"),
        ("Home birth with a midwife", "Legal with a New York Licensed Midwife"),
        ("Medicaid covers", "Licensed Midwives, including home birth, for eligible clients, depending on the plan"),
    ],
    "Washington": [
        ("Direct-entry midwives", "Licensed Midwives (LMs), licensed by the Washington State Department of Health"),
        ("Nurse-midwives (CNMs)", "Licensed as advanced registered nurse practitioners (ARNPs) by the Washington State Board of Nursing"),
        ("Home birth with a midwife", "Legal with a Licensed Midwife; CNMs can attend births in homes depending on their credentials and scope of practice"),
        ("Medicaid covers", "Licensed Midwives and CNMs, including planned home birth, for eligible clients, depending on the plan"),
    ],
    "Alabama": [
        ("Direct-entry midwives", "Licensed Midwives (LMs), licensed by the Alabama State Board of Midwifery"),
        ("Nurse-midwives (CNMs)", "Licensed as Advanced Practice Registered Nurses (APRNs) by the Alabama Board of Nursing"),
        ("Home birth with a midwife", "Legal with a Licensed Midwife; CNM-attended home births are limited in practice by a required physician collaborative agreement"),
        ("Medicaid covers", "CNM services through Medicaid’s Nurse Midwife Program; does not appear to cover Licensed Midwives"),
    ],
    "Alaska": [
        ("Direct-entry midwives", "Certified Direct‑Entry Midwives (CDMs), licensed by the Board of Certified Direct‑Entry Midwives"),
        ("Nurse-midwives (CNMs)", "Licensed as Advanced Practice Registered Nurses (APRNs) by the Alaska Board of Nursing"),
        ("Home birth with a midwife", "Legal with a Certified Direct-Entry Midwife; where CNMs can attend births depends on their credentials and scope of practice"),
        ("Medicaid covers", "Certified Direct‑Entry Midwives and CNMs, for eligible clients"),
    ],
    "Arizona": [
        ("Direct-entry midwives", "Licensed midwives, licensed by the Arizona Department of Health Services"),
        ("Nurse-midwives (CNMs)", "Licensed as Advanced Practice Registered Nurses (APRNs) by the Arizona State Board of Nursing"),
        ("Home birth with a midwife", "Legal with a licensed midwife; CNMs can attend births in homes depending on their credentials and scope of practice"),
        ("Medicaid covers", "Licensed midwives and CNMs, for eligible clients, depending on the plan"),
    ],
}

# Stat-card layout, taken from each state's "Workforce and birth setting" bullets
# without inventing numbers. "Current license totals are maintained by…" lines
# have no count, so they stay as a sentence under the cards (license_note).
STATS = {
    "California": {
        "cards": [
            ("400,108", "Total births (2023)", "CDC/NCHS"),
            ("3,701", "Home births (2023)", "0.9% of births; CDC/NCHS"),
            ("458", "Licensed Midwives: active California license and California address in 2023", "California Department of Consumer Affairs data"),
            ("1,286", "CNMs/CMs associated with California", "American Midwifery Certification Board, February 2026: 1,285 CNMs and 1 CM. The 1 CM is a national certification count, not a California license."),
        ],
        "license_note": None,
    },
    "New York": {
        "cards": [
            ("203,612", "Total births (2023)", "CDC/NCHS"),
            ("3,045", "Home births (2023)", "1.5% of births; CDC/NCHS"),
            ("1,087", "CNMs/CMs associated with New York", "American Midwifery Certification Board, February 2026. Current public license totals are maintained by the New York State Education Department."),
        ],
        "license_note": None,
    },
    "Washington": {
        "cards": [
            ("80,932", "Total births (2023)", "CDC/NCHS"),
            ("1,929", "Home births (2023)", "2.4% of births; CDC/NCHS"),
            ("537", "CNMs/CMs", "American Midwifery Certification Board, February 2026; all 537 are CNMs, with no CMs listed."),
        ],
        "license_note": "Licensed Midwives and CNMs: Current license totals are maintained by the Washington State Department of Health.",
    },
    "Alabama": {
        "cards": [
            ("57,858", "Total births (2023)", "CDC/NCHS"),
            ("489", "Home births (2023)", "0.8% of births; CDC/NCHS"),
            ("73", "CNMs/CMs", "American Midwifery Certification Board, February 2026; all 73 are CNMs, with no CMs listed."),
        ],
        "license_note": "Licensed Midwives and CNMs: Current license totals are maintained by the Alabama State Board of Midwifery and the Alabama Board of Nursing.",
    },
    "Alaska": {
        "cards": [
            ("9,015", "Total births (2023)", "CDC/NCHS"),
            ("273", "Home births (2023)", "3.0% of births; CDC/NCHS"),
            ("100", "CNMs/CMs", "American Midwifery Certification Board, February 2026; all 100 are CNMs, with no CMs listed."),
        ],
        "license_note": "Certified Direct‑Entry Midwives and CNMs: Current license totals are maintained by the Board of Certified Direct‑Entry Midwives and the Alaska Board of Nursing.",
    },
    "Arizona": {
        "cards": [
            ("78,096", "Total births (2023)", "CDC/NCHS"),
            ("1,157", "Home births (2023)", "1.5% of births; CDC/NCHS"),
            ("289", "CNMs/CMs", "American Midwifery Certification Board, February 2026; all 289 are CNMs, with no CMs listed."),
        ],
        "license_note": "Licensed midwives and CNMs: Current license totals are maintained by the Arizona Department of Health Services and the Arizona State Board of Nursing.",
    },
}

DESC = {
    "California": "How California licenses Licensed Midwives and Certified Nurse‑Midwives, with birth numbers and official links.",
    "New York": "How New York licenses Licensed Midwives, including Certified Nurse‑Midwives (CNMs), with birth numbers and official links.",
    "Washington": "How Washington licenses Licensed Midwives and Certified Nurse‑Midwives, with birth numbers and official links.",
    "Alabama": "How Alabama licenses Licensed Midwives and Certified Nurse‑Midwives, with birth numbers and official links.",
    "Alaska": "How Alaska licenses Certified Direct‑Entry Midwives and Certified Nurse‑Midwives, with birth numbers and official links.",
    "Arizona": "How Arizona licenses Licensed Midwives and Certified Nurse‑Midwives, with birth numbers and official links.",
}

LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)]+)\)(s)?")


def convert_inline(text: str) -> str:
    """Turn draft markdown links into Florida-style HTML, preserving wording."""
    parts: list[str] = []
    pos = 0
    for m in LINK_RE.finditer(text):
        parts.append(htmlmod.escape(text[pos:m.start()], quote=False))
        label, url, ess = m.group(1), m.group(2), m.group(3)
        display = GLOSSARY_PLURALS[label] if ess and label in GLOSSARY_PLURALS else (label + "s" if ess else label)
        if url.startswith("/glossary#"):
            slug = url.split("#", 1)[1]
            parts.append(f'<a class="g" href="glossary.html#{slug}">{htmlmod.escape(display, quote=False)}</a>')
        else:
            parts.append(f'<a href="{htmlmod.escape(url, quote=True)}">{htmlmod.escape(display, quote=False)}</a>')
        pos = m.end()
    parts.append(htmlmod.escape(text[pos:], quote=False))
    out = "".join(parts)
    out = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", out)
    return out


def parse_blocks(text: str) -> list[str]:
    """Split a section body into paragraphs and lists (HTML)."""
    lines = [ln.rstrip() for ln in text.strip().splitlines()]
    blocks: list[list[str]] = []
    cur: list[str] | None = None
    kind = None  # "p" or "ul"
    for ln in lines:
        if not ln.strip():
            cur = None
            kind = None
            continue
        is_li = ln.lstrip().startswith("- ")
        if is_li:
            item = ln.lstrip()[2:].strip()
            if kind != "ul":
                cur = []
                blocks.append(cur)
                kind = "ul"
            cur.append(item)
        else:
            if kind != "p":
                cur = []
                blocks.append(cur)
                kind = "p"
            cur.append(ln.strip())
    html_blocks = []
    for block in blocks:
        # detect list vs para by whether items were collected as list (we lost kind).
        # Use a tag in the structure instead.
        html_blocks.append(block)
    return html_blocks  # fixed below in parse_section_html


def section_html(text: str, notes: list[tuple[str, str]]) -> str:
    lines = [ln.rstrip() for ln in text.splitlines()]
    out: list[str] = []
    para: list[str] = []
    lis: list[str] = []

    def flush_para():
        nonlocal para
        if para:
            out.append("<p>" + convert_inline(" ".join(para)) + "</p>")
            para = []

    def flush_lis():
        nonlocal lis
        if lis:
            items = "".join(f"<li>{convert_inline(i)}</li>" for i in lis)
            out.append(f"<ul>\n        {items}\n      </ul>" if False else f"<ul>{items}</ul>")
            lis = []

    for ln in lines:
        if not ln.strip():
            flush_para()
            flush_lis()
            continue
        if ln.lstrip().startswith("- "):
            flush_para()
            lis.append(ln.lstrip()[2:].strip())
        else:
            flush_lis()
            para.append(ln.strip())
    flush_para()
    flush_lis()
    for label, rest in notes:
        body = convert_inline(f"{label} {rest}".strip())
        # The label is already escaped/converted; wrap the full sentence in a note box.
        # convert_inline will have escaped the label (no links in the label itself).
        # Re-do so the label is in <strong>.
        strong = f"<strong>{htmlmod.escape(label, quote=False)}</strong> {convert_inline(rest)}"
        out.append(f'<p class="state-note">{strong}</p>')
    return "\n      ".join(out)


def nb_hyphen(s: str) -> str:
    """Keep hyphenated credential names (Nurse-Midwives, Direct-Entry) from splitting across lines."""
    return s.replace("-", "‑")

def parse_title_line(title: str) -> tuple[str, str]:
    """Return (state name, law-title HTML) from a draft heading after '## '."""
    name, rest = title.split(" — ", 1)
    two = re.match(r"^(.+?) \(([^()]+)\) and (.+?) \(([^()]+)\)$", rest)
    if two:
        a, c1, b, c2 = two.groups()
        law = (
            f"<b>{htmlmod.escape(nb_hyphen(a), quote=False)}</b> <span class=\"cite\">({htmlmod.escape(c1, quote=False)})</span> "
            f"and <b>{htmlmod.escape(nb_hyphen(b), quote=False)}</b> <span class=\"cite\">({htmlmod.escape(c2, quote=False)})</span>"
        )
        return name, law
    one = re.match(r"^(.+) \(([^()]+)\)$", rest)
    if not one:
        raise ValueError(f"Could not parse title: {title}")
    a, c1 = one.groups()
    law = f"<b>{htmlmod.escape(nb_hyphen(a), quote=False)}</b> <span class=\"cite\">({htmlmod.escape(c1, quote=False)})</span>"
    return name, law


def split_draft() -> dict[str, dict]:
    parts = re.split(r"\n## ", DRAFT)
    profiles = {}
    for part in parts[1:]:
        raw = part.strip()
        if raw.startswith("Florida"):
            # Florida is built in build_pages.py; skip here.
            continue
        first, _, body = raw.partition("\n")
        name, law_html = parse_title_line(first)
        # Strip trailing end-matter (horizontal rule and "end of profiles" line)
        body = re.sub(r"\n\*End of completed profiles.*", "", body, flags=re.S)
        body = re.sub(r"\n---\s*$", "", body)
        updated = "October 2026"
        um = re.search(r"\*\*Last updated:\*\*\s*(.+)", body)
        if um:
            updated = um.group(1).strip()
            body = re.sub(r"\*\*Last updated:\*\*\s*.+\n+", "", body, count=1)

        sections: dict[str, dict] = {i: {"title": t, "text": "", "notes": []} for i, t in SECS}
        current = None
        buf: list[str] = []
        notes: list[tuple[str, str]] = []

        def store():
            if current:
                sections[current]["text"] = "\n".join(buf)
                sections[current]["notes"] = list(notes)

        for ln in body.splitlines():
            m = re.match(r"^\*\*(.+?)\*\*\s*(.*)$", ln)
            if m:
                heading, rest = m.group(1).strip(), m.group(2).strip()
                if heading in HEADING_MAP and not rest:
                    store()
                    current = HEADING_MAP[heading][0]
                    buf, notes = [], []
                    continue
                if re.search(r" note:", heading, re.I) and rest:
                    notes.append((heading, rest))
                    continue
            if ln.strip() == "---":
                    continue
            buf.append(ln)
        store()
        profiles[name] = {"law_html": law_html, "updated": updated, "sections": sections, "raw_title": first}
    return profiles


def more_written(current: str) -> str:
    items = []
    for _ab, n, fn, _sub in FOOT_STATES:
        if n == current:
            items.append(f'<li><span aria-current="page">{n}</span></li>')
        else:
            items.append(f'<li><a href="{fn}">{n}</a></li>')
    return (
        '<section class="more-written" aria-labelledby="more-states-h">'
        '<div class="wrap">'
        '<h2 id="more-states-h">More states</h2>'
        f'<ul class="more-written-list">{"".join(items)}</ul>'
        "</div></section>\n"
    )


def footer_html() -> str:
    links = ['        <li><a href="index.html#states">All states</a></li>']
    for _ab, n, fn, _sub in FOOT_STATES:
        links.append(f'        <li><a href="{fn}">{n}</a></li>')
    links.append('        <li><a href="glossary.html">Glossary of terms</a></li>')
    return f'''<footer class="site-footer" id="about">
  <div class="wrap">
    <div>
      <h2>About this site</h2>
      <p>States of Midwifery is an educational reference that explains midwifery licensing laws, state by state, for direct-entry midwives and nurse-midwives. It is not a practitioner directory, and it is not legal or medical advice.</p>
      <div class="note-card"><strong>Please verify</strong>Laws and rules change. Always confirm the details with the state’s licensing board and practice act before relying on them. Every figure shows its source and the period it covers, and the site is reviewed at least annually.</div>
    </div>
    <div>
      <h2>Explore</h2>
      <ul class="foot-links">
{chr(10).join(links)}
      </ul>
    </div>
    <p class="fineprint">© 2026 States of Midwifery · statesofmidwifery.com · Educational only. Design mockup v1.</p>
  </div>
</footer>
</body>
</html>
'''


def og_meta_for(abbr: str, name: str, filename: str) -> dict:
    return dict(
        url=filename,
        ogtitle=f"{name} midwifery laws · States of Midwifery",
        ogimg=f"og-{abbr}.png",
        ogalt=f"{name}: midwifery laws in plain words, with a gold outline of {name}.",
    )


def render_state(name: str, helpers: dict) -> str:
    outline = helpers["outline"]
    star_svg = helpers["star_svg"]
    wave = helpers["WAVE"]
    divider = helpers["DIVIDER"]
    leaf = helpers["LEAF_ICON"]
    profiles = helpers.get("_profiles")
    if profiles is None:
        profiles = split_draft()
        helpers["_profiles"] = profiles
    prof = profiles[name]
    toc = "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in SECS)

    def H(i: str) -> str:
        t = dict(SECS)[i]
        return f'<h2 id="{i}-h">{leaf}{t}</h2>'

    glance_items = "".join(
        f'<li><span class="lbl"><i></i>{htmlmod.escape(lbl, quote=False)}</span><span class="val">{htmlmod.escape(val, quote=False)}</span></li>'
        for lbl, val in GLANCE[name]
    )
    cards = STATS[name]["cards"]
    stats = "".join(
        f'<div class="stat"><div class="num">{htmlmod.escape(num, quote=False)}</div>'
        f'<div class="what">{htmlmod.escape(what, quote=False)}</div>'
        f'<div class="src">{htmlmod.escape(src, quote=False)}</div></div>'
        for num, what, src in cards
    )
    license_note = STATS[name]["license_note"]
    license_html = f"<p>{htmlmod.escape(license_note, quote=False)}</p>" if license_note else ""

    # Build each standard section from the draft.
    sec = prof["sections"]

    def body_of(i: str) -> str:
        return section_html(sec[i]["text"], sec[i]["notes"])

    # Official links get the arrow treatment, like Florida.
    links_html = []
    for raw in sec["links"]["text"].splitlines():
        raw = raw.strip()
        if raw.startswith("- "):
            raw = raw[2:].strip()
        m = LINK_RE.match(raw)
        if not m:
            continue
        label, url = m.group(1), m.group(2)
        links_html.append(
            f'<li><a href="{htmlmod.escape(url, quote=True)}">{htmlmod.escape(label, quote=False)} '
            f'<span class="arrow" aria-hidden="true">↗</span></a></li>'
        )

    about = body_of("about-numbers")
    # Wrap the about-numbers paragraphs in the same .note box Florida uses.
    about_inner = about.replace("<p>", "        <p>").replace("</p>", "</p>\n")
    # section_html already made <p> tags joined with newline+spaces; just wrap them.
    about_ps = section_html(sec["about-numbers"]["text"], [])

    return f'''
<section class="state-hero" aria-labelledby="state-title">{outline(name, "hero-state", fine=True)}
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a> / <a href="index.html#states">States</a> / {name}</nav>
    <span class="eyebrow">State profile</span>
    <div class="state-name-row"><h1 id="state-title">{name}</h1>{outline(name, "state-mark")}</div>
    <p class="law-title">{prof["law_html"]}</p>
    <span class="updated">Last updated: {htmlmod.escape(prof["updated"], quote=False)}</span>
  </div>{wave}
</section>
<main id="main">
<div class="wrap">
  <aside class="glance" aria-labelledby="glance-title">
    <div class="glance-head">{star_svg("glance-star")}<h2 id="glance-title">At a glance</h2></div>
    <ul>
      {glance_items}
    </ul>
    <p class="fine">A quick summary. The details, with sources, are below.</p>
  </aside>
</div>
<div class="wrap state-layout">
  <nav class="toc" aria-label="On this page"><p>On this page</p><ol>{toc}</ol>{star_svg("toc-star")}</nav>
  <div class="prose">
    <details class="mtoc" style="margin-bottom:2rem"><summary>On this page</summary><ol>{toc}</ol></details>

    <section id="direct-entry" aria-labelledby="direct-entry-h">{H("direct-entry")}
      {body_of("direct-entry")}
    </section>

    <section id="cnm" aria-labelledby="cnm-h">{H("cnm")}
      {body_of("cnm")}
    </section>

    <section id="homebirth" aria-labelledby="homebirth-h">{H("homebirth")}
      {body_of("homebirth")}
    </section>

    <section id="pathways" aria-labelledby="pathways-h">{H("pathways")}
      {body_of("pathways")}
    </section>

    <section id="moving" aria-labelledby="moving-h">{H("moving")}
      {body_of("moving")}
    </section>

    <section id="medicaid" aria-labelledby="medicaid-h">{H("medicaid")}
      {body_of("medicaid")}
    </section>

    <div class="divider">{divider}</div>

    <section id="numbers" aria-labelledby="numbers-h">{H("numbers")}
      <div class="stats">
        {stats}
      </div>
      {license_html}
    </section>

    <section id="about-numbers" aria-labelledby="about-numbers-h">{H("about-numbers")}
      <div class="note">
      {about_ps}
      </div>
    </section>

    <section id="links" aria-labelledby="links-h">{H("links")}
      <ul class="links">
        {"".join(links_html)}
      </ul>
    </section>

    <section id="directory" aria-labelledby="directory-h">{H("directory")}
      {body_of("directory")}
    </section>
  </div>
</div>
{more_written(name)}
</main>
'''


def file_for(name: str) -> str:
    return next(fn for _ab, n, fn, _sub in WRITTEN if n == name)


def abbr_for(name: str) -> str:
    return next(ab for ab, n, _fn, _sub in WRITTEN if n == name)
