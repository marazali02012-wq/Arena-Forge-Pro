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
doc=src.replace(marker,(here/'fixture.js').read_bytes()+marker)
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
 for w in (740,800):
  cx=b.new_context(viewport={'width':w,'height':360},has_touch=True,is_mobile=True)
  cx.route('**/*',lambda r:r.continue_() if r.request.url.startswith(url) else r.abort())
  cx.add_init_script("localStorage.setItem('afpFtueOffV1','1')")
  p=cx.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  p.goto(url,wait_until='load',timeout=90000)
  p.wait_for_function('window.afp309BootReady===true&&window.qaG18')
  guest=p.locator('button[data-act=guest]').first;guest.tap();guest.wait_for(state='hidden')
  p.evaluate('qaG18.start(false)');p.wait_for_function('qaG18.ready()',timeout=35000)
  for name,team,lane,active in [('empty',None,2,True),('enemy-lower','enemy',2,True),('ally-lower','ally',2,True),('enemy-upper','enemy',0,True),('enemy-center','enemy',1,True),('no-drag','enemy',2,False)]:
   k=f'{w}-{name}'
   r=p.evaluate('a=>qaG18.setup(...a)',[team,lane,active]);res['rows'][k]=r
   raw=p.evaluate('qaG18.pixels()')
   (out/f'{k}-canvas.png').write_bytes(b64decode(raw.split(',',1)[1]))
   if name in ('enemy-lower','enemy-upper','enemy-center'):p.screenshot(path=out/f'{k}-page.png')
   print(k,r['mode'],r['hasGL'],r['events'],flush=True)
  res['rows'][f'{w}-drop']=[p.evaluate('()=>{qaG18.setup(null,2,true);return qaG18.release(false)}'),p.evaluate('()=>{qaG18.setup(null,2,true);return qaG18.release(true)}')]
  assert not errors,errors
  cx.close()
 b.close()
(out/'trace.json').write_text(json.dumps(res,separators=(',',':')))
