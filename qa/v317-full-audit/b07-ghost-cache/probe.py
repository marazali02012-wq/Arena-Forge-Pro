#!/usr/bin/env python3
"""Audit real embedded minion preview art and retained entries using the game's exact cache."""
import hashlib,json,os,sys,threading
from pathlib import Path
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from playwright.sync_api import sync_playwright
src,out,w=Path(sys.argv[1]),Path(sys.argv[2]),int(sys.argv[3])
out.mkdir(exist_ok=True,parents=True)
raw=src.read_bytes();sha=hashlib.sha256(raw).hexdigest()
mark=b'})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">'
assert raw.count(mark)==1
args='''
window.__b07GhostAudit={
 ids:()=>PREP_HERO_TYPES.filter(t=>!window.AFNewMinions.has(t)),
 load:(t)=>!!afBattleGhostImage(t),
 snapshot:()=>Array.from(afBattleGhostImageCache,([type,o])=>({type,ready:o.ready,w:o.image.naturalWidth,h:o.image.naturalHeight})),
 drag:()=>{const d=afBattleDragState;return d?{type:d.type,valid:!!d.result?.valid,parts:d.ghostUnits?.length??0}:null;},
 played:()=>Number(matchStats?.deployed||0)
};
'''
data=raw.replace(mark,args.encode()+mark)
class H(BaseHTTPRequestHandler):
 def log_message(self,*_):pass
 def do_GET(self):
  if self.path!='/':self.send_error(404);return
  self.send_response(200);self.send_header('Content-Type','text/html');self.end_headers();self.wfile.write(data)
srv=ThreadingHTTPServer(('127.0.0.1',0),H);threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME'],args=['--no-sandbox','--disable-dev-shm-usage'])
 c=b.new_context(viewport={'width':w,'height':360})
 url=f'http://127.0.0.1:{srv.server_port}/'
 c.route('**/*',lambda r:r.continue_() if r.request.url==url else r.abort())
 c.add_init_script("localStorage.setItem('afpFtueOffV1','1')")
 page=c.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.goto(url,wait_until='load',timeout=90000)
 page.wait_for_function('window.afp309BootReady&&window.__b07GhostAudit')
 g=page.locator('button[data-act=guest]').first;g.click();g.wait_for(state='hidden')
 ids=page.evaluate('__b07GhostAudit.ids()'); assert len(ids)>=20
 success=[]; groups=[]
 for i in range(0,len(ids),6):
  chunk=ids[i:i+6]
  accepted=page.evaluate('(xs)=>xs.filter(x=>__b07GhostAudit.load(x))',chunk)
  success.extend(accepted)
  page.wait_for_function("xs=>{const d=__b07GhostAudit.snapshot();return d.some(r=>xs.includes(r.type)&&r.ready);}",arg=accepted,timeout=15000)
  page.wait_for_timeout(150)
  info=page.evaluate('__b07GhostAudit.snapshot()')
  groups.append(dict(size=len(info),rgba=sum(x['w']*x['h']*4 for x in info if x['ready'])))
 records=page.evaluate('__b07GhostAudit.snapshot()')
 both=page.evaluate("""ids=>{
  const key=ids.at(-1),before=__b07GhostAudit.snapshot().find(u=>u.type===key);
  return {type:key,wasReady:!!before?.ready,reloaded:__b07GhostAudit.load(key),has:__b07GhostAudit.snapshot().some(r=>r.type===key&&r.ready)};
 }""",success)
 output={'sha256':sha,'width':w,'mode':'Controlled warm decodes on real minion art, not live gameplay or RSS','types_considered':len(ids),'accepted':len(success),'groups':groups,'entries':records,'recent_card':both,'errors':errors}
 (out/'result.json').write_text(json.dumps(output,indent=2)+'\n')
 print(w,len(ids),len(success),groups,flush=True)
 assert not errors and len(success)>=20 and both['wasReady'] and both['has']
 assert len(records)<=12 and groups[-1]['rgba']<=8*1024*1024,'preview textures still retained across deck changes'
 # Separate real battle preview path from the controlled full-roster decode above.
 page.evaluate("()=>{window.__afVsPass=true;try{__AFP171Bridge.startGame('tower');}finally{window.__afVsPass=false;}}")
 page.wait_for_function("()=>__AF39.playing()&&__AF39.mode()==='tower'&&window.__AFPBattleSceneFrameReady",timeout=20000)
 page.wait_for_function("()=>Array.from(document.querySelectorAll('#battleRoster .battlePick.energy-ready')).some(q=>__b07GhostAudit.ids().includes(q.dataset.heroType))",timeout=25000)
 choices=page.locator('#battleRoster .battlePick.energy-ready')
 target=None
 for n in range(choices.count()):
  card=choices.nth(n);typ=card.get_attribute('data-hero-type')
  if typ in ids and card.is_visible(): target=card;break
 assert target is not None
 pos=target.bounding_box();assert pos
 lane=page.evaluate('__AFP295Debug.snap().lanes[1]')
 placed=page.evaluate('__b07GhostAudit.played()')
 page.mouse.move(pos['x']+pos['width']/2,pos['y']+pos['height']/2);page.mouse.down()
 page.mouse.move(w*.4,lane,steps=9)
 page.wait_for_function("()=>{const d=__b07GhostAudit.drag();return d?.valid&&d.parts>=1&&__b07GhostAudit.snapshot().some(x=>x.type===d.type&&x.ready);}",timeout=10000)
 output['drag']=page.evaluate('__b07GhostAudit.drag()')
 page.screenshot(path=out/'real-preview.png')
 page.mouse.move(w*.88,320,steps=7);page.mouse.up()
 page.wait_for_function('()=>__b07GhostAudit.drag()===null')
 assert page.evaluate('__b07GhostAudit.played()')==placed
 output['invalid_drop_deployed_delta']=0
 assert not errors
 (out/'result.json').write_text(json.dumps(output,indent=2)+'\n')
