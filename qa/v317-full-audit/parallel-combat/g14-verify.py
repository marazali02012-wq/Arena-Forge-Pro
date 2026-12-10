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
doc=src.replace(marker,(here/'g14-fixture.js').read_bytes()+marker)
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
  for t in (('ally',) if os.getenv('QUICK') else ('ally','enemy')):
   for l in range(3):
    k=f'{w}-{t}-{l}'
    p.evaluate('a=>qaG01G02.setup(...a)',[t,l,4225])
    p.wait_for_function('qaG01G02.readyPair()',timeout=30000)
    tr=p.evaluate("""()=>Array.from({length:24},()=>qaG01G02.step())""")
    probes={}
    for mode in ('stock','without','duplicate'):
     result=p.evaluate('m=>qaG01G02.probe(m)',mode)
     (out/f'{k}-{mode}.webp').write_bytes(b64decode(result.pop('img').split(',')[1]));probes[mode]=result['sample']
    res['rows'][k]={'trace':tr,'probes':probes}
    assert not errors and not any(a['err'] for a in tr),errors
    expected=[[701,'rig-canvas'],[702,'atlas-canvas']] if t=='ally' or tr[-1]['a']['x']<tr[-1]['b']['x'] else [[702,'atlas-canvas'],[701,'rig-canvas']]
    assert all(a['passes']==1 and len(a['alpha'])==2 and all(z[-1]==0 for z in a['alpha']) and len(a['paths'])==2 for a in tr),(k,tr[0])
    assert [len(probes[m]['alpha']) for m in ('stock','without','duplicate')]==[2,0,4],(k,probes)
    assert probes['duplicate']['alpha'][:2]==probes['duplicate']['alpha'][2:]==probes['stock']['alpha']
  cx.close()
 b.close()
(out/'trace.json').write_text(json.dumps(res,separators=(',',':')))
