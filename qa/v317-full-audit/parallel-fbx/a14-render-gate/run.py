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
doc=insert(doc,b"  if(u._afHealAt&&u._afHealAt!==st.healSeen)",b"  window.qaShieldGripRender?.(u,K,V,st.P,M,af321Mode);\n")
doc=insert(doc,b"  af327Shield(u,amount,duration);",b"  window.qaShieldGripReceipt?.(u,amount,duration);\n")
class H(BaseHTTPRequestHandler):
 def log_message(self,*_):pass
 def do_GET(self):
  self.send_response(200);self.send_header('Content-Type','text/html;charset=utf-8');self.end_headers()
  try:self.wfile.write(doc)
  except BrokenPipeError:pass
sv=ThreadingHTTPServer(('127.0.0.1',0),H);Thread(target=sv.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{sv.server_port}/'
res={'sha':hashlib.sha256(src).hexdigest(),'rows':{}}
assert res['sha']==os.environ['A14_SHA']
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROMIUM'],args=['--no-sandbox','--disable-dev-shm-usage'])
 for w in ((740,) if os.getenv('QA_QUICK') else (740,800)):
  cx=b.new_context(viewport={'width':w,'height':360},has_touch=True,is_mobile=True)
  cx.route('**/*',lambda r:r.continue_() if r.request.url.startswith(url) else r.abort())
  cx.add_init_script("localStorage.setItem('afpFtueOffV1','1')")
  p=cx.new_page(); errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  p.goto(url,wait_until='load',timeout=90000)

  p.wait_for_function('window.afp309BootReady===true&&window.qaShieldGrip')
  guest=p.locator('button[data-act=guest]').first;guest.tap();guest.wait_for(state='hidden')
  p.evaluate('qaShieldGrip.start()');p.wait_for_function('qaShieldGrip.ready()',timeout=35000)
  for team in (('ally',) if os.getenv('QA_QUICK') else ('ally','enemy')):
   for lane in (range(1) if os.getenv('QA_QUICK') else range(3)):
    for scenario in ('positive','normal','depart','late-depart','cut','boundary','rear'):
     key=f'{w}-{team}-{lane}-{scenario}'
     p.evaluate('a=>qaShieldGrip.setup(...a)',[team,lane,scenario])
     rows,pics=p.evaluate('''()=>{const rows=[],pic={};for(let j=0;j<165;j++){
       const r=qaShieldGrip.step(j);rows.push(r);
       const old=rows[j-1], labels=[];
       if(j===0)labels.push('idle');
       if(r.winding||r.phase===1)labels.push('wind');
       if(r.samples.some(v=>v.grip))labels.push('grip');
       if(r.phase===2)labels.push('cast');
       if(old&&r.players[1].hp<old.players[1].hp)labels.push('hit');
       if(r.calls.length)labels.push('ward');
       if(r.damage.length)labels.push('absorbed');
       for(const n of labels)if(!pic[n])pic[n]=qaShieldGrip.jpg();
     }return [rows,pic];}''')
     assert not errors and not any(r['err'] for r in rows),(key,errors)
     for n,pic in pics.items():(out/f'{key}-{n}.webp').write_bytes(b64decode(pic.split(',')[1]))
     res['rows'][key]=rows
  cx.close()
 b.close()
(out/'trace.json').write_text(json.dumps(res,separators=(',',':')))

print(len(res['rows']),'A14 isolated Canvas cases')
