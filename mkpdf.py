import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(channel='chrome'); pg=await b.new_page()
        await pg.goto('file://'+str(__import__('pathlib').Path(__file__).parent/'out/laudo-modelo.html')+''); await pg.wait_for_timeout(800)
        ov=await pg.evaluate("""[...document.querySelectorAll('.pg')].map((s,i)=>{const r=s.getBoundingClientRect();const ft=s.querySelector('.ft').getBoundingClientRect().top;let m=0;s.querySelectorAll('table,ul,.ass,.grid3,.campos,.sig4,.prl,.capl,p.lead').forEach(e=>{m=Math.max(m,e.getBoundingClientRect().bottom)});return [i+1,Math.round(ft-m)]})""")
        print('folga (px até rodapé):',ov)
        await pg.pdf(path='out/MENSURA-Modelo-Laudo-Vistoria-Entrega.pdf',format='A4',print_background=True,margin={'top':'0','bottom':'0','left':'0','right':'0'})
        await b.close()
asyncio.run(main())
