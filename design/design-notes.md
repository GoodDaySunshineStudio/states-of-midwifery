# States of Midwifery: design notes (mockup v2)

*Written for Maria, November 14, 2026. Version 2 follows a design review. Version 1 was saved separately so the two can be compared.*

## What changed in version 2 (and why)
The first version got an honest design review. You kept the plum and approved the suggestions. Here's what changed:

1. **The flowers are gone. The quilt is now the site's signature.** In the top section, the flowers, rings, dots and terracotta arc were replaced with a single **Ohio Star quilt block**. It's a classic American quilt pattern, drawn in fine gold lines on plum, with a dashed "stitch" line around it. A small version of the same block now separates sections, sits beside "At a glance," and appears at the bottom of the side menu. The section headings have a tiny matching quilt square. (Update: the logo is now a solid Ohio Star too, so there are no leaves left on the site.)
2. **The gold italic is used in only two places:** the main headline ("*gathered in one place*") and the "Our roots" band ("*who came before*"). "Choose a state" and "Start here" are now plain, so the two special moments stand out.
3. **Every state has its own outline.** Each card shows a fine gold outline of its state in a soft circle. The Florida page has a large, faint outline of Florida in the top section. All 50 outlines use the same style. For very small states (Rhode Island, Delaware, Connecticut), the two-letter abbreviation appears under the outline, because those shapes are hard to recognize when small.
4. **iPhone: nothing sits behind the words or buttons anymore.** On a phone, the large quilt block is hidden and the top section ends cleanly after the two buttons. *(Update, Nov 14: we tried a row of small quilt blocks under the buttons, but Maria felt it looked busy, like a QR code, so it was removed. It's plain now.)* On the Florida page, a small Florida outline sits beside the word "Florida."
5. **"More states, coming soon" is now a simple, quiet list** in columns, so nobody mistakes the names for buttons.
6. **The Florida title is softer but uses the same words.** "Licensed Midwives" and "Certified Nurse-Midwives" lead in bold. The law citations in parentheses are smaller, lighter and cream-colored. Every word is the same as your Nov 12 title.
7. **New homepage intro (approved by Maria on Nov 14, 2026):** "Every state's midwifery laws in plain words, with links to the official sources." It's now 2 lines on an iPhone instead of 6.

**Nov 14:** At Maria's request, the warm glow over the plum at the top of the page was removed (Maria approved the result: "much more tasteful"), so the background is a clean, even deep plum and the gold quilt lines stand on their own. The old version is saved in `v2-with-glow/`.

### Where the state outlines come from
The shapes come from the **U.S. Census Bureau's cartographic boundary files (2017 edition)**. Work by the U.S. government is in the public domain, which means anyone may use it freely. We used them through the free "us-atlas" package (version 3.0.1), which repackages those Census files. For each state, the shape was drawn with a map projection centered on that state so it isn't stretched. The shapes were then lightly smoothed so they look clean at small sizes. Tiny offshore islands were left out. For Alaska, only the far-western Aleutian Islands were dropped, so the shape fits a small circle.
All 50 outlines are saved in `assets/states/` (one file per state, for example `assets/states/FL.svg`) and in `assets/states-outlines.json`. They're ready for when the other states get their pages.

## Logo, browser icon and share pictures (approved by Maria, Nov 14, 2026)
These were suggested in that review, and you approved them.

- **The logo** is now a **solid Ohio Star**: just the 8 star points and the center square, in solid gold on plum. It has no thin lines or small diamonds, so it stays clear even when it's tiny. It sits next to "States of Midwifery" (in the Fraunces font) at the top of every page. The two-leaf mark is retired.
- **The same solid star replaced the small, busy quilt icons**: next to "At a glance," in the section dividers, and at the bottom of the side menu. The big fine-line quilt block in the top section stays as it was.
- **The browser-tab icon (called a "favicon")** is a plum rounded square with the gold star filling most of it. At the very smallest size (16 pixels), the 8-point star turned into a blur, so that size uses a simpler **4-point star with a center square**. The preview sheet shows both, side by side. The 32-pixel version is lined up with the screen's pixel grid so its edges stay sharp.
- **The iPhone home-screen icon** (when someone saves the site to their home screen) is plum with the gold star in the middle and a dashed gold "stitch" line around it, like quilting. It has no words. The iPhone rounds the corners itself.
- **Share pictures (called "OG cards")** are the picture that shows up when someone shares a link in a text, email, Facebook and so on.
  - **The main card** (homepage and glossary) has the headline "Midwifery laws in every state, *gathered in one place*" on the left, with the same gold italic. The quilt block with its stitch border is on the right, and "statesofmidwifery.com" is small at the bottom left.
  - **Each written state has its own card:** the state name large, "Midwifery laws in plain words" underneath, the state's gold outline on the right, and the small star with the web address at the bottom. There are no law citations, so the card stays simple. There are cards for Florida, California, New York, Washington, Alabama, Alaska and Arizona. A small script makes them, so adding a state later takes one line. Long names automatically shrink so they never bump into the outline.
- **Behind the scenes:** each page now tells browsers and social apps which icon and share picture to use. The tab icons linked on every page are the .ico file plus the 16-, 32- and 48-pixel PNG icons, and the iPhone home-screen icon. The SVG icon stays unlinked, so the 16-pixel tab doesn't go blurry. The share links point to `https://statesofmidwifery.com/...`. Those web addresses assume the final pages are named like the mockup files (for example `florida.html`), so they may need a small update when the real site is set up.
- **One technical choice:** the pages link the .ico and PNG icons, not the SVG icon. Some browsers prefer an SVG icon even at 16 pixels, which would bring back the blurry 8-point star. `favicon.svg` is still saved in case we want it later.

---

*The notes below describe the overall design. They've been updated for version 2.*

## The feeling we're going for
You said you want the site to be **beautiful**, not just stern or simple. So this design tries to feel like a warm, hand-made keepsake: rich colors, soft curves, and quilt patterns drawn in fine gold. The content still reads clearly, like a trusted reference book.

## The colors (the "palette")
A palette is the small set of colors a site uses again and again, so everything feels like it belongs together.

| Color | Code | Where it's used | Why |
|---|---|---|---|
| Deep plum | `#3E1D3A` | Top of every page, headings, footer | Rich and grown-up, but warmer and softer than black or navy |
| Terracotta | `#B65A3C` (darker `#97452B` for small text) | Accents, little labels, link underlines | The color of clay and earth: warm and human |
| Warm cream | `#FBF4EA` | Page background | Feels like good paper, gentler on the eyes than bright white |
| Sage green | `#8FA383` (darker `#43563C` for the "Our roots" band) | Leaves, the heritage band, notes | Calm, natural, growing things |
| Soft gold | `#E9CD8F` (deeper `#C99A45` for ornaments) | Buttons, highlights, little ornaments | A touch of light and celebration |

**Readability check:** every text color was measured against its background again for version 2, including the new lighter citations in the Florida title and the gold abbreviations for tiny states. They all pass the accessibility standard for normal text (called WCAG AA, which needs a contrast ratio of at least 4.5 to 1). Most pass with lots of room to spare.

## The fonts
- **Fraunces** (for headings): a serif font, the kind with small "feet" on the letters, like in books. It has soft, rounded edges and a lovely italic. The italic is used for a few special words, like *"gathered in one place"* and *"who came before."*
- **Nunito Sans** (for everything else): a clean, friendly, rounded font that's easy to read on a phone.

Both are free Google Fonts, so there's nothing to buy.

## The decorations (all hand-made for this site)
None of these are stock images or anyone else's artwork. They were drawn as code (called SVG), so they stay sharp on any screen and load quickly. The state shapes are the one exception: they come from public-domain U.S. Census map data.
- **The Ohio Star quilt block** (the signature): large in the top section, small as the section divider, and tiny beside each heading. Quilts are made by hand, in community, and passed down, much like the knowledge of the granny midwives.
- **A quilt pattern** in the "Our roots" band. The band quotes your approved glossary definition of "granny midwife."
- **State outlines** in fine gold (see "Where the state outlines come from" above).
- **Wavy edges** between sections, instead of hard straight lines.
- **The logo**: a solid gold Ohio Star (see "Logo, browser icon and share pictures" above).

## The pages
**Homepage (`index.html`)**
1. **Top section:** the headline, your new two-line intro, two buttons, and the quilt block.
2. **Three cards:** what the site gives you: the laws, the numbers, and official links.
3. **Choose a state:** your 7 written states as cards, each with its gold outline, and each card now opens that state's page. Below the cards is a quiet list of the other 43 states, marked "coming soon."
4. **Our roots:** honors the midwives who came before.
5. **Glossary intro:** three sample terms, using the first sentence of each approved definition.
6. **Footer:** "educational only" and "please verify with official sources."

**Florida (`florida.html`)**
- The title follows your Nov 12 rule, word for word: "Licensed Midwives (Chapter 467, Florida Statutes; 1982, major revisions 1992) and Certified Nurse-Midwives (Florida Board of Nursing)." "Florida" is set large above it so people know where they are right away. The two kinds of midwife are in bold, and the citations are smaller and lighter.
- **At a glance card:** the four lines from the template's Florida example, with no new facts.
- **The text** is copied from the Florida section of the draft file. It uses the three plainer headings you already decided on ("Moving from another state," "The numbers," and "Official links").
- **Glossary terms** have a dotted underline. Tap one and it opens that word in the glossary.
- **The numbers** appear as four small cards. Each one keeps its full source and time period.
- **On a computer**, a side menu lists the sections. **On a phone**, the same menu folds into a tap-to-open "On this page" box.

There's also a simple **`glossary.html`** so the term links work. It uses the 17 approved definitions, word for word.


**The other six written states (added Nov 14, 2026)**
California, New York, Washington, Alabama, Alaska and Arizona now have pages that follow the Florida layout: the same clean plum header (no glow), gold state outline, gold quilt-star logo, "At a glance" box with the solid star, dotted glossary links, the generic "About these numbers" note, and the gold "Design mockup" strip at the top.

The words and numbers come from the same draft file Florida used (`completed-profiles-draft.md`). Nothing was invented, and the approved title for each state is used word for word, with the citations in the smaller, lighter type. The strip at the top still says this is draft content, waiting for your okay.

New York includes the note you approved: becoming a licensed midwife there without first being a nurse is legal, but hard to do in practice. The Certified Midwife lines for Alaska and Arizona are in the draft and appear on those pages; they still need an official source check, and they're covered by the same draft strip as the rest of the content (Florida's page doesn't add a separate "pending" label either).

Every page now links to all seven written states: the homepage cards, a "More states" row at the bottom of each state page and the glossary, and the Explore list in the footer. The other 43 states stay in the homepage's "coming soon" list.

On a phone, long titles wrap onto extra lines. Hyphenated words such as "Nurse-Midwives" stay together, so they don't break mid-word.

## Made for your iPhone first
The design was planned for the phone first, then stretched out for a computer. Buttons and links are at least 44 points tall, the size Apple recommends for fingertips. Body text is a comfortable size, and nothing needs pinching or zooming.

## Small things to know
- The gold strip at the top that says "Design mockup" is just for this preview. It would come off the real site.
- **One small wording tweak:** the draft writes some glossary links like "Certified Nurse-Midwife (CNM)s." On the page this shows as "Certified Nurse-Midwives (CNMs)," following the link rule in the template draft. The words and facts are the same.
- Nothing in your approved files was changed.

## Questions for you
1. Does the Ohio Star quilt block feel right as the site's signature? Other classic blocks could work too, like a Sawtooth Star or a simple Diamond-in-a-Square.
2. Should Florida's large heading say just "Florida" with the law title underneath (as now), or should the full law title be the large heading?
