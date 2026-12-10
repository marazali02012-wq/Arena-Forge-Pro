from pathlib import Path
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright
import os,sys,json,hashlib,time
src=Path(sys.argv[1]).read_bytes()
pin=hashlib.sha256(src).hexdigest()
assert pin==sys.argv[2]
out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
mark=b'})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">'
assert src.count(mark)==1
doc=src.replace(mark,Path(__file__).with_name('shared-natural-fixture.js').read_bytes()+mark)
class H(BaseHTTPRequestHandler):
 def log_message(self,*_):pass
 def do_GET(self):
  self.send_response(200);self.send_header("Content-Type","text/html;charset=utf-8");self.end_headers()
  try:self.wfile.write(doc)
  except BrokenPipeError:pass
s=ThreadingHTTPServer(('127.0.0.1',0),H);Thread(target=s.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{s.server_port}/'
summary={'sha':pin,'rows':{}}
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROMIUM'],args=['--no-sandbox','--disable-dev-shm-usage'])
 clients=[]
 for w in map(int,os.getenv('QA_WIDTHS','740,800').split(',')):
  c=b.new_context(viewport={'width':w,'height':360},is_mobile=True,has_touch=True)
  c.route('**/*',lambda r:r.continue_() if r.request.url.startswith(url) else r.abort())
  c.add_init_script("localStorage.setItem('afpFtueOffV1','1')")
  p=c.new_page();errors=[];p.on('pageerror',lambda e,errs=errors:errs.append(str(e)))
  p.goto(url,wait_until='load',timeout=90000)
  p.wait_for_function("window.afp309BootReady&&window.qaSharedNatural")
  g=p.locator('button[data-act=guest]').first;g.tap();g.wait_for(state='hidden')
  clients.append((c,p,w,errors))
 for c,p,w,errors in clients:
  p.evaluate('qaSharedNatural.start()')
  p.wait_for_function('qaSharedNatural.state().s.playing',timeout=20000)
  p.wait_for_function('window.__AFPBattleSceneArtReady===true',timeout=30000)
  before=p.evaluate("()=>{const p=__AFP171Bridge.getProfile();return [p.wins||0,p.losses||0,p.trophies||0]}")
  start=time.monotonic();attempts=0;seen=set();snap=[]
  while time.monotonic()-start<195:
   q=p.evaluate('qaSharedNatural.state()')
   if q['ends']:break
   l=next((i for i in (0,1,2) if i not in seen),0)
   card=p.locator('#battleRoster .battlePick.energy-ready:visible').first
   if card.count() and (rect:=card.bounding_box(timeout=1500)):
    x=rect['x']+rect['width']/2;y=rect['y']+rect['height']/2
    p.mouse.move(x,y);p.mouse.down();p.mouse.move(w*.38,q['s']['lanes'][l],steps=9);p.mouse.up()
    attempts+=1
    z=p.evaluate('qaSharedNatural.state()')
    actual={ev[2] for ev in z['ev']}
    if actual-seen:
     for n in actual-seen:p.screenshot(path=out/f'{w}-lane{n}.png')
     seen=actual
   if len(snap)%20==0:print(w,round(q['clock'],1),q['health'],len(q['ev']),seen,flush=True)
   snap.append([q['clock'],q['health'],len(q['ev']),q['paints'],q['peak']])
   p.wait_for_timeout(520)
  p.wait_for_timeout(1400)
  end=p.evaluate('qaSharedNatural.state()');p.screenshot(path=out/f'{w}-outcome.png')
  after=p.evaluate("()=>{const p=__AFP171Bridge.getProfile();return [p.wins||0,p.losses||0,p.trophies||0]}")
  summary['rows'][w]={'attempts':attempts,'lanes':sorted(seen),'timeline':snap,'end':end,'errors':errors,'totals':[before,after]}
  (out/'result.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2))
  print(w,'result',end['ends'],'spawns',len(end['ev']),'lanes',seen,'errors',errors,flush=True)
  c.close()
 b.close()
