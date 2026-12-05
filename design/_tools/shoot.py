import asyncio, pathlib, sys
from playwright.async_api import async_playwright
D = pathlib.Path(__file__).resolve().parent.parent
PAGES = sys.argv[1:] or ["index", "florida"]
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        for name in PAGES:
            for label, w, h, scale, mobile in [("desktop-1280",1280,800,1,False),("iphone-390",390,844,3,True)]:
                ctx = await b.new_context(viewport={"width":w,"height":h}, device_scale_factor=scale, is_mobile=mobile, has_touch=mobile)
                pg = await ctx.new_page()
                await pg.goto((D/f"{name}.html").as_uri(), wait_until="networkidle")
                await pg.evaluate("document.fonts.ready")
                await pg.wait_for_timeout(500)
                await pg.screenshot(path=str(D/"screenshots"/f"{name}-{label}.png"), full_page=True)
                await pg.screenshot(path=str(D/"screenshots"/f"{name}-{label}-top.png"))
                await ctx.close()
                print("shot", name, label)
        await b.close()
asyncio.run(main())
