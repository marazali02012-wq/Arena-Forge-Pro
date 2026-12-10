#!/usr/bin/env python3
"""Offline natural arena finish, native UI result dismiss, phase-specific owner counts."""
from hashlib import sha256
from pathlib import Path
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright
import os,sys,json,time
src,want=Path(sys.argv[1]),sys.argv[2]
out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
raw=src.read_bytes();assert sha256(raw).hexdigest()==want
def one(doc, a, b):
 assert doc.count(a)==1,(a,doc.count(a))
 return doc.replace(a,b)
marker=b'})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">'
fixture=b"""
window.qaSceneLife=(()=>{
 const counters={};const changes={};let phase='boot',mo=null;const names=['cardDropOdds','chestSlotCount','chestStatus'];
 function note(bin,k){const t=bin[phase]||(bin[phase]={});t[k]=(t[k]||0)+1;}
 const game=()=>({playing,mode:gameMode,elapsed,rafId:af316Raf,ally:allySharedHP,enemy:enemySharedHP,
   canvasVisible:document.getElementById('game').style.visibility,
   resultVisible:!document.getElementById('end').classList.contains('hide'),
   menuVisible:!document.getElementById('menu').classList.contains('hide')});
 return {count(k){note(counters,k+' '+(playing?'active':'inactive'));},
   mark(s){if(mo)mo.takeRecords().forEach(m=>note(changes,m.target.id));phase=s;},
   listen(){mo=new MutationObserver(rs=>rs.forEach(m=>note(changes,m.target.id)));
    for(const key of names){const e=document.getElementById(key);if(e)mo.observe(e,{childList:true,characterData:true,subtree:false});}
   },
   start(){
    const old=window.__afVsPass,queue=window.__AFPQueueFallbackBypass;
    window.__afVsPass=true;window.__AFPQueueFallbackBypass=true;
    try{window.__AFP171Bridge.startGame('arena');}finally{window.__afVsPass=old;window.__AFPQueueFallbackBypass=queue;}
   },
   get(){return {counters,changes,phase,game:game(),text:Object.fromEntries(names.map(k=>[k,document.getElementById(k)?.textContent||'']))};}
 };
})();
"""
doc=one(raw,marker,fixture+marker)
for a,k in [(b'function tick(ts){\n  af316Raf=0;',b'tick'),(b'function drawBackground(){',b'background'),(b'function draw(dt=1/60){',b'draw'),(b'function updateChestUI(){',b'chest_tick')]:
 i=a.index(b'{')+1
 doc=one(doc,a,a[:i]+b"window.qaSceneLife?.count('"+k+b"');"+a[i:])
class Handler(BaseHTTPRequestHandler):
 def log_message(self,*a):pass
 def do_GET(self):
  self.send_response(200);self.send_header('Content-Type','text/html;charset=utf-8');self.end_headers()
  try:self.wfile.write(doc)
  except BrokenPipeError:pass
srv=ThreadingHTTPServer(('127.0.0.1',0),Handler);Thread(target=srv.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{srv.server_port}/'
def box(p):
 return p.evaluate('qaSceneLife.get()')
report={'input_sha256':want,'instrumented_sha256':sha256(doc).hexdigest(),'rows':[]}
def save():
 (out/'results.json').write_text(json.dumps(report,indent=2)+'\n')
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROMIUM'],args=['--no-sandbox','--disable-dev-shm-usage'])
 for w in map(int,os.getenv('QA_WIDTHS','740,800').split(',')):
  c=b.new_context(viewport={'width':w,'height':360},is_mobile=True,has_touch=True,device_scale_factor=1)
  c.route('**/*',lambda r:r.continue_() if r.request.url==url else r.abort())
  c.add_init_script("localStorage.setItem('afpFtueOffV1','1')")
  p=c.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.goto(url,wait_until='load',timeout=90000)
  p.wait_for_function("window.afp309BootReady&&window.qaSceneLife")
  guest=p.locator('button[data-act=guest]').first;guest.tap();guest.wait_for(state='hidden')
  p.evaluate("qaSceneLife.listen();qaSceneLife.mark('home_before')")
  p.wait_for_timeout(2200);home_before=box(p)
  p.evaluate("qaSceneLife.mark('enter');qaSceneLife.start()")
  p.wait_for_function("qaSceneLife.get().game.playing&&window.__AFPBattleSceneArtReady===true",timeout=30000)
  p.evaluate("qaSceneLife.mark('battle')")
  start=time.monotonic();actions=0;lanes=set()
  while time.monotonic()-start<135 and not p.locator('#end').is_visible():
   q=p.evaluate('window.__AFP295Debug.snap()')
   if not q['playing']:break
   card=p.locator('#battleRoster .battlePick.energy-ready:visible').first
   if card.count() and (rect:=card.bounding_box(timeout=1200)):
    x=rect['x']+rect['width']/2;y=rect['y']+rect['height']/2
    lane=next((i for i in (0,1,2) if i not in lanes),0)
    p.mouse.move(x,y);p.mouse.down();p.mouse.move(w*.38,q['lanes'][lane],steps=7);p.mouse.up()
    actions+=1;lanes.add(lane)
   p.wait_for_timeout(510)
  p.locator('#end').wait_for(state='visible',timeout=7000)
  p.evaluate("qaSceneLife.mark('result_transition')")
  p.wait_for_timeout(350)
  p.evaluate("qaSceneLife.mark('result_stable')")
  p.wait_for_timeout(2200)
  result=box(p)
  report['result_checkpoint']=dict(width=w,actions=actions,home_before=home_before,result=result,errors=errors)
  save()
  p.screenshot(path=out/f'{w}-real-result.png',timeout=9000)
  p.evaluate("qaSceneLife.mark('home_transition')")
  # Active AFQV overlay deliberately hides the AF39 legacy report below it.
  p.locator('#end [data-afqv-act="go"]:visible').click(timeout=10000)
  p.locator('#afxRoad').wait_for(state='visible',timeout=10000)
  report['road_checkpoint']=box(p);save()
  # Active AFX hub hides the in-card legacy back; the real UI is top-band GERİ.
  p.locator('#afxBand [data-afx-back]:visible').first.click(timeout=10000)
  p.wait_for_function('qaSceneLife.get().game.menuVisible&&!qaSceneLife.get().game.resultVisible&&AFPHomeV207.state().visible')
  p.wait_for_timeout(350)
  p.evaluate("qaSceneLife.mark('home_stable')")
  p.wait_for_timeout(2200);home_after=box(p)
  report['home_checkpoint']=home_after;save()
  p.screenshot(path=out/f'{w}-real-home.png',timeout=9000)
  p.evaluate("qaSceneLife.mark('reenter');qaSceneLife.start()")
  p.wait_for_function("qaSceneLife.get().game.playing&&window.__AFPBattleSceneArtReady===true",timeout=30000)
  p.wait_for_timeout(950);reenter=box(p)
  p.screenshot(path=out/f'{w}-real-reentry.png',timeout=9000)
  row=dict(width=w,actions=actions,home_before=home_before,result=result,home_after=home_after,reenter=reenter,errors=errors)
  report['rows'].append(row);save()
  assert not errors and actions>0 and result['game']['elapsed']>15
  assert not result['game']['playing'] and home_after['game']['canvasVisible']=='hidden' and reenter['game']['playing']
  c.close()
 b.close()
srv.shutdown()
report['complete']=True;save()
