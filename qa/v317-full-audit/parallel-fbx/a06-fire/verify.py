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
doc=insert(doc,b'   if(candidateAtlas){\n     const b=candidateAtlas.box,cs=candidateScale;',b"   if(type==='af37_ates_elementali')window.qaFireFrame?.(state,frame,img,direction,team,candidateAtlas?.frame??null);\n")
doc=insert(doc,b'    af311DrawGrave(f,x,y,alpha);',b'    window.qaFireGrave?.(f,x,y);\n')
doc=insert(doc,b'  const im = afp298Img(e.s); if (!im) return;',b"  if(f.card==='af37_ates_elementali'&&f.a===5)window.qaFireImpact?.(f,p);\n")
doc=insert(doc,b"    for(const v of victims){af285Dmg(u,v,u.atk*.5,false,'#ffa35a');",b"    window.qaFireTargets?.(u,victims);\n")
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

  p.wait_for_function('window.afp309BootReady===true&&window.qaFire')
  guest=p.locator('button[data-act=guest]').first;guest.tap();guest.wait_for(state='hidden')
  p.evaluate('qaFire.start()');p.wait_for_function('qaFire.ready()',timeout=35000)
  for team in ((('ally',) if w==740 else ('enemy',)) if os.getenv('PROOF_PAIR') else ('ally',) if os.getenv('QA_QUICK') else ('ally','enemy')):
   for lane in (((0,) if w==740 else (1,)) if os.getenv('PROOF_PAIR') else range(1) if os.getenv('QA_QUICK') else range(3)):
    for scenario in ('cap','retarget','miss'):
     key=f'{w}-{team}-{lane}-{scenario}'
     p.evaluate('a=>qaFire.setup(...a)',[team,lane,scenario])
     rows,pics=p.evaluate('''scene=>{const rows=[],pic={};for(let j=0;j<84;j++){
       const r=qaFire.step(scene);rows.push(r);
       const fr=r.frames.at(-1);
       const cap=(n,ok)=>{if(ok&&!pic[n])pic[n]=qaFire.jpg();};
       cap('idle',scene==='idle'&&fr?.state==='idle');
       cap('walk',scene==='walk'&&fr?.state==='walk'&&fr.frame>=2);
       cap('normal',scene==='normal'&&r.attacks[0]>0&&fr?.state==='attack');
       cap('cap',scene==='cap'&&j===41);
       cap('retarget',scene==='retarget'&&j===41);
       cap('miss',scene==='miss'&&j===41);
       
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
assert res['sha']=='585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777'
key_head=b'"af37_ates_elementali":{"m":30,"model":"arms","special":{"keys":'
assert src.count(key_head)==1
start=src.index(key_head)+len(key_head)
now,_=json.JSONDecoder().raw_decode(src[start:start+4096].decode('ascii'))
assert len(now)==29 and now==json.loads((here/'archived-keys.json').read_text())
summary={}
for key,rs in res['rows'].items():
 width,team,lane,case=key.split('-');lane=int(lane);dir=1 if team=='ally' else -1
 hit=[(i,c) for i,r in enumerate(rs) for c in r['hitCalc']]
 assert len(hit)==1 and hit[0][0]==33,(key,hit)
 i,cast=hit[0]; end=rs[-1]
 hits=cast['uids']; target_count={'cap':3,'retarget':1,'miss':0}[case]
 assert len(hits)==target_count,(key,hits)
 assert all(r['hp'][0]==3000 and r['portal']==[39819,39819] for r in rs),key
 effects=[(j,m) for j,r in enumerate(rs) for m in r['marks']]
 assert effects and effects[0][0]==i and effects[0][1]['age']==0,(key,effects[:3])
 assert all(m['lane']==lane and m['team']==team and abs(dir*(m['x']-cast['origin'][0])-.06)<1e-8 for _,m in effects),key
 if case=='cap':
  assert hits==[702,704,705] and rs[i]['hp'][1]==2986 and end['hp'][1]==2984,key
  assert [x[1] for x in rs[i]['extra']]==[2986,2986,3000] and [x[1] for x in end['extra']]==[2984,2984,3000],key
  assert end['extra'][-1][-1]==[],key
 elif case=='retarget':
  assert hits==[703] and rs[i]['aux'][0]==2986 and end['aux'][0]==2984,key
  assert end['hp'][1]==3000 and not end['burn'],key
 else:
  assert all(r['hp'][1]==3000 and not r['burn'] for r in rs),key
 summary[key]={'impact_tick':i,'targets':hits,'target_hp':end['hp'][1],'alternate_hp':end['aux'][0] if end['aux'] else None,'extra_hp':[x[1] for x in end['extra']], 'first_sheet_tick':effects[0][0],'sheet_x':effects[0][1]['x'],'sheet_frames':len(effects)}
(out/'SUMMARY.json').write_text(json.dumps({'sha':res['sha'],'archived_clip_keys_equal':len(now),'cases':summary,'tick_count':sum(len(x) for x in res['rows'].values())},indent=2)+'\n')
print(len(summary),'A06 stock active effect cases verified')
