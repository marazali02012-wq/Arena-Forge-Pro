import json, os, sys, time
from hashlib import sha256
from pathlib import Path
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright
raw=Path(sys.argv[1]).read_bytes()
assert sha256(raw).hexdigest()==sys.argv[2]
marker=b'})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">'
raw=raw.replace(b'\r\n',b'\n')
assert raw.count(marker)==1
doc=raw.replace(marker,Path('live-fixture.js').read_bytes()+marker)
class Server(BaseHTTPRequestHandler):
 def do_GET(self):
  self.send_response(200);self.send_header('Content-Type','text/html; charset=utf-8');self.end_headers();self.wfile.write(doc)
s=ThreadingHTTPServer(('127.0.0.1',0),Server);Thread(target=s.serve_forever,daemon=True).start()
out=[]
try:
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path=str(Path('browser/chrome-headless-shell-linux64/chrome-headless-shell').resolve()),args=['--no-sandbox'])
  page=b.new_page(viewport={'width':int(sys.argv[3]),'height':360})
  errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
  page.add_init_script("localStorage.setItem('afpFtueOffV1','1')")
  page.route('**/*',lambda r:r.continue_() if r.request.url.startswith('http://127.0.0.1:') else r.abort())
  page.goto(f'http://127.0.0.1:{s.server_port}',wait_until='load',timeout=80000)
  page.wait_for_function("window.afp309BootReady===true&&!!window.qaLocalStone",timeout=60000)
  page.locator('button[data-act="guest"]').first.click()
  page.locator('button[data-act="guest"]').first.wait_for(state='hidden')
  page.evaluate('qaLocalStone.begin()')
  page.wait_for_function("window.__AFPBattleSceneArtReady===true",timeout=30000)
  chosen=page.locator('.battlePick[data-hero-type=af37_tas_devi]').first
  chosen.wait_for(state='visible')
  box=chosen.bounding_box()
  dest=page.evaluate('lane=>qaLocalStone.target(lane)',int(sys.argv[5]))
  page.mouse.move(box['x']+box['width']/2,box['y']+box['height']/2);page.mouse.down();page.mouse.move(dest['x'],dest['y'],steps=16);page.mouse.up()
  page.wait_for_function('qaLocalStone.read().stone!==null',timeout=12000)
  page.screenshot(path=sys.argv[4]+'-deploy.png')
  started=time.monotonic()
  for i in range(800):
   a=page.evaluate('qaLocalStone.read()');out.append(a)
   if not a['playing'] and a['shown']:
    page.screenshot(path=sys.argv[4]+'-result.png')
    page.wait_for_timeout(3000)
    out.append(page.evaluate('qaLocalStone.read()'))
    page.screenshot(path=sys.argv[4]+'-result-settled.png')
    print('HUD',page.locator('[data-afqv=tp]').first.text_content(),flush=True)
    print('RESULT',out[-1],flush=True)
    break
   if i%30==0:print('PROGRESS',a,flush=True)
   page.wait_for_timeout(450)
  Path(sys.argv[4]+'.json').write_text(json.dumps({'trace':out,'errors':errors},indent=2))
  assert not errors and not any(a['error'] for a in out),errors
  stones=[a['stone'] for a in out if a['stone']]
  assert len(stones)>5 and max(x['x'] for x in stones)-min(x['x'] for x in stones)>.04
  assert any(x['rig']=='af317_tas_body_candidate' for x in stones)
  assert out[-1]['enemy']>0 and out[-1]['damage']>0,out[-1]
  assert not out[-1]['playing'] and out[-1]['shown'] and out[-1]['result'],out[-1]
  assert len(out[-1]['settlements'])==1 and out[-1]['settlements']==out[-2]['settlements'],out[-1]
  assert time.monotonic()-started>=out[-1]['t']-5,'simulation advanced faster than wall clock'
  b.close()
finally:s.shutdown()
