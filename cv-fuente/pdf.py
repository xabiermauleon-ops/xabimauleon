import asyncio, pathlib
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/opt/pw-browsers/chromium-1243/chrome-linux64/chrome", args=["--no-sandbox"])
        pg = await b.new_page()
        await pg.goto("file:///home/claude/cv/fuente/cv.html"); await pg.wait_for_timeout(900)
        await pg.pdf(path="/home/claude/cv/fuente/Xabier-Mauleon-CV.pdf",
                     prefer_css_page_size=True, print_background=True)
        await b.close()
asyncio.run(main())
