from pathlib import Path
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright
import base64,os,sys,json,hashlib,time,re

PIN='d47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b'
src=Path(sys.argv[1]).read_bytes()
pin=hashlib.sha256(src).hexdigest()
assert pin==os.getenv('A03_PIN',PIN), pin
out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
marker=re.compile(rb'\}\)\(\);\n{3,5}</script>\n<script id="v246HeroicHomeLayout">')
assert len(list(marker.finditer(src)))==1
insert=Path(__file__).with_name('natural-a03.js').read_bytes()
doc=marker.sub(lambda match: insert+match.group(),src,count=1)
hook=b'  const sprite=window.AFNewMinions.draw(u,ctx,elapsed,x,y,px);'
assert doc.count(hook)==1
doc=doc.replace(hook,hook+b'\n  window.qaA03Natural?.observeBody(u,sprite);',1)
del src
class HTTP(BaseHTTPRequestHandler):
    def log_message(self,*args): pass
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-Type','text/html;charset=utf-8')
        self.end_headers()
        try: self.wfile.write(doc)
        except BrokenPipeError: pass
server=ThreadingHTTPServer(('127.0.0.1',0),HTTP)
Thread(target=server.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{server.server_port}/'
T='afn_toprak_yarici'
summary={'sha256':pin,'runs':{}}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'),
                        args=['--no-sandbox','--disable-dev-shm-usage'])
    for width in map(int,os.getenv('WIDTHS','740,800').split(',')):
        c=b.new_context(viewport={'width':width,'height':360},is_mobile=True,has_touch=True)
        c.add_init_script("""localStorage.setItem('afpFtueOffV1','1');
            window.__afSeed=88863;let s=88863;Math.random=()=>((s=Math.imul(s,1664525)+1013904223>>>0)/4294967296);""")
        c.route('**/*',lambda r:r.continue_() if r.request.url.startswith(url) else r.abort())
        page=c.new_page(); errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
        page.goto(url,wait_until='load',timeout=90000)
        page.wait_for_function('window.afp309BootReady&&window.qaA03Natural')
        guest=page.locator('button[data-act=guest]').first
        guest.tap();guest.wait_for(state='hidden')
        prep=page.evaluate('qaA03Natural.start()')
        print(width,'prep',prep,flush=True)
        assert prep.get('playing') and T in prep['deck'] and T in prep['liveDeck']
        page.wait_for_function('window.__AFPBattleSceneArtReady===true',timeout=30000)
        start=time.monotonic(); attempts=[]
        limit=float(os.getenv('TIME_LIMIT','85'))
        for n in range(220):
            status=page.evaluate('qaA03Natural.status()')
            if status['done'] is not None or (status['exits'] and status['label'] and os.getenv('STOP_AT_LABEL','0')=='1'): break
            if time.monotonic()-start>limit: break
            a=page.locator(f'#battleRoster .battlePick[data-hero-type="{T}"]:visible').first
            other=page.locator('#battleRoster .battlePick.energy-ready:visible').first
            # If A03 is already in view, save its natural required energy.
            if a.count() and status['energy'][1]>=prep['cost']:
                card=a if 'energy-ready' in (a.get_attribute('class') or '') else None
            else:
                card=other if other.count() else None
            spawns=status['events']
            if card is not None and (rect:=card.bounding_box(timeout=1500)):
                lane=(min((1,0,2),key=lambda i:status['enemyFront'][i]) if card is a else (len(attempts)+1)%3)
                x=rect['x']+rect['width']/2;y=rect['y']+rect['height']/2
                token=card.get_attribute('data-hero-type')
                page.mouse.move(x,y);page.mouse.down();page.mouse.move(width*(.50 if card is a else .39),status['laneY'][lane],steps=9);page.mouse.up()
                attempts.append([round(status['t'],2),token,lane])
            page.wait_for_timeout(360)
        status=page.evaluate('qaA03Natural.status()')
        trace=page.evaluate('qaA03Natural.report()')
        pictures=trace.pop('pictures')
        for key,value in pictures.items():(out/f'{width}-{key}.webp').write_bytes(base64.b64decode(value.split(',',1)[1]))
        page.screenshot(path=out/f'{width}-result.png')
        summary['runs'][width]={'prep':prep,'status':status,'attempts':attempts,'errors':errors,'pictures':sorted(pictures)}
        (out/f'{width}-trace.json').write_text(json.dumps(trace,separators=(',',':')))
        (out/'result.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2))
        print(width,'status',status,'frames',len(trace['frames']),'hits',trace['hits'],'errors',errors,flush=True)
        c.close()
    b.close()
