#!/usr/bin/env python3
"""Stock V320 repeat/exit retention. Chromium only; not complete battles/Android."""
import hashlib,json,os,sys,time
from pathlib import Path
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright
src,out=map(Path,sys.argv[1:3])
width=int(sys.argv[3]); cycles=int(sys.argv[4]) if len(sys.argv)>4 else 5
assert width in (740,800) and 1<=cycles<=10
data=src.read_bytes()
sha=hashlib.sha256(data).hexdigest()
assert sha=='585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777'
marker=b'window.__AFP295Debug={'
assert data.count(marker)==1
harness=b"""
window.__qaRetPool=()=>afBatchBitmapPool?.stats();
window.__qaRetHand=()=>{
 const matches=id=>battleCardMap[id]?.type==='af37_cuce_savasci';
 const at=battleDeckQueue.findIndex(matches);
 if(at>=0&&!battleHandSlots.some(matches)){
  [battleHandSlots[0],battleDeckQueue[at]]=[battleDeckQueue[at],battleHandSlots[0]];renderBattleRoster();
 }
 return battleHandSlots.some(matches);
};
"""
data=data.replace(marker,harness+marker)
class Handler(BaseHTTPRequestHandler):
 def log_message(self,*args):pass
 def do_GET(self):
  if self.path!='/':return self.send_error(404)
  self.send_response(200);self.send_header('Content-Type','text/html; charset=utf-8')
  self.send_header('Content-Length',str(len(data)));self.end_headers();self.wfile.write(data)
