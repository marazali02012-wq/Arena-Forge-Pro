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
doc=insert(doc,b'   if(candidateAtlas){\n     const b=candidateAtlas.box,cs=candidateScale;',b"   if(type==='afn_sicrayan_kocbasi')window.qaRamFrame?.(state,frame,img,direction,team,candidateAtlas?.frame??null);\n")
doc=insert(doc,b'    af311DrawGrave(f,x,y,alpha);',b'    window.qaRamGrave?.(f,x,y);\n')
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

  p.wait_for_function('window.afp309BootReady===true&&window.qaRam')
  guest=p.locator('button[data-act=guest]').first;guest.tap();guest.wait_for(state='hidden')
  p.evaluate('qaRam.start()');p.wait_for_function('qaRam.ready()',timeout=35000)
  for team in (('ally',) if os.getenv('QA_QUICK') else ('ally','enemy')):
   for lane in (range(1) if os.getenv('QA_QUICK') else range(3)):
    for scenario in ('normal','special','cut'):
     key=f'{w}-{team}-{lane}-{scenario}'
     p.evaluate('a=>qaRam.setup(...a)',[team,lane,scenario])
     rows,pics=p.evaluate('''scene=>{const rows=[],pic={};for(let j=0;j<84;j++){
       const r=qaRam.step(scene);rows.push(r);
       const fr=r.frames.at(-1);
       const cap=(n,ok)=>{if(ok&&!pic[n])pic[n]=qaRam.jpg();};
       cap('idle',scene==='idle'&&fr?.state==='idle');
       cap('walk',scene==='walk'&&fr?.state==='walk'&&fr.frame>=2);
       cap('normal',scene==='normal'&&r.attacks[0]>0&&fr?.state==='attack');
       cap('special',scene==='special'&&r.hp[1]<150&&fr&&r.phase); cap('air',scene==='special'&&r.offset<-40&&fr?.atlas!==null); cap('cut',scene==='cut'&&j===50);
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
 assert (out/f'{k}-{scene}.webp').exists(),k
 hits=[r for r,b in zip(rows[1:],rows) if r['hp'][1]<b['hp'][1]]
 if scene=='special':
  assert len(hits)==1 and hits[0]['hp'][1]<150,k
  assert hits[0]['phase']==3 and 42<=hits[0]['frames'][-1]['atlas']<=47,(k,hits[0])
  assert any(r['offset'] < -40 and any(f['atlas'] is not None and 30<=f['atlas']<=41 for f in r['frames']) for r in rows),k
  assert all(r['offset'] > -22 for r in hits),k
 elif scene=='normal':
  assert hits and all(y['frames'][-1]['atlas'] is not None and y['phase']==0 for y in hits),k
 else:
  assert not hits and not any(r['phase'] in (2,3) or r['travel'] for r in rows),k
 print(k,len(hits),[r['frames'][-1]['atlas'] for r in hits],min(r['offset'] for r in rows),flush=True)
