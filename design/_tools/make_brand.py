"""Builds favicon, touch icon and OG cards into assets/brand and assets/og.
Add a state to STATES below and re-run:  python3 _tools/make_brand.py"""
import asyncio, json, pathlib, sys, io
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from brand import *
from PIL import Image
from playwright.async_api import async_playwright
D = pathlib.Path(__file__).resolve().parent.parent
BR, OG = D/"assets"/"brand", D/"assets"/"og"
FINE = json.loads((D/"assets"/"states-outlines-fine.json").read_text())
STATES = ["Florida", "California", "New York", "Washington", "Alabama", "Alaska", "Arizona"]  # written states
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght,SOFT,WONK@0,9..144,300..700,0..100,0..1;1,9..144,300..700,0..100,0..1&family=Nunito+Sans:opsz,wght@6..12,400..800&display=swap" rel="stylesheet">'

# ---- SVG icons ----
fav32 = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="7" fill="{PLUM}"/>'
         f'<path transform="translate(4 4) scale(0.08)" d="{STAR_D}" fill="{GOLD}"/></svg>')
fav16 = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 16 16"><rect width="16" height="16" rx="3.5" fill="{PLUM}"/>'
         f'<path d="{STAR4_D}" fill="{GOLD}"/></svg>')
touch = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 180 180"><rect width="180" height="180" fill="{PLUM}"/>'
         f'<rect x="16.5" y="16.5" width="147" height="147" rx="6" fill="none" stroke="{GOLD}" stroke-width="2" stroke-dasharray="6 6" opacity=".75"/>'
         f'<path transform="translate(36 36) scale(0.36)" d="{STAR_D}" fill="{GOLD}"/></svg>')
logo = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300"><path d="{STAR_D}" fill="{GOLD}"/></svg>'
(BR/"favicon.svg").write_text(fav32)
(BR/"favicon-16.svg").write_text(fav16)
(BR/"apple-touch-icon.svg").write_text(touch)
(BR/"logo-star.svg").write_text(logo)

def og_default():
    return f'''<!doctype html><html><head>{FONTS}<style>
    body{{margin:0;width:1200px;height:630px;overflow:hidden;background:{PLUM};font-family:"Nunito Sans",sans-serif;position:relative}}
    .glow{{position:absolute;inset:0;background:radial-gradient(50% 70% at 82% 45%,rgba(182,90,60,.38),transparent 70%),radial-gradient(45% 60% at 0% 100%,rgba(143,163,131,.2),transparent 70%)}}
    h1{{position:absolute;left:90px;top:120px;width:620px;margin:0;font-family:Fraunces,serif;font-weight:400;font-size:80px;line-height:1.08;color:{CREAM};letter-spacing:-.01em;font-variation-settings:"SOFT" 100,"WONK" 0,"opsz" 144}}
    h1 em{{font-style:italic;color:{GOLD};font-variation-settings:"SOFT" 100,"WONK" 1,"opsz" 144}}
    .block{{position:absolute;right:90px;top:125px;width:380px;height:380px}}
    .dom{{position:absolute;left:90px;bottom:62px;display:flex;align-items:center;gap:14px;color:{CREAM};font-size:26px;font-weight:700;letter-spacing:.01em}}
    .dom svg{{width:30px;height:30px}}
    </style></head><body><div class="glow"></div>
    <h1>Midwifery laws in every state, <em>gathered in one place</em></h1>
    <div class="block">{quilt_block_svg()}</div>
    <div class="dom">{star_svg(color=GOLD)}statesofmidwifery.com</div></body></html>'''

def og_state(name):
    v = FINE[name]
    return f'''<!doctype html><html><head>{FONTS}<style>
    body{{margin:0;width:1200px;height:630px;overflow:hidden;background:{PLUM};font-family:"Nunito Sans",sans-serif;position:relative}}
    .glow{{position:absolute;inset:0;background:radial-gradient(50% 70% at 80% 45%,rgba(182,90,60,.38),transparent 70%),radial-gradient(45% 60% at 0% 100%,rgba(143,163,131,.2),transparent 70%)}}
    .eyebrow{{position:absolute;left:90px;top:150px;color:{GOLD};font-size:22px;font-weight:800;letter-spacing:.22em;text-transform:uppercase;display:flex;align-items:center;gap:16px}}
    .eyebrow:before{{content:"";width:40px;height:2px;background:{GOLD}}}
    h1{{position:absolute;left:84px;top:190px;margin:0;font-family:Fraunces,serif;font-weight:400;font-size:132px;line-height:1.05;color:{CREAM};white-space:nowrap;font-variation-settings:"SOFT" 100,"WONK" 1,"opsz" 144}}
    p{{position:absolute;left:90px;top:350px;margin:0;color:#EADBD3;font-size:36px;font-weight:600}}
    .outline{{position:absolute;right:90px;top:115px;width:400px;height:400px}}
    .outline path{{fill:rgba(233,205,143,.08);stroke:{GOLD};stroke-width:2.4;stroke-linejoin:round;vector-effect:non-scaling-stroke}}
    .dom{{position:absolute;left:90px;bottom:62px;display:flex;align-items:center;gap:14px;color:{CREAM};font-size:26px;font-weight:700}}
    .dom svg{{width:30px;height:30px}}
    </style></head><body><div class="glow"></div>
    <div class="eyebrow">State profile</div>
    <h1 id="n">{name}</h1>
    <p id="t">Midwifery laws in plain words</p>
    <svg class="outline" viewBox="0 0 400 400"><path d="{v["d"]}"/></svg>
    <div class="dom">{star_svg(color=GOLD)}statesofmidwifery.com</div>
    <script>/* shrink long names so they never reach the outline */
    const h=document.getElementById("n");let s=132;while(h.scrollWidth>540&&s>60){{s-=4;h.style.fontSize=s+"px"}}
    </script></body></html>'''

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        async def shot(html, path, w, h, scale=1):
            pg = await b.new_page(viewport={"width": w, "height": h}, device_scale_factor=scale)
            await pg.set_content(f'<!doctype html><html><head><style>html,body{{margin:0;background:transparent}}svg{{display:block}}</style></head><body>{html}</body></html>' if html.startswith("<svg") else html, wait_until="networkidle")
            await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(300)
            await pg.screenshot(path=str(path), omit_background=True, clip={"x":0,"y":0,"width":w,"height":h})
            await pg.close()
        def sized(svg, w, h): return svg.replace("<svg ", f'<svg width="{w}" height="{h}" ', 1)
        await shot(sized(fav32, 32, 32), BR/"favicon-32.png", 32, 32)
        await shot(sized(fav16, 16, 16), BR/"favicon-16.png", 16, 16)
        await shot(sized(fav32, 48, 48), BR/"favicon-48.png", 48, 48)
        await shot(sized(touch, 180, 180), BR/"apple-touch-icon.png", 180, 180)
        await shot(sized(fav32, 512, 512), BR/"icon-512.png", 512, 512)
        await shot(og_default(), OG/"og-default.png", 1200, 630)
        for n in STATES:
            await shot(og_state(n), OG/f"og-{FINE[n]['abbr']}.png", 1200, 630)
        await b.close()
    # .ico with real 16 (4-point) + 32 + 48 bitmaps
    i16, i32, i48 = (Image.open(BR/f"favicon-{s}.png").convert("RGBA") for s in (16, 32, 48))
    i48.save(BR/"favicon.ico", format="ICO", sizes=[(16,16),(32,32),(48,48)], append_images=[i16, i32])
asyncio.run(main())
print("done")
