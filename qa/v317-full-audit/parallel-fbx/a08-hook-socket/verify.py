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
doc=insert(doc,b'   if(candidateAtlas){\n     const b=candidateAtlas.box,cs=candidateScale;',b"   if(type==='afn_zincir_kiran')window.qaHookFrame?.(state,frame,img,direction,team,candidateAtlas?.frame??null);\n")
doc=insert(doc,b'    af311DrawGrave(f,x,y,alpha);',b'    window.qaHookGrave?.(f,x,y);\n')
doc=insert(doc,b'  ctx.save();let n;try{ctx.globalAlpha=.94;n=afM59Links(A,B,x,p,tw,lite,true);}',b"  window.qaHookAnchor?.('flight',A,B,a,d,p,dx,dy,i,k.end,u._vis?.muzzleX,u._vis?.muzzleY);\n")
doc=insert(doc,b'  ctx.save();let n;try{ctx.globalAlpha=.88;n=afM59Links(A,B,s,p,tw,lite,false);}',b"  window.qaHookAnchor?.('reel',A,B,a,d,p,dx,dy,i,k.end);\n")
doc=insert(doc,b' afM59Chips.push({t:elapsed,uid:t.uid,x:t.x,lane:t.lane,d:af285Dir(u),absorbed});',b" window.qaHookStrike?.(t,absorbed);\n")

fxhead_new=b"  af285FxFrame('fx_302_hook',frame,headX-dir*size*.195,headY-pos.px*.56+size*.26,"
fxhead_old=b"  af285FxFrame('fx_302_hook',frame,pos.x-dir*size*.195,pos.y-pos.px*.56+size*.26,"
if fxhead_new in doc: doc=insert(doc,fxhead_new,b"  window.qaHookHead?.(f.id,headX,headY,pos.px);\n")
else: doc=insert(doc,fxhead_old,b"  window.qaHookHead?.(f.id,pos.x,pos.y,pos.px);\n")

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

  p.wait_for_function('window.afp309BootReady===true&&window.qaHook')
  guest=p.locator('button[data-act=guest]').first;guest.tap();guest.wait_for(state='hidden')
  p.evaluate('qaHook.start()');p.wait_for_function('qaHook.ready()',timeout=35000)
  for team in (('ally',) if os.getenv('QA_QUICK') else ('ally','enemy')):
   for lane in (range(1) if os.getenv('QA_QUICK') else range(3)):
    for scenario in ('special','cut','miss'):
     key=f'{w}-{team}-{lane}-{scenario}'
     p.evaluate('a=>qaHook.setup(...a)',[team,lane,scenario])
     rows,pics=p.evaluate('''scene=>{const rows=[],pic={};for(let j=0;j<84;j++){
       const r=qaHook.step(scene);rows.push(r);
       const fr=r.frames.at(-1);
       const cap=(n,ok)=>{if(ok&&!pic[n])pic[n]=qaHook.jpg();};
       cap('idle',scene==='idle'&&fr?.state==='idle');
       cap('walk',scene==='walk'&&fr?.state==='walk'&&fr.frame>=2);
       cap('normal',scene==='normal'&&r.attacks[0]>0&&fr?.state==='attack');
       cap('special',scene==='special'&&r.hp[1]<3000&&fr&&r.phase); cap('launch',r.marks.some(m=>m.kind==='flight'&&m.progress<=.06));cap('flight',r.marks.some(m=>m.kind==='flight'&&m.progress>=.13));cap('reel',r.marks.some(m=>m.kind==='reel'&&m.progress>=.35));cap('cut',scene==='cut'&&r.hookCut);cap('miss',scene==='miss'&&j===44);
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
 w,who,lane,case=k.split('-')
 hits=[r for r,b in zip(rows[1:],rows) if r['hp'][1]<b['hp'][1]]
 marks=[(r['t'],m) for r in rows for m in r['marks']]
 flight=[(t,m) for t,m in marks if m['kind']=='flight']
 reel=[(t,m) for t,m in marks if m['kind']=='reel']
 strikes=[(t,m) for t,m in marks if m['kind']=='strike']
 print(k,len(flight),len(reel),len(hits),len(strikes),[h['hp'][1] for h in hits],flush=True)
 assert (out/f'{k}-{case}.webp').exists() and flight,k
 if os.getenv('STRICT_FORWARD'):
  matched=0
  for r in rows:
   hs=[m for m in r['marks'] if m['kind']=='head']
   fs=[m for m in r['marks'] if m['kind']=='flight']
   for m in fs:
    assert any(abs(h['x']-m['B'][0])<1e-6 and abs(h['y']-m['B'][1])<1e-6 for h in hs),(k,r)
    matched+=1
  assert matched>1,k

 for t,m in flight+reel:
  d=1 if who=='ally' else -1
  ax=(m['A'][0]-m['x'])/m['px']*d
  ay=(m['y']-m['A'][1])/m['px']
  ex=(.18+.24*m['dx']) if m['kind']=='flight' else (.16+.24*m['dx'])
  ey=(.58+.24*m['dy']) if m['kind']=='flight' else (.47+.18*m['dy'])
  if os.getenv('STRICT_FORWARD') and m['kind']=='flight':
   assert m.get('mx') is not None and m.get('my') is not None,k
   ex=(m['mx']-m['x'])/m['px']*d+.03*m['dx']
   ey=(m['y']-m['my'])/m['px']+.03*m['dy']

  assert m['d']==d and abs(ax-ex)<1e-7 and abs(ay-ey)<1e-7 and t<m['finish'],(k,m)
  if m['kind']=='reel' or m['progress']>.12:assert (m['B'][0]-m['A'][0])*d>0,(k,m)
 reverse=[(t,m) for t,m in flight if (m['B'][0]-m['A'][0])*m['d']<0]
 assert all(m['progress']<=.12 for t,m in reverse),(k,reverse)
 if os.getenv('STRICT_FORWARD'):assert not reverse,(k,reverse)
 print('reverse launch',k,len(reverse),[round((m['B'][0]-m['A'][0])*m['d'],2) for t,m in reverse],flush=True)
 if case=='special':
  assert len(hits)==len(strikes)==1 and hits[0]['t']==strikes[0][0] and reel,k
  assert strikes[0][1]['uid']==702 and flight[-1][0]<reel[0][0]<strikes[0][0],k
 else:
  assert not hits and not strikes and not reel and any(r['hookCut'] for r in rows),k
  if case=='cut':assert not any(r['marks'] for r in rows if r['hookCut']),k
