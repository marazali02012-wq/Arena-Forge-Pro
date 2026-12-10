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
doc=insert(doc,b'   return {top: y - y0 - top * scale, muzzleX:',b"   if(type==='afn_gece_yirticisi')window.qaA01Frame?.(state,frame,img,direction,team,candidateAtlas?.frame??null);\n")
doc=insert(doc,b'    af311DrawGrave(f,x,y,alpha);',b'    window.qaA01Grave?.(f,x,y);\n')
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

  p.wait_for_function('window.afp309BootReady===true&&window.qaA01')
  guest=p.locator('button[data-act=guest]').first;guest.tap();guest.wait_for(state='hidden')
  p.evaluate('qaA01.start()');p.wait_for_function('qaA01.ready()',timeout=35000)
  for team in (('ally',) if os.getenv('QA_QUICK') else ('ally','enemy')):
   for lane in (range(1) if os.getenv('QA_QUICK') else range(3)):
    for scenario in ('idle','walk','normal','special','hurt','grave'):
     key=f'{w}-{team}-{lane}-{scenario}'
     p.evaluate('a=>qaA01.setup(...a)',[team,lane,scenario])
     rows,pics=p.evaluate('''scene=>{const rows=[],pic={};for(let j=0;j<84;j++){
       const r=qaA01.step();rows.push(r);
       const fr=r.frames.at(-1);
       const cap=(n,ok)=>{if(ok&&!pic[n])pic[n]=qaA01.jpg();};
       cap('idle',scene==='idle'&&fr?.state==='idle');
       cap('walk',scene==='walk'&&fr?.state==='walk'&&fr.frame>=2);
       cap('normal',scene==='normal'&&r.attacks[0]>0&&fr?.state==='attack');
       cap('special',scene==='special'&&r.hp[1]<150&&fr&&r.phase);
       cap('hurt',scene==='hurt'&&r.hp[0]<3000&&fr?.state==='hurt');
       cap('grave',scene==='grave'&&!r.alive&&r.stones.length);
     }return [rows,pic];}''',scenario)
     assert not errors and not any(r['err'] for r in rows),(key,errors)
     for n,pic in pics.items():(out/f'{key}-{n}.webp').write_bytes(b64decode(pic.split(',')[1]))
     res['rows'][key]=rows
  cx.close()
 b.close()
(out/'trace.json').write_text(json.dumps(res,separators=(',',':')))
for k,rows in res['rows'].items():
 scene=k.split('-')[-1]
 pics=(out/f'{k}-{scene}.webp').exists()
 states=sorted({f['state'] for r in rows for f in r['frames']})
 h0=min(r['hp'][0] for r in rows);h1=min(r['hp'][1] for r in rows)
 print(k, 'screenshot',pics, 'states',states, 'minHP',h0,h1,'stones',sum(bool(r['stones']) for r in rows),flush=True)
 assert pics,k
 if scene=='walk':
  moving=[r for r in rows if any(f['state']=='walk' for f in r['frames'])]
  assert len({f['frame'] for r in moving for f in r['frames']})==8,k
  assert moving[-1]['xs'][0]!=moving[0]['xs'][0],k
 if scene=='normal': assert 'attack' in states and 'skill' not in states and h1<3000,k
 if scene=='special':
  assert ('skill' if os.getenv('A01_EXPECT_REPLACEMENT') else 'attack') in states and any(r['jaw'] for r in rows) and h1<150,k
 if scene=='hurt': assert 'hurt' in states and h0<3000,k
 if scene=='grave':
  points=[(i,r,st) for i,r in enumerate(rows) for st in r['stones']]
  assert points and h0==0 and all(not r['alive'] and not r['frames'] and st['team']==k.split('-')[1] and st['lane']==int(k.split('-')[2]) for _,r,st in points),k
 if scene!='grave':assert not any(r['stones'] for r in rows),k
 assert set(f['facing'] for r in rows for f in r['frames'])<=({1} if k.split('-')[1]=='ally' else {-1}),k
