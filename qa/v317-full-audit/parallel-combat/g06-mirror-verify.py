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
doc=src.replace(marker,(here/'g06-mirror-fixture.js').read_bytes()+marker)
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
 width=int(os.environ.get('QA_WIDTH', '740'))
 def page():
  cx=b.new_context(viewport={'width':width,'height':360},has_touch=True,is_mobile=True)
  cx.route('**/*',lambda r:r.continue_() if r.request.url.startswith(url) else r.abort())
  cx.add_init_script("localStorage.setItem('afpFtueOffV1','1')")
  p=cx.new_page();p.goto(url,wait_until='load',timeout=90000)
  p.wait_for_function('window.afp309BootReady===true&&window.qaG01G02')
  g=p.locator('button[data-act=guest]').first;g.tap();g.wait_for(state='hidden')
  p.evaluate('qaG01G02.start()');p.wait_for_function('qaG01G02.ready()',timeout=35000)
  return cx,p
 hcx,h=page();rcx,r=page()
 h.evaluate("qaG01G02.setup('ally',1,4225,.12); qaG01G02.netHost()")
 h.wait_for_function('qaG01G02.readyPair()',timeout=30000)
 r.evaluate('qaG01G02.netRemote()')
 src=h.evaluate("""()=>{const r=[];for(let j=0;j<49;j++){const s=qaG01G02.step();r.push([j,s.ts,s.a.hp,s.b.hp,s.a.x,s.b.x,qaG01G02.snapshot(),s.socket.frozen]);}return r}""")
 res['rows']=[]
 for j,elapsed,ah,bh,ax,bx,s,host in src:
  s=json.loads(json.dumps(s))
  q=r.evaluate('s=>qaG01G02.mirror(s)',s)
  if j in (27,36,39,42):
   dat=r.evaluate('qaG01G02.shot()');(out/f'view-{j}.webp').write_bytes(b64decode(dat.split(',')[1]))
  assert q['ok'],(j,q)
  res['rows'].append({'i':j,'time':elapsed,'host':[ah,bh,ax,bx],'hostFrozen':host,'fx':[f for f in s['af285Fx'] if f['k']=='scout_arrow'],'client':q})
 double=r.evaluate('s=>qaG01G02.mirror(s)',src[-1][6])
 res['reapplied']=double['ok'];assert not double['ok']
 (out/'trace.json').write_text(json.dumps(res))
 hcx.close();rcx.close();b.close()
