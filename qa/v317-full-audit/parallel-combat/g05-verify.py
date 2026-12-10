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
doc=src.replace(marker,(here/'g05-fixture.js').read_bytes()+marker)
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
  p.wait_for_function('window.afp309BootReady===true&&window.qaG01G02')
  guest=p.locator('button[data-act=guest]').first;guest.tap();guest.wait_for(state='hidden')
  p.evaluate('qaG01G02.start()');p.wait_for_function('qaG01G02.ready()',timeout=35000)
  for t in ('ally',):
   for l in (1,):
    k=f'{w}-{t}-{l}'
    p.evaluate('a=>qaG01G02.setup(...a)',[t,l,4225,1.10 if os.getenv('STAGGER') else .12])
    p.wait_for_function('qaG01G02.readyPair()',timeout=30000)
    tr,pic=p.evaluate("""()=>{const r=[],p=[];let normal=0,special=0;for(let i=0;i<112;i++){const n=qaG01G02.step();r.push(n);
       if([3,18,28,45,46,47,49,50,51,52,58,63,64,69,71].includes(i)||n.log.some(x=>x[2]==='hit')&&normal++<2||n.log.some(x=>x[2]==='af285Physical')&&special++<2||n.phase===1&&r.at(-2)?.phase===0)p.push([i,qaG01G02.shot()]);}
       return [r,p]} """)
    for i,im in pic:(out/f'{k}-{i}.webp').write_bytes(b64decode(im.split(',')[1]))
    res['rows'][k]=tr
    assert not errors and all(r['bounds'] and not r['err'] for r in tr),(k,errors,[i for i,r in enumerate(tr) if not r['bounds']][:4])
    assert any(r['phase']==3 for r in tr) and any(e[2]=='af285Physical' for r in tr for e in r['log']) and any(e[2]=='hit' for r in tr for e in r['log']),k
  cx.close()
 b.close()
(out/'trace.json').write_text(json.dumps(res,separators=(',',':')))
