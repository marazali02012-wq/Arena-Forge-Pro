#!/usr/bin/env python3
"""V320 Echo inset parity: stock modern vs unsupported declaration vs four edges.
This is Chromium CSS simulation; never labelling it old Android WebView execution.
"""
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright
import hashlib,json,os,sys
src,out=map(Path,sys.argv[1:3])
data=src.read_bytes()
sha=hashlib.sha256(data).hexdigest()
assert sha=='585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777'
selectors=('#af203Intro','#af203Choice')
candidate=data
for sel in selectors:
 needle=(sel+'{position:fixed;inset:0;').encode()
 assert candidate.count(needle)==1
 candidate=candidate.replace(needle,needle.replace(b'inset:',b'top:0;right:0;bottom:0;left:0;inset:'),1)
out.mkdir(exist_ok=True,parents=True)
class Server(BaseHTTPRequestHandler):
 def log_message(self,*args):pass
 def do_GET(self):
  if self.path!='/':return self.send_error(404)
  self.send_response(200);self.send_header('Content-Type','text/html;charset=utf-8')
  self.send_header('Content-Length',str(len(data)));self.end_headers();self.wfile.write(data)
srv=ThreadingHTTPServer(('127.0.0.1',0),Server)
Thread(target=srv.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{srv.server_port}/'
probe=r"""({sel,mode})=>{
 const el=document.querySelector(sel),button=el.querySelector('button');
 const rule=[...document.querySelector('#af203-echo-style').sheet.cssRules].find(r=>r.selectorText===sel);
 if(!rule||el.hidden)throw new Error('wrong stage: '+sel);
 if(mode!=='stock'){
  if(!rule.style.getPropertyValue('inset')&&mode==='unsupported')throw new Error('inset missing');
  rule.style.removeProperty('inset');
 }
 if(mode==='fallback'){
  for(const e of ['top','right','bottom','left'])rule.style.setProperty(e,'0');
 }
 const measure=node=>{
  const d=node.getBoundingClientRect();return [d.x,d.y,d.width,d.height].map(x=>Math.round(x*100)/100);
 };
 const hit=(x,y,root)=>root.contains(document.elementFromPoint(x,y));
 const [x,y,w,h]=measure(button);
 const W=innerWidth,H=innerHeight;
 return {sel,mode,viewport:[W,H],overlay:measure(el),button:measure(button),buttonText:button.textContent,
         buttonHit:hit(x+w/2,y+h/2,button),edges:[[2,2],[W-2,2],[2,H-2],[W-2,H-2]].map(([x,y])=>hit(x,y,el)),
         dimensions:[el.clientWidth,el.clientHeight,el.scrollWidth,el.scrollHeight],
         background:getComputedStyle(el).backgroundColor};
}"""
report={'source_sha256':sha,'qa_two_rule_patch_sha256':hashlib.sha256(candidate).hexdigest(),'rows':[],'browser':'','outcome':'INCOMPLETE'}
def save(): (out/'results.json').write_text(json.dumps(report,indent=2)+'\n')
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROMIUM'],args=['--no-sandbox','--disable-dev-shm-usage'])
 report['browser']=b.version
 for width in (740,800):
  c=b.new_context(viewport={'width':width,'height':360},device_scale_factor=1,is_mobile=True,has_touch=True)
  c.route('**/*',lambda route:route.continue_() if route.request.url.startswith(url) else route.abort())
  c.add_init_script("localStorage.setItem('afpFtueOffV1','1')")
  p=c.new_page();errs=[];p.on('pageerror',lambda e:errs.append(str(e)))
  p.goto(url,wait_until='load',timeout=90000)
  p.wait_for_function('window.afp309BootReady===true',timeout=30000)
  g=p.locator('button[data-act=guest]').first;g.tap();g.wait_for(state='hidden')
  p.evaluate('window.AFPEchoEvent.open()')
  p.wait_for_function("document.querySelector('#af203Intro')?.hidden===false")
  for i,sel in enumerate(selectors):
   block=[]
   for mode in ('stock','unsupported','fallback'):
    r=p.evaluate(probe,dict(sel=sel,mode=mode));r['width']=width
    frame=out/f'{width}-{sel[6:].lower()}-{mode}.png';p.screenshot(path=frame,timeout=9000)
    r['frame_sha256']=hashlib.sha256(frame.read_bytes()).hexdigest()
    block.append(r);report['rows'].append(r);save()
    print(width,sel,mode,r['overlay'],r['edges'],r['buttonHit'],flush=True)
   stock,bad,fix=block
   assert stock['overlay']==fix['overlay']==[0,0,width,360],block
   assert stock['button']==fix['button'] and stock['buttonHit'] and fix['buttonHit'],block
   assert all(stock['edges']) and all(fix['edges']),block
   # A legacy defect can be overflow (while all four hit probes still cover), not just undercoverage.
   assert bad['overlay']!=stock['overlay'] or bad['button']!=stock['button'] or not all(bad['edges']),block
   if i==0:
    p.locator('[data-echo="start"]').tap(timeout=9000)
    p.wait_for_function("window.__AF39.mode()==='echo'&&window.__AF39.playing()&&window.__AFPBattleSceneArtReady",timeout=30000)
    # UI-only wave panel fixture on a live battlefield; not a natural wave or reward test.
    p.evaluate("window.AFPEchoEvent.waveCleared({wave:1,phase:0,kills:7,waiting:true,name:'İskelet Ordusu'})")
  assert not errs,errs
  c.close()
 b.close()
srv.shutdown()
report['outcome']='CSS_SIMULATION_PASS_12'
save()
