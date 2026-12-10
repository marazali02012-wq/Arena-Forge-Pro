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
doc=insert(doc,b'   if(candidateAtlas){\n     const b=candidateAtlas.box,cs=candidateScale;',b"   if(type==='afn_kok_titani')window.qaRootPose?.(state,frame,direction,extraPose);\n")
doc=insert(doc,b"  af285FxFrame(name,frame,pos.x,pos.y+2,(pos.px||c.px)*sc,1,f.team==='enemy');",b"  if(f.card==='afn_kok_titani'&&name==='fx_vines12')window.qaRootFx?.(f,from,to,frame,t,pos,c);\n")
class H(BaseHTTPRequestHandler):
 def log_message(self,*_):pass
 def do_GET(self):
  self.send_response(200);self.send_header('Content-Type','text/html;charset=utf-8');self.end_headers()
  try:self.wfile.write(doc)
  except BrokenPipeError:pass
sv=ThreadingHTTPServer(('127.0.0.1',0),H);Thread(target=sv.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{sv.server_port}/'
res={'sha':hashlib.sha256(src).hexdigest(),'rows':{}}
assert res['sha']==os.environ.get('A02_SHA','c5c6bc98499926379536bb054fef7d755637fdf150f8ad5eae96e6d9accafd49')
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROMIUM'],args=['--no-sandbox','--disable-dev-shm-usage'])
 for w in ((740,) if os.getenv('QA_QUICK') else (740,800)):
  cx=b.new_context(viewport={'width':w,'height':360},has_touch=True,is_mobile=True)
  cx.route('**/*',lambda r:r.continue_() if r.request.url.startswith(url) else r.abort())
  cx.add_init_script("localStorage.setItem('afpFtueOffV1','1')")
  p=cx.new_page(); errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  p.goto(url,wait_until='load',timeout=90000)

  p.wait_for_function('window.afp309BootReady===true&&window.qaRoot')
  guest=p.locator('button[data-act=guest]').first;guest.tap();guest.wait_for(state='hidden')
  p.evaluate('qaRoot.start()');p.wait_for_function('qaRoot.ready()',timeout=35000)
  for team in (('ally',) if os.getenv('QA_QUICK') else ('ally','enemy')):
   for lane in (range(1) if os.getenv('QA_QUICK') else range(3)):
    for scenario in ('cap','immune','miss','overlap'):
     key=f'{w}-{team}-{lane}-{scenario}'
     p.evaluate('a=>qaRoot.setup(...a)',[team,lane,scenario])
     rows,pics=p.evaluate('''()=>{const rows=[],pic={};for(let j=0;j<76;j++){
       const r=qaRoot.step();rows.push(r);
       if(r.marks.some(x=>x.from===4&&x.frame>=7)&&!pic.impact)pic.impact=qaRoot.jpg();
       if(r.marks.some(x=>x.from===0)&&!pic.cast)pic.cast=qaRoot.jpg();
     }return [rows,pic];}''')
     assert not errors and not any(r['err'] for r in rows),(key,errors)
     for n,pic in pics.items():(out/f'{key}-{n}.webp').write_bytes(b64decode(pic.split(',')[1]))
     res['rows'][key]=rows
  cx.close()
 b.close()
(out/'trace.json').write_text(json.dumps(res,separators=(',',':')))
print(len(res['rows']))
