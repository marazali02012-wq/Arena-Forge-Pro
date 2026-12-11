"""Four complete game pages against the isolated team pilot. No production endpoint."""
import asyncio
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import os
from pathlib import Path
import sys
from threading import Thread
from playwright.async_api import async_playwright

M01 = 'af37_kilicli_asker'
DECK = [M01, 'af37_agir_zirhli', 'af37_alev_muhafizi', 'af37_alev_silahcisi',
        'af37_altin_muhafiz', 'af37_arbaletci', 'af37_ates_buyucusu',
        'af37_ates_elementali', 'af37_buz_elementali', 'af37_buz_muhafizi',
        'af37_buz_sovalyesi', 'af37_cuce_savasci']


async def main(path, endpoint, tokens):
    raw = Path(path).read_bytes()

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *_):
            pass

        def do_GET(self):
            if self.path != '/':
                self.send_error(404)
                return
            self.send_response(200)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.send_header('Content-Length', str(len(raw)))
            self.end_headers()
            self.wfile.write(raw)

    with ThreadingHTTPServer(('127.0.0.1', 0), Handler) as server:
        Thread(target=server.serve_forever, daemon=True).start()
        origin = f'http://127.0.0.1:{server.server_port}/'
        errors = []
        async with async_playwright() as pw:
            browser = await pw.chromium.launch(executable_path=os.environ.get('CHROMIUM', '/usr/bin/chromium'),
                                               args=['--disable-dev-shm-usage','--proxy-server=127.0.0.1:9','--proxy-bypass-list=127.0.0.1'])
            pages = []
            balances = []
            for i, token in enumerate(tokens):
                cx = await browser.new_context(viewport={'width':740 if i%2==0 else 800,'height':360},service_workers='block')
                await cx.route('**/*', lambda route: route.continue_() if route.request.url == origin or route.request.url.startswith(('data:', 'blob:')) else route.abort())
                await cx.add_init_script("""window.__qaSockets=[];
                  window.WebSocket=new Proxy(WebSocket,{construct(target,args){
                    if(!args[0].startsWith('ws://127.0.0.1:'))throw Error('nonlocal_socket');
                    const ws=new target(...args);__qaSockets.push(ws);return ws;
                  }});
                  localStorage.setItem('afpFtueOffV1','1');
                  """)
                p = await cx.new_page()
                p.on('pageerror', lambda e: errors.append(str(e)))
                await p.goto(origin, wait_until='load', timeout=55000)
                await p.wait_for_function('window.afp309BootReady===true')
                guest=p.locator('button[data-act=guest]').first
                if await guest.is_visible():
                    await guest.click()
                await p.wait_for_function('window.AFPHomeV207.state().visible')
                assert await p.evaluate("typeof AFPColossusGameViewQA==='object'"), errors
                await p.evaluate("""({endpoint,token,seat,deck})=>{
                  for(const card of deck) profile.unlocked[card]=true;
                  preparedDeckTypes=deck.slice();
                  AFPColossusGameViewQA.start({endpoint,token,roomId:'wire-pilot',seat,deck,seed:1});
                }""",{'endpoint':endpoint,'token':token,'seat':i+1,'deck':DECK})
                pages.append(p)
                balances.append(await p.evaluate('()=>[profile.trophies,profile.credits]'))
            await asyncio.gather(*(p.wait_for_function('AFPColossusGameViewQA.status()?.playing',timeout=12000) for p in pages))
            for i,p in enumerate(pages):
                await p.locator('#hud.battle-live:not(.hide)').wait_for()
                if i==1:
                    await pages[3].evaluate("__qaSockets[0].close(4000,'qa disconnect')")
                    await pages[3].wait_for_function("AFPColossusGameViewQA.status().rejoins===1",timeout=8000)
                card=p.locator(f'#battleRoster .battlePick[data-hero-type="{M01}"].energy-ready')
                try:
                    rect=await card.bounding_box(timeout=6000)
                except Exception:
                    print(await p.evaluate("""()=>({status:AFPColossusGameViewQA.status(),
                      cards:[...document.querySelectorAll('#battleRoster .battlePick')].map(b=>[b.dataset.heroType,b.className])})"""),errors,flush=True)
                    raise
                assert rect
                lane=i%2
                target=await p.evaluate("lane=>({x:innerWidth*.37,y:__AFP295Debug.snap().lanes[lane]})",lane)
                x,y=rect['x']+rect['width']/2,rect['y']+rect['height']/2
                await p.mouse.move(x,y)
                await p.mouse.down()
                await p.mouse.move(target['x'],target['y'],steps=9)
                await p.mouse.up()
                await p.wait_for_function('n=>AFPColossusGameViewQA.status().view.sequence>=n',arg=i+1,timeout=8000)
                if i==0:
                    await asyncio.gather(*(q.wait_for_function("AFPColossusGameViewQA.status().engineUnits.length>0") for q in pages))
            await asyncio.gather(*(p.wait_for_function('AFPColossusGameViewQA.status().view.result',timeout=35000) for p in pages))
            views=await asyncio.gather(*(p.evaluate('AFPColossusGameViewQA.status()') for p in pages))
            assert not errors, errors
            assert all(s['error'] is None for s in views), views
            assert [s['view']['seat'] for s in views]==[1,2,3,4]
            assert len({s['view']['fingerprint'] for s in views})==1
            assert [s['view']['result']['outcome'] for s in views]==['win','win','loss','loss']
            assert views[3]['rejoins']==1
            assert all(s['terminalFrames']==1 and s['bossDamaged'] for s in views)
            titles=await asyncio.gather(*(p.locator('#endTitle').inner_text() for p in pages))
            assert all('ZAFER' in t for t in titles[:2]) and all(t=='ÜSSÜN DÜŞTÜ' for t in titles[2:]),titles
            assert [await p.evaluate('()=>[profile.trophies,profile.credits]') for p in pages]==balances
            print(json.dumps({'outcomes':[s['view']['result']['outcome'] for s in views],
                              'titles':titles,'rejoins':views[3]['rejoins'],
                              'fingerprint':views[0]['view']['fingerprint'],'scope':'four_full_browser_pages_m01_loopback'}))
            await browser.close()
        server.shutdown()


if __name__=='__main__':
    asyncio.run(main(sys.argv[1],sys.argv[2],json.loads(sys.argv[3])))
