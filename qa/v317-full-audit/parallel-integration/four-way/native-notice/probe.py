from pathlib import Path
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright
from base64 import b64decode
import os,sys,json,hashlib
here=Path(__file__).parent
src=Path(sys.argv[1]).read_bytes(); out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
marker=b'})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">'
assert src.count(marker)==1
doc=src.replace(marker,(here/'g12-stress.js').read_bytes()+marker)
class H(BaseHTTPRequestHandler):
 def log_message(self,*_):pass
 def do_GET(self):
  self.send_response(200);self.send_header('Content-Type','text/html;charset=utf-8');self.end_headers()
  try:self.wfile.write(doc)
  except BrokenPipeError:pass
sv=ThreadingHTTPServer(('127.0.0.1',0),H);Thread(target=sv.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{sv.server_port}/'
res={'sha':hashlib.sha256(src).hexdigest(),'rows':{}}
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROMIUM'],args=['--no-sandbox','--disable-dev-shm-usage'])
 for w in ((740,) if os.getenv('QUICK') else (740,800)):
  cx=b.new_context(viewport={'width':w,'height':360},has_touch=True,is_mobile=True)
  cx.route('**/*',lambda r:r.continue_() if r.request.url.startswith(url) else r.abort())
  cx.add_init_script("localStorage.setItem('afpFtueOffV1','1')")
  p=cx.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  p.goto(url,wait_until='load',timeout=90000)
  p.wait_for_function('window.afp309BootReady===true&&window.qaG12')
  guest=p.locator('button[data-act=guest]').first;guest.tap();guest.wait_for(state='hidden')
  p.evaluate('qaG12.start()');p.wait_for_function('qaG12.ready()',timeout=35000)
  for wide,crowded in ((True,True),):
   k=f'{w}-{wide}-{crowded}'
   p.evaluate('a=>qaG12.setup(...a)',[wide,crowded])
   tr=[];pic=[]
   for i in range(64):
    t=p.evaluate('qaG12.step()');tr.append(t)
    if i>=17 and t['rec'] and any(x[0]=='ALT' for x in t['labels']) and len(pic)<1:
     pic.append((i,p.evaluate('qaG12.shot()')))
     p.screenshot(path=out/f'{k}-both.png')
   for i,im in pic:(out/f'{k}-{i}.webp').write_bytes(b64decode(im.split(',')[1]))
   res['rows'][k]=tr
   assert not errors and not any(a['err'] for a in tr),(k,errors)
   print(k,'calls',sum(len(x['rec']) for x in tr),'overlaps',sum(a['overlap'] for x in tr for a in x['rec']),flush=True)
  cx.close()
 b.close()
(out/'trace.json').write_text(json.dumps(res,separators=(',',':')))
