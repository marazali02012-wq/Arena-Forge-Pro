from pathlib import Path
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright
from base64 import b64decode
import os,sys,json,hashlib,re
here=Path(__file__).parent

src=Path(sys.argv[1]).read_bytes(); out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
def insert(doc,needle,extra):
 assert doc.count(needle)==1,needle
 return doc.replace(needle,extra+needle)
marker=re.search(rb'\}\)\(\);\n{2,6}</script>\n<script id="v246HeroicHomeLayout">',src)
assert marker
doc=insert(src,marker.group(),(here/'battle-fixture.js').read_bytes())
doc=insert(doc,b"   out.push([stun?'stun':'slow',u.uid,u.lane,u.x,mark.t,mark.until]);",b"   window.qaClockTarget?.(u,mark,stun);\n")
doc=insert(doc,b"   out.push(['wind',u.uid,u.lane,fr,x,y]);",b"   window.qaClockHand?.(u,fr,x,y);\n")
doc=insert(doc,b"  afM55Dial(f,p,at.x,at.y,r);",b"  window.qaClockField?.(f,p);\n")
doc=insert(doc,b"  const M = AFP298_META[e.s] ||",b"  if(f.card==='afn_kirik_saat_efendisi'&&e.s===18)window.qaClockOverlay?.(f,p);\n")
class H(BaseHTTPRequestHandler):
 def log_message(self,*_):pass
 def do_GET(self):
  self.send_response(200);self.send_header('Content-Type','text/html;charset=utf-8');self.end_headers()
  try:self.wfile.write(doc)
  except BrokenPipeError:pass
sv=ThreadingHTTPServer(('127.0.0.1',0),H);Thread(target=sv.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{sv.server_port}/'
res={'sha':hashlib.sha256(src).hexdigest(),'rows':{}}
assert res['sha']==os.environ.get('A10_SHA','0685df29a213725cb26119a350a96996b7fbd88c83ba122a91f3dd05784b6b29')
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROMIUM'],args=['--no-sandbox','--disable-dev-shm-usage'])
 for w in ((740,) if os.getenv('QA_QUICK') else (740,800)):
  cx=b.new_context(viewport={'width':w,'height':360},has_touch=True,is_mobile=True)
  cx.route('**/*',lambda r:r.continue_() if r.request.url.startswith(url) else r.abort())
  cx.add_init_script("localStorage.setItem('afpFtueOffV1','1')")
  p=cx.new_page(); errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  p.goto(url,wait_until='load',timeout=90000)

  p.wait_for_function('window.afp309BootReady===true&&window.qaClock')
  guest=p.locator('button[data-act=guest]').first;guest.tap();guest.wait_for(state='hidden')
  p.evaluate('qaClock.start()');p.wait_for_function('qaClock.ready()',timeout=35000)
  for team in (('ally',) if os.getenv('QA_QUICK') else ('ally','enemy')):
   for lane in (range(1) if os.getenv('QA_QUICK') else range(3)):
    for scenario in ('positive','pre-depart','immune','post-depart','post-immune'):
     key=f'{w}-{team}-{lane}-{scenario}'
     p.evaluate('a=>qaClock.setup(...a)',[team,lane,scenario])
     rows,pics=p.evaluate('''scene=>{const rows=[],pic={};for(let j=0;j<155;j++){
       const r=qaClock.step(scene);rows.push(r);
       if(r.fields.some(f=>f.progress>.12)&&!pic.field)pic.field=qaClock.jpg();
       if(j===66&&(scene==='pre-depart'||scene==='immune'||scene==='positive'))pic.common=qaClock.jpg();
     }return [rows,pic];}''',scenario)
     assert not errors and not any(r['err'] for r in rows),(key,errors)
     for n,pic in pics.items():(out/f'{key}-{n}.webp').write_bytes(b64decode(pic.split(',')[1]))
     res['rows'][key]=rows
  cx.close()
 b.close()
(out/'trace.json').write_text(json.dumps(res,separators=(',',':')))

print(len(res['rows']),'A10 runtime cases')
