from pathlib import Path
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright
from base64 import b64decode
import os,sys,json,hashlib
here=Path(__file__).parent
src=Path(sys.argv[1]).read_bytes(); out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
expected=sys.argv[3];assert expected in ('red','green')
marker=b'})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">'
assert src.count(marker)==1
doc=src.replace(marker,(here/'special-fixture.js').read_bytes()+marker)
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
 for w in ((740,) if os.getenv('QA_QUICK') else (740,800)):
  cx=b.new_context(viewport={'width':w,'height':360},has_touch=True,is_mobile=True)
  cx.route('**/*',lambda r:r.continue_() if r.request.url.startswith(url) else r.abort())
  cx.add_init_script("localStorage.setItem('afpFtueOffV1','1')")
  p=cx.new_page(); errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  p.goto(url,wait_until='load',timeout=90000)
  p.wait_for_function('window.afp309BootReady===true&&window.qaBowSpecial')
  guest=p.locator('button[data-act=guest]').first;guest.tap();guest.wait_for(state='hidden')
  p.evaluate('qaBowSpecial.start()');p.wait_for_function('qaBowSpecial.ready()',timeout=35000)
  for team in (('ally',) if os.getenv('QA_QUICK') else ('ally','enemy')):
   for lane in (range(1) if os.getenv('QA_QUICK') else range(3)):
    for variant in ('special','normal','cut'):
     key=f'{w}-{team}-{lane}-{variant}'
     p.evaluate('a=>qaBowSpecial.setup(...a)',['af37_orman_okcu',team,lane,variant])
     rows,pics=p.evaluate("""v=>{const rows=[],pics={};for(let j=0;j<58;j++){
       const r=qaBowSpecial.step(v==='cut');rows.push(r);
       if(v==='special'){if(r.phase===1&&!pics.wind)pics.wind=qaBowSpecial.shot();
       if(!pics.release&&r.arrow.some(a=>a.p<.035))pics.release=qaBowSpecial.shot();}
       }return [rows,pics];}""",variant)
     for label,data in pics.items():(out/f'{key}-{label}.webp').write_bytes(b64decode(data.split(',')[1]))
     res['rows'][key]=rows
     assert not errors and not any(x['err'] for x in rows),(key,errors)
  cx.close()
 b.close()
(out/'trace.json').write_text(json.dumps(res,separators=(',',':')))
bad=[]
for k,rows in res['rows'].items():
 if k.endswith('-special'):
  assert any(r['hp'][1]<3000 for r in rows), (k,'real impact absent')
  event=[a for r in rows for a in r['arrow'] if a['p']<.035]
  assert event and event[0]['muzzle'], (k,'release event or bow bone absent')
  import math
  wind=sum(bool(r['grip']) for r in rows if r['phase']==1)
  if not wind or not event[0]['grip']:bad.append((k,wind,event[0]['grip']))
 elif k.endswith('-cut'):
  assert not any(r['arrow'] for r in rows),(k,'interrupted cast emitted arrow')
print('RELEASE_FAILURES',bad,flush=True)
assert not bad,bad
