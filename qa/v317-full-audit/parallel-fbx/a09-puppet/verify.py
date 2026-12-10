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
doc=insert(doc,b'   if(candidateAtlas){\n     const b=candidateAtlas.box,cs=candidateScale;',b"   if(type==='afn_kirik_kuklaci')window.qaPuppetFrame?.(state,frame,img,direction,team,candidateAtlas?.frame??null);\n")
doc=insert(doc,b'    af311DrawGrave(f,x,y,alpha);',b'    window.qaPuppetGrave?.(f,x,y);\n')
doc=insert(doc,b'  ctx.save();try{afM54Braid(at(from),at(end),p,.67,af285Lite(),.50);}',b"  window.qaPuppetAnchor?.('cast',A,B,a,d,p,i);\n")
doc=insert(doc,b'  afM54Braid(A,B,q,Math.min(1,.78+q*.18)',b"  window.qaPuppetAnchor?.('pull',A,B,a,af285Dir(u),q,i);\n")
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

  p.wait_for_function('window.afp309BootReady===true&&window.qaPuppet')
  guest=p.locator('button[data-act=guest]').first;guest.tap();guest.wait_for(state='hidden')
  p.evaluate('qaPuppet.start()');p.wait_for_function('qaPuppet.ready()',timeout=35000)
  for team in (('ally',) if os.getenv('QA_QUICK') else ('ally','enemy')):
   for lane in (range(1) if os.getenv('QA_QUICK') else range(3)):
    for scenario in ('special','cut','miss'):
     key=f'{w}-{team}-{lane}-{scenario}'
     p.evaluate('a=>qaPuppet.setup(...a)',[team,lane,scenario])
     rows,pics=p.evaluate('''scene=>{const rows=[],pic={};for(let j=0;j<84;j++){
       const r=qaPuppet.step(scene);rows.push(r);
       const fr=r.frames.at(-1);
       const cap=(n,ok)=>{if(ok&&!pic[n])pic[n]=qaPuppet.jpg();};
       cap('idle',scene==='idle'&&fr?.state==='idle');
       cap('walk',scene==='walk'&&fr?.state==='walk'&&fr.frame>=2);
       cap('normal',scene==='normal'&&r.attacks[0]>0&&fr?.state==='attack');
       cap('special',scene==='special'&&r.marks.some(m=>m.kind==='pull'&&m.p>.25));
       cap('cast',r.marks.some(m=>m.kind==='cast'&&m.p>.17));
       cap('cut',scene==='cut'&&r.hookCut);
       cap('miss',scene==='miss'&&j===40);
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
 d=1 if who=='ally' else -1
 assert all(r['hp']==[3000,3000] for r in rs),key
 cast=[(r,m) for r in rs for m in r['marks'] if m['kind']=='cast']; assert cast,key
 pull=[(r,m) for r in rs for m in r['marks'] if m['kind']=='pull']
 bad=[(r['t'],m['frame']) for r,m in cast if r['phase']!=2 or scenario=='cut' and r['hookCut']]
 assert all(m['d']==d and (m['B'][0]-m['A'][0])*d>0 for r,m in cast+pull),key
 delta=(rs[0]['xs'][1]-rs[-1]['xs'][1])*d
 if scenario=='special':assert pull and abs(delta-.063)<1e-7 and all(r['drag'] for r,m in pull),key
 else: assert abs(delta)<1e-7 and any(r['hookCut'] for r in rs),key
 if scenario=='miss': assert not pull,key
 if scenario=='cut':
  if os.getenv('STRICT_PUPPET'):assert not pull,key
  else:assert len(pull)==1 and len(bad)==9,key
 print(key,'cast',len(cast),'pull',len(pull),'falseCast',len(bad),'targetPull',round(delta,5),flush=True)
 if os.getenv('STRICT_PUPPET'):assert not bad,(key,bad)