srv=ThreadingHTTPServer(('127.0.0.1',0),Handler)
Thread(target=srv.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{srv.server_port}/'
listeners=r"""
(()=>{
 localStorage.setItem('afpFtueOffV1','1');
 const add=EventTarget.prototype.addEventListener,rem=EventTarget.prototype.removeEventListener;
 let phase='boot',registrations=new WeakMap(),active=new Map(),next=0,profiles=new Map();
 const collectAll=window.__qaRetTraceAll===true;
 const localTargets=new WeakMap(),localRecords=[];
 const capture=(o)=>typeof o==='boolean'?o:!!o?.capture;
 function target(t){return t===window?'window':t===document?'document':null;}
 function key(t,n,o){return target(t)+'|'+n+'|'+capture(o);}
 window.__qaRetPhase=p=>{phase=p;};
 window.__qaRetListeners=()=>{
  const local={};
  if(collectAll){
   for(const x of localRecords){
    if(x.removed||!x.owner.deref()||!x.callback.deref())continue;
    const k=x.label+'|'+x.k+'|'+x.stack;
    (local[k]??={count:0,detached:0,phases:{}}).count++;
    if(x.owner.deref()?.isConnected===false)local[k].detached++;
    local[k].phases[x.phase]=(local[k].phases[x.phase]||0)+1;
   }
  }
  return {active:[...active.values()],attempts:[...profiles],local};
 };
 EventTarget.prototype.addEventListener=function(n,f,o){
  const res=add.apply(this,arguments);
  // once/signal registrations are deliberately untracked (native automatic removal).
  if(target(this)&&f&&(typeof f==='function'||typeof f==='object')&&!o?.once&&!o?.signal){
   const k=key(this,n,o);let x=registrations.get(f);
   if(!x){x=new Map();registrations.set(f,x);}
   if(!x.has(k)){
    const stack=(new Error().stack||'').split('\n').slice(2,5).map(s=>s.trim()).join(' / ');
    const site=phase+' '+k+' '+stack,id=++next;
    active.set(id,{k,stack,phase});x.set(k,id);profiles.set(site,(profiles.get(site)||0)+1);
   }
  }
  if(collectAll&&!target(this)&&f&&(typeof f==='function'||typeof f==='object')&&!o?.once&&!o?.signal){
   let m=localTargets.get(this);if(!m){m=new WeakMap();localTargets.set(this,m);}
   let by=m.get(f);if(!by){by=new Map();m.set(f,by);}
   const k=key(this,n,o);
   if(!by.has(k)){
    const stack=(new Error().stack||'').split('\n').slice(2,4).map(s=>s.trim()).join(' / ');
    const label=(this.nodeName||this.constructor?.name||'EventTarget')+(this.id?'#'+this.id:'');
    const rec={owner:new WeakRef(this),callback:new WeakRef(f),label,k,phase,stack,removed:false};
    by.set(k,rec);localRecords.push(rec);
   }
  }
  return res;
 };
 EventTarget.prototype.removeEventListener=function(n,f,o){
  const res=rem.apply(this,arguments);
  const x=target(this)&&f&&registrations.get(f), k=key(this,n,o);
  if(x?.has(k)){active.delete(x.get(k));x.delete(k);}
  if(collectAll&&f&&(typeof f==='function'||typeof f==='object')){
   const m=localTargets.get(this)?.get(f);
   if(m?.has(k)){m.get(k).removed=true;m.delete(k);}
  }
  return res;
 };
})();
"""
out.mkdir(exist_ok=True,parents=True)
evidence={'source_sha256':sha,'qa_sha256':hashlib.sha256(data).hexdigest(),'width':width,'rows':[],'completed_cycles':0,'page_errors':[]}
def save():
 f=out/'partial.tmp'
 f.write_text(json.dumps(evidence,indent=2)+'\n')
 f.replace(out/'partial.json')
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROMIUM'],args=['--no-sandbox','--disable-dev-shm-usage'])
 evidence['browser_version']=b.version
 c=b.new_context(viewport={'width':width,'height':360})
 c.route('**/*',lambda r:r.continue_() if r.request.url.startswith(url) else r.abort())
 c.add_init_script(('window.__qaRetTraceAll=true;' if os.getenv('TRACE_ALL')=='1' else '')+listeners)
 p=c.new_page()
 p.on('pageerror',lambda e:evidence['page_errors'].append(str(e)))
 cd=c.new_cdp_session(p)
 def sample(name,collect=False):
  if collect:cd.send('HeapProfiler.collectGarbage')
  row={'name':name,'forcedGc':collect,'heap':cd.send('Runtime.getHeapUsage'),'dom':cd.send('Memory.getDOMCounters')}
  row.update(p.evaluate("""()=>({playing:window.__AF39.playing(),pool:window.__qaRetPool(),
    listeners:window.__qaRetListeners(),renderer:window.__af321Diag?.()})"""))
  evidence['rows'].append(row);save()
  print(name,round(row['heap']['usedSize']/2**20,2),row['dom'],len(row['listeners']['active']),flush=True)
 p.goto(url,wait_until='load',timeout=90000)
 p.wait_for_function('window.afp309BootReady===true',timeout=30000)
 g=p.locator('button[data-act=guest]').first;g.click();g.wait_for(state='hidden')
 p.wait_for_timeout(1400);sample('menu-cold',True)
 for n in range(1,cycles+1):
  p.evaluate("""n=>{window.__qaRetPhase('enter-'+n);let x=317;Math.random=()=>((x=(Math.imul(x,1664525)+1013904223)>>>0)/4294967296);window.AFPEchoEvent.open();}""",n)
  p.locator('[data-echo="start"]').click(timeout=15000)
  p.wait_for_function("window.__AF39.mode()==='echo'&&window.__AF39.playing()&&window.__AFPBattleSceneArtReady",timeout=20000)
  assert p.evaluate('window.__qaRetHand()')
  card=p.locator('#battleRoster .battlePick.energy-ready[data-hero-type=af37_cuce_savasci]').first
  rect=card.bounding_box(timeout=10000);assert rect
  lane=p.evaluate('window.__AFP295Debug.snap().lanes[1]')
  p.evaluate("n=>window.__qaRetPhase('play-'+n)",n)
  p.mouse.move(rect['x']+rect['width']/2,rect['y']+rect['height']/2);p.mouse.down()
  p.mouse.move(width*.39,lane,steps=7);p.mouse.up()
  p.wait_for_function("window.__AFP295Debug.snap().units.some(u=>u.team==='ally')",timeout=8000)
  p.wait_for_timeout(3000);sample(f'battle-{n}')
  if n==1:p.screenshot(path=out/'battle.png',timeout=8000)
  p.evaluate("n=>window.__qaRetPhase('exit-'+n)",n)
  nxt=p.locator('[data-echo-next]').first
  if nxt.is_visible():nxt.click(timeout=5000)
  p.locator('#exitBattle').click(timeout=8000);p.locator('#af274ExitYes').click(timeout=8000)
  p.wait_for_function("!window.__AF39.playing()&&document.documentElement.classList.contains('afx-hub')",timeout=15000)
  p.wait_for_timeout(1100);sample(f'menu-{n}-natural');sample(f'menu-{n}-gc',True)
  evidence['completed_cycles']=n; save()
 assert not evidence['page_errors'],evidence['page_errors']
 b.close()
srv.shutdown()
