"""Builds screenshots/brand-sheet.png (a preview of the brand assets)."""
import asyncio, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from brand import *
from playwright.async_api import async_playwright
D = pathlib.Path(__file__).resolve().parent.parent
B = "../assets/brand/"; O = "../assets/og/"
html = f'''<!doctype html><html><head>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght,SOFT,WONK@0,9..144,300..700,0..100,0..1;1,9..144,300..700,0..100,0..1&family=Nunito+Sans:opsz,wght@6..12,400..800&display=swap" rel="stylesheet">
<style>
body{{margin:0;background:#FBF4EA;font-family:"Nunito Sans",sans-serif;color:#2E2028;width:1400px}}
.wrap{{padding:48px 56px}}
h1{{font-family:Fraunces,serif;font-weight:500;color:#3E1D3A;font-size:40px;margin:0 0 6px}}
.sub{{color:#5A4652;margin:0 0 32px}}
h2{{font-family:Fraunces,serif;font-weight:500;color:#3E1D3A;font-size:22px;margin:0 0 14px}}
.row{{display:flex;gap:28px;align-items:flex-start;margin-bottom:40px;flex-wrap:wrap}}
.card{{background:#FFFBF5;border:1px solid #EFDDC6;border-radius:18px;padding:20px 22px}}
.cap{{font-size:13px;color:#5A4652;margin-top:10px}}
.px{{image-rendering:pixelated}}
.header{{background:#3E1D3A;border-radius:12px;padding:18px 26px;display:flex;align-items:center;gap:14px;color:#FBF4EA;font-family:Fraunces,serif;font-size:30px}}
.header svg{{width:44px;height:44px}}
.tab{{display:inline-flex;align-items:center;gap:8px;background:#fff;border:1px solid #ddd;border-radius:8px 8px 0 0;padding:7px 14px;font:13px system-ui;color:#333}}
.tabs{{background:#DEE1E6;padding:8px 10px 0;border-radius:10px 10px 0 0;display:flex;gap:6px}}
.tab.dark{{background:#35363A;color:#eee;border-color:#35363A}}
.tabs.dark{{background:#202124}}
.og{{width:600px;border-radius:12px;box-shadow:0 8px 24px -10px rgba(62,29,58,.4)}}
</style></head><body><div class="wrap">
<h1>States of Midwifery · brand assets</h1><p class="sub">Solid Ohio Star mark · Nov 14, 2026 · preview sheet</p>
<h2>Logo</h2>
<div class="row"><div class="card"><div class="header">{star_svg(color=GOLD)}States of Midwifery</div><div class="cap">Header lockup (solid gold star + Fraunces wordmark on plum)</div></div>
<div class="card"><div style="background:#3E1D3A;border-radius:12px;padding:24px;display:flex;gap:28px;align-items:end">{star_svg(color=GOLD).replace('<svg ','<svg style="width:120px;height:120px" ')}{star_svg(color=GOLD).replace('<svg ','<svg style="width:30px;height:30px" ')}{star_svg(color=GOLD).replace('<svg ','<svg style="width:20px;height:20px" ')}</div><div class="cap">Star alone at 120, 30 and 20 px</div></div></div>
<h2>Favicon</h2>
<div class="row">
<div class="card"><img class="px" src="{B}favicon-32.png" width="256" height="256"><div class="cap">favicon-32.png, enlarged 8×</div></div>
<div class="card"><img class="px" src="{B}favicon-16.png" width="256" height="256"><div class="cap">favicon-16.png (4-point star), enlarged 16×</div></div>
<div class="card"><img class="px" src="{B}favicon-16-8pt-test.png" width="128" height="128"><div class="cap">For comparison: the 8-point<br>star at 16 px (not used), 8×</div></div>
<div class="card"><div style="display:flex;gap:18px;align-items:center"><img src="{B}favicon-32.png" width="32" height="32"><img src="{B}favicon-16.png" width="16" height="16"><img src="{B}favicon-16-8pt-test.png" width="16" height="16"></div><div class="cap">Actual size: 32 · 16 (4-point) · 16 (8-point, not used)</div>
<div style="margin-top:16px" class="tabs"><span class="tab"><img src="{B}favicon-16.png" width="16" height="16">States of Midwifery</span><span class="tab" style="background:#F1F3F4">Another tab</span></div>
<div style="margin-top:10px" class="tabs dark"><span class="tab dark"><img src="{B}favicon-16.png" width="16" height="16">States of Midwifery</span></div><div class="cap">In a browser tab, light and dark (actual size)</div></div>
</div>
<h2>Apple touch icon (iPhone home screen)</h2>
<div class="row"><div class="card"><img src="{B}apple-touch-icon.png" width="180" height="180"><div class="cap">apple-touch-icon.png, actual 180 px</div></div>
<div class="card"><img src="{B}apple-touch-icon.png" width="60" height="60" style="border-radius:13px"><div class="cap">As iOS shows it on a<br>home screen (rounded, ~60 pt)</div></div></div>
<h2>Social share cards (1200 × 630, shown at half size)</h2>
<div class="row"><div><img class="og" src="{O}og-default.png"><div class="cap">og-default.png (homepage and glossary)</div></div>
<div><img class="og" src="{O}og-FL.png"><div class="cap">og-FL.png (Florida page)</div></div></div>
</div></body></html>'''
(D/"screenshots"/"_brand-sheet.html").write_text(html)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={"width": 1400, "height": 900})
        # comparison render: 8-point star at 16 px
        fav = (D/"assets"/"brand"/"favicon.svg").read_text().replace("<svg ", '<svg width="16" height="16" ', 1)
        await pg.set_content(f'<body style="margin:0">{fav}</body>'); await pg.screenshot(path=str(D/"assets"/"brand"/"favicon-16-8pt-test.png"), clip={"x":0,"y":0,"width":16,"height":16}, omit_background=True)
        await pg.goto((D/"screenshots"/"_brand-sheet.html").as_uri(), wait_until="networkidle")
        await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(400)
        await pg.screenshot(path=str(D/"screenshots"/"brand-sheet.png"), full_page=True)
        await b.close()
asyncio.run(main())
