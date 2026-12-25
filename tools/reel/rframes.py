import asyncio,os,shutil
from playwright.async_api import async_playwright
async def main():
    shutil.rmtree('frames',ignore_errors=True); os.makedirs('frames')
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--allow-file-access-from-files'])
        pg=await b.new_page(viewport={'width':1080,'height':1920})
        await pg.goto('file://'+os.path.abspath(os.environ.get('QUIZ','reel.html'))+''); await pg.wait_for_timeout(500)
        await pg.evaluate('document.fonts.ready')
        for i in range(420):
            await pg.evaluate(f'setT({i/30})')
            await pg.screenshot(path=f'frames/f{i:04d}.png')
        await b.close()
asyncio.run(main())
