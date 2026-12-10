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
doc=insert(doc,b'   if(candidateAtlas){\n     const b=candidateAtlas.box,cs=candidateScale;',b"   if(type==='af37_buz_elementali')window.qaIceFrame?.(state,frame,img,direction,team,candidateAtlas?.frame??null);\n")
doc=insert(doc,b'    af311DrawGrave(f,x,y,alpha);',b'    window.qaIceGrave?.(f,x,y);\n')
doc=insert(doc,b'  const L = AFP298_MAP[f.card]; const e = L && L[f.b | 0]; if (!e) return;',b"  if(f.card==='af37_buz_elementali'&&f.a===23)window.qaIceImpact?.(f,p);\n")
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

  p.wait_for_function('window.afp309BootReady===true&&window.qaIce')
  guest=p.locator('button[data-act=guest]').first;guest.tap();guest.wait_for(state='hidden')
  p.evaluate('qaIce.start()');p.wait_for_function('qaIce.ready()',timeout=35000)
  for team in ((('ally',) if w==740 else ('enemy',)) if os.getenv('PROOF_PAIR') else ('ally',) if os.getenv('QA_QUICK') else ('ally','enemy')):
   for lane in (((0,) if w==740 else (1,)) if os.getenv('PROOF_PAIR') else range(1) if os.getenv('QA_QUICK') else range(3)):
    for scenario in ('special','brittle','miss','retarget'):
     key=f'{w}-{team}-{lane}-{scenario}'
     p.evaluate('a=>qaIce.setup(...a)',[team,lane,scenario])
     rows,pics=p.evaluate('''scene=>{const rows=[],pic={};for(let j=0;j<84;j++){
       const r=qaIce.step(scene);rows.push(r);
       const fr=r.frames.at(-1);
       const cap=(n,ok)=>{if(ok&&!pic[n])pic[n]=qaIce.jpg();};
       cap('idle',scene==='idle'&&fr?.state==='idle');
       cap('walk',scene==='walk'&&fr?.state==='walk'&&fr.frame>=2);
       cap('normal',scene==='normal'&&r.attacks[0]>0&&fr?.state==='attack');
       cap('special',scene==='special'&&j===47);
       cap('brittle',scene==='brittle'&&j===47);
       cap('miss',scene==='miss'&&j===47);
       cap('retarget',scene==='retarget'&&j===47);
       cap('pose',r.bulk&&r.phase&&r.bulk[8]>.70);
       cap('hurt',scene==='hurt'&&r.hp[0]<3000&&fr?.state==='hurt');
       cap('grave',scene==='grave'&&!r.alive&&r.stones.length);
     }return [rows,pic];}''',scenario)
     assert not errors and not any(r['err'] for r in rows),(key,errors)
     for n,pic in pics.items():(out/f'{key}-{n}.webp').write_bytes(b64decode(pic.split(',')[1]))
     res['rows'][key]=rows
  cx.close()
 b.close()
(out/'trace.json').write_text(json.dumps(res,separators=(',',':')))




for key,rs in res['rows'].items():
 _,who,lane,scenario=key.split('-')
 assert (out/f'{key}-{scenario}.webp').exists(),key
 marks=[(r,m) for r in rs for m in r['marks']]
 hits=[(r,t) for r,t in zip(rs[1:],rs) if r['hp'][1]<t['hp'][1]]
 assert any(r['bulk'] and r['bulk'][8]>.70 for r in rs),key
 assert all(r['hp'][0]==3000 for r in rs),key
 if scenario=='miss':
  assert not hits and all(r['brittle']==0 for r in rs),key
  if os.getenv('STRICT_ICE'):assert not marks,key
  else:assert marks,key
 elif scenario=='retarget':
  assert not hits and marks and rs[-1]['aux'][0]==2990,key
  for _,m in marks:
   want=rs[-1]['aux'][1] if os.getenv('STRICT_ICE') else rs[0]['xs'][1]
   assert m['lane']==int(lane) and abs(m['x']-want)<1e-5,(key,m,want)
 else:
  assert len(hits)==1 and marks and rs[-1]['hp'][1]<3000,key
  assert hits[0][0]['t']==marks[0][0]['t'],key
  assert all(m['lane']==int(lane) for r,m in marks),key
  assert rs[-1]['brittle']>0,key
 print(key,'deltas',[t['hp'][1]-r['hp'][1] for r,t in hits],'shatterFrames',len(marks),'fbxPoses',sum(bool(r['bulk']) for r in rs),flush=True)
