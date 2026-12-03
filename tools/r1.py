import asyncio,sys,os
from playwright.async_api import async_playwright
async def main(names, d=os.environ.get('BD','build2'), o=os.environ.get('OD','out2')):
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--allow-file-access-from-files'])
        pg=await b.new_page(viewport={'width':1080,'height':1350})
        for n in names:
            await pg.goto('file://'+os.path.abspath(f'{d}/{n}.html')); await pg.wait_for_timeout(300)
            await pg.evaluate('document.fonts.ready'); await pg.screenshot(path=f'{o}/{n}.png')
        await b.close()
asyncio.run(main(sys.argv[1:]))
