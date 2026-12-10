from pathlib import Path
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright
from base64 import b64decode
import os,sys,json,hashlib,re
here=Path(__file__).parent
src=Path(sys.argv[1]).read_bytes()
out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
sha=hashlib.sha256(src).hexdigest()
assert sha in ('0be1f941d3a0b38c77e9f0865f9e782530087061f9527f5baeee6029da8e2bd4','d159429acc5be36a690835a61e3078fb202228d044fbcb36a0536284ba33daa8')
doc=src
def add(old,text):
 global doc
 assert doc.count(old)==1,old
 doc=doc.replace(old,text+old,1)
marker=re.search(rb'\}\)\(\);\n{2,6}</script>\n<script id="v246HeroicHomeLayout">',src)
assert marker
add(marker.group(),(here/'threefx.js').read_bytes())
add(b'  ctx.save();let n;try{ctx.globalAlpha=.94;n=afM59Links(A,B,x,p,tw,lite,true);}',b" window.qaSameFX?.('hookFlight',u.uid,(B[0]-A[0])*d);\n")
add(b'  ctx.save();let n;try{ctx.globalAlpha=.88;n=afM59Links(A,B,s,p,tw,lite,false);}',b" window.qaSameFX?.('hookReel',u.uid,(B[0]-A[0])*d);\n")
add(b'  ctx.save();try{afM54Braid(at(from),at(end),p,.67,af285Lite(),.50);}',b" window.qaSameFX?.('puppetCast',u.uid,(B[0]-A[0])*d);\n")
add(b'  afM54Braid(A,B,q,Math.min(1,.78+q*.18)',b" window.qaSameFX?.('puppetPull',u.uid,(B[0]-A[0])*af285Dir(u));\n")
class H(BaseHTTPRequestHandler):
 def log_message(self,*_):pass
 def do_GET(self):
  self.send_response(200);self.send_header('Content-Type','text/html;charset=utf-8');self.end_headers()
  try:self.wfile.write(doc)
  except BrokenPipeError:pass
sv=ThreadingHTTPServer(('127.0.0.1',0),H);Thread(target=sv.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{sv.server_port}/'
res={'sha':sha,'rows':{}}
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROMIUM'],args=['--no-sandbox','--disable-dev-shm-usage'])
 for w,team in ((740,'ally'),(800,'enemy')):
  cx=b.new_context(viewport={'width':w,'height':360},has_touch=True,is_mobile=True)
  cx.route('**/*',lambda r:r.continue_() if r.request.url.startswith(url) else r.abort())
  cx.add_init_script("localStorage.setItem('afpFtueOffV1','1')")
  p=cx.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  p.goto(url,wait_until='load',timeout=90000)
  p.wait_for_function('window.afp309BootReady===true&&window.qaSharedFX')
  guest=p.locator('button[data-act=guest]').first;guest.tap();guest.wait_for(state='hidden')
  p.evaluate('qaSharedFX.start()');p.wait_for_function('qaSharedFX.ready()',timeout=35000)
  for scene in ('live','cut'):
   key=f'{w}-{team}-{scene}'
   p.evaluate('x=>qaSharedFX.setup(x)',team)
   tr,pics=p.evaluate("""s=>{const rows=[],pics={};for(let j=0;j<100;j++){
    const r=qaSharedFX.step(s);rows.push(r);
    const kinds=new Set(r.marks.map(e=>e[0]));
    const h=kinds.has('hookFlight')||kinds.has('hookReel');
    const q=kinds.has('puppetCast')||kinds.has('puppetPull');
    const g=kinds.has('gold');
    const put=(k,ok)=>{if(ok&&!pics[k])pics[k]=qaSharedFX.shot()}
    put('triple',h&&q&&g);put('hook-puppet',h&&q);put('gold-hook',g&&h);put('gold-puppet',g&&q);put('cut',r.cut);
   }return [rows,pics]}""",scene)
   assert not errors and not any(r['err'] for r in tr),(key,errors)
   for n,pic in pics.items():(out/f'{key}-{n}.webp').write_bytes(b64decode(pic.split(',')[1]))
   res['rows'][key]=tr
  cx.close()
 b.close()
(out/'trace.json').write_text(json.dumps(res,separators=(',',':')))
