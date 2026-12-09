#!/usr/bin/env python3
import os,hashlib,json,sys,threading
from pathlib import Path
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from playwright.sync_api import sync_playwright
src,out,width=Path(sys.argv[1]),Path(sys.argv[2]),int(sys.argv[3])
raw=src.read_bytes();out.mkdir(exist_ok=True,parents=True)
probe=b'   d.norm={s,bx:bb.x,by:bb.y,bw,bh,ox,oy,srcW:cw,srcH:ch,base:bb.base};'
assert raw.count(probe)==1
doc=raw.replace(probe,probe+b"""
   (window.__b07BossCPU??={})[key]={norm:d.norm,atlas:cell,input:[im.naturalWidth,im.naturalHeight],sample:[cv.width,cv.height],readBytes:data.byteLength};
""")
marker=b'const AFP286_QA={builds:{},errors:[],draws:{},fallbacks:{}};'
assert doc.count(marker)==1
doc=doc.replace(marker,marker+b'\nwindow.__b07LockBossSurface=()=>{af310DragonSpellTop=H*.62;};')
class H(BaseHTTPRequestHandler):
 def log_message(self,*_):pass
 def do_GET(self):
  if self.path!='/':self.send_error(404);return
  self.send_response(200);self.send_header('Content-Type','text/html');self.end_headers();self.wfile.write(doc)
srv=ThreadingHTTPServer(('127.0.0.1',0),H);threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME'],args=['--no-sandbox','--enable-unsafe-swiftshader','--use-gl=angle','--use-angle=swiftshader'])
 c=b.new_context(viewport={'width':width,'height':360})
 url=f'http://127.0.0.1:{srv.server_port}/';c.route('**/*',lambda r:r.continue_() if r.request.url==url else r.abort())
 c.add_init_script("localStorage.setItem('afpFtueOffV1','1')")
 p=c.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
 p.goto(url,wait_until='load',timeout=90000)
 p.wait_for_function('window.afp309BootReady&&window.__AFPBossGaitQA')
 g=p.locator('button[data-act=guest]').first;g.click();g.wait_for(state='hidden')
 p.wait_for_function('()=>{const q=__AFPBossGaitQA;q.ready();return Object.keys(window.__b07BossCPU||{}).length===12&&!q.builds().errors.length}',timeout=26000)
 bosses=p.evaluate('__b07BossCPU')
 assert len(bosses)==12 and sum(row['atlas'] for row in bosses.values())==3 and not errors
 p.evaluate("""()=>{
  Math.random=()=>.5;
  window.__afVsPass=true;try{window.__AFP171Bridge.startGame('tower');}finally{window.__afVsPass=false;}
  __AFPBossGaitQA.lab.begin();
 }""")
 p.wait_for_timeout(1250)
 pose={}
 for idx,key in enumerate(sorted(bosses)):
  if not bosses[key]['atlas'] and key!='boss.ancient_giant':continue
  samples=p.evaluate("""key=>{
   const L=__AFPBossGaitQA.lab;L.clear();L.mode(key.startsWith('afp263:')?'duel':'tower');
   const a=L.spawn({key,x:.61,lane:1}); L.set(a,{__walk:true});__b07LockBossSurface();L.step(14,.016667);const walk=L.probe(a);
   L.set(a,{__walk:false});L.attack(a); __b07LockBossSurface(); L.step(6,.016667); return [walk,L.probe(a)];
  }""",key)
  assert all(x and x['type'] in ('mesh','atlas') for x in samples),(key,samples)
  pose[key]=samples
  p.screenshot(path=out/f'FRAME-{idx}.png',clip={'x':int(width*.43),'y':63,'width':int(width*.35),'height':147})
 r={'sha256':hashlib.sha256(raw).hexdigest(),'width':width,'bosses':bosses,'pose':pose,'errors':errors}
 (out/'RESULT.json').write_text(json.dumps(r,indent=2)+'\n')
 atlas=[a for a in bosses.values() if a['atlas']]
 regular=[a for a in bosses.values() if not a['atlas']]
 print(width,'atlas 3 total bytes',sum(a['readBytes'] for a in atlas),'regular 9 total bytes',sum(a['readBytes'] for a in regular),flush=True)
 assert all(x['sample']==[x['norm']['srcW'],x['norm']['srcH']] and x['readBytes']==x['norm']['srcW']*x['norm']['srcH']*4 for x in bosses.values()),'unused atlas cells read back to CPU'
 if len(sys.argv)>4:
  from PIL import Image,ImageChops
  before=Path(sys.argv[4])
  base=json.loads((before/'RESULT.json').read_text())
  assert {k:v['norm'] for k,v in base['bosses'].items()}=={k:v['norm'] for k,v in bosses.items()},'changed normalization'
  assert pose==base['pose'],'changed boss pose'
  for pix in sorted(out.glob('FRAME-*.png')):
   assert ImageChops.difference(Image.open(pix).convert('RGB'),Image.open(before/pix.name).convert('RGB')).getbbox() is None,('changed pixels',pix.name)
 assert not errors
