import os
# 使用手冊截圖：python3 tools/manshots.py（需先在專案根目錄開 http.server 8765）
import asyncio, sys
from playwright.async_api import async_playwright
SH = [
 ('river', "go('river')", 900),
 ('event', "(function(){var e=document.querySelector('#app .ev,#app [onclick^=showEv]');if(e)e.click()})()", 500),
 ('eras', "shut();go('eras')", 600),
 ('era', "go('era',7)", 600),
 ('unit', "go('u','7-2')", 1500),
 ('unitbtn', "(function(){var b=document.querySelector('#app button[onclick^=quiz]');if(b)b.scrollIntoView({block:'center'})})()", 400),
 ('quiz', "quiz()", 400),
 ('quiz2', "qPick(0)", 300),
 ('hl', "shut();(function(){var m=document.querySelectorAll('#read .ms')[2];m.scrollIntoView({block:'center'});m.click()})()", 500),
 ('people', "shut();go('people')", 600),
 ('person', "showP(41)", 300),
 ('emp', "shut();go('emp')", 600),
 ('emp2', "(function(){document.querySelector('.stt').scrollIntoView({block:'start'});window.scrollBy(0,-120)})()", 400),
 ('emp3', "showSt(0)", 300),
 ('maps', "shut();go('maps')", 900),
 ('map', "go('map','paul2')", 900),
 ('map2', "mapSel(3,1)", 500),
 ('card', "shut();location.hash='#/u/7-2'", 1200),
 ('card', "cardU()", 700),
 ('today', "shut();go('today','10-31')", 600),
 ('proph', "go('proph')", 800),
 ('year', "go('year',-538)", 800),
 ('search', "go('search')", 500),
 ('me', "go('me')", 600),
]
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        XL = [a for a in sys.argv[1:] if a in ('ja', 'ko', 'id', 'ceb')]   # python3 tools/manshots.py ja ko id ceb：只拍這幾種語言
        ALLB = [('http://localhost:8765/', 'img/man/'), ('http://localhost:8765/sc/', 'sc/img/man/'), ('http://localhost:8765/en/', 'en/img/man/')][(2 if 'en' in sys.argv[1:] else 0):]
        if XL: ALLB = [('http://localhost:8765/%s/' % a, '%s/img/man/' % a) for a in XL]
        for base, out in ALLB:
            os.makedirs(out, exist_ok=True)
            cx = await b.new_context(viewport={'width': 390, 'height': 720}, device_scale_factor=2)
            pg = await cx.new_page()
            await pg.goto(base); await pg.wait_for_timeout(3500)
            await pg.screenshot(path=out + 'splash.jpg', type='jpeg', quality=72)
            await pg.evaluate("document.querySelector('#splash button').click()") if XL else await pg.get_by_text('Enter' if '/en/' in base else ('进入' if '/sc/' in base else '進入'), exact=True).click(); await pg.wait_for_timeout(800)
            for name, js, w in SH:
                await pg.evaluate(js); await pg.wait_for_timeout(w)
                await pg.screenshot(path=out + name + '.jpg', type='jpeg', quality=72)
            await cx.close()
        await b.close()
asyncio.run(main())
