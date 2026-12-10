#!/usr/bin/env python3
"""Instrumented offline menu-only 20 UI cycles; no memory tuning or visual changes."""
from hashlib import sha256
from pathlib import Path
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright
import os,sys,json,gzip
from collections import Counter
raw=Path(sys.argv[1]).read_bytes();want=sys.argv[2];assert sha256(raw).hexdigest()==want
out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
anchor=b" window.AFArt={version:'3.78.60'"
fixture=b""" window.__qaArtPackMenu=()=>{const src=Object.keys(packCache),by={};let chars=0;
   for(const key of src){const group=key.split('.').slice(0,2).join('.');by[group]=(by[group]||0)+1;chars+=typeof packCache[key]==='string'?packCache[key].length:0;}
   return {offsetKeys:Object.keys(packOffsets).length,cacheKeys:src.length,chars,by,registered:Object.keys(packTarget).length};};
"""
assert raw.count(anchor)==1
doc=raw.replace(anchor,fixture+anchor)
init="""(()=>{
 const counts={contexts:{},decode:0,decodeLoaded:0,bitmap:0,bitmapClosed:0,blobs:0,revoke:0};
 const refs=[], canvasIds=new WeakMap(), imgIds=new WeakMap();
 let ids=0,ii=0;
 const gl=HTMLCanvasElement.prototype.getContext;
 HTMLCanvasElement.prototype.getContext=function(t,...args){
  const r=gl.call(this,t,...args);if(!r)return r;
  counts.contexts[t]=(counts.contexts[t]||0)+1;
  if(!canvasIds.has(this)){canvasIds.set(this,++ids);refs.push({ref:new WeakRef(this),id:ids,t});}
  return r;
 };
 const dec=HTMLImageElement.prototype.decode;
 HTMLImageElement.prototype.decode=function(...args){
  counts.decode++; const p=dec.apply(this,args);p.then(()=>counts.decodeLoaded++,()=>{});return p;
 };
 if(window.createImageBitmap){
  const bm=window.createImageBitmap;
  window.createImageBitmap=function(...args){counts.bitmap++;return bm.apply(this,args);};
  const close=ImageBitmap.prototype.close;
  ImageBitmap.prototype.close=function(...args){counts.bitmapClosed++;return close.apply(this,args);};
 }
 const blob=URL.createObjectURL,rb=URL.revokeObjectURL;
 URL.createObjectURL=function(...a){counts.blobs++;return blob.apply(this,a);};
 URL.revokeObjectURL=function(...a){counts.revoke++;return rb.apply(this,a);};
 window.__qaMenuCache=()=>{
  const group=(selector)=>{
   const e=document.querySelector(selector);if(!e)return null;
   const imgs=[...e.querySelectorAll('img')],by={},src=new Set();
   for(const o of imgs){if(!imgIds.has(o))imgIds.set(o,++ii);const s=o.getAttribute('src')||'';src.add(s);const d=o.naturalWidth+'x'+o.naturalHeight;by[d]=(by[d]||0)+1;}
   const css=getComputedStyle(e);
   return {visible:css.display!=='none'&&css.visibility!=='hidden'&&!!e.getClientRects().length,
    nodes:e.querySelectorAll('*').length,imgs:imgs.length,loaded:imgs.filter(x=>x.complete&&x.naturalWidth>0).length,
    sameDOMNodeIds:imgs.map(x=>imgIds.get(x)),uniqueSource:src.size,dimensions:by,canvas:e.querySelectorAll('canvas').length};
  };
  return {pack:window.__qaArtPackMenu(),counts:JSON.parse(JSON.stringify(counts)),uniqueCanvasIDs:ids,
   canvasAlive:refs.flatMap(r=>{const canvas=r.ref.deref();return canvas?[{id:r.id,kind:r.t,width:canvas.width,height:canvas.height,connected:canvas.isConnected,tag:canvas.id||null}]:[];}),
   areas:{collection:group('#af36Col'),deck:group('#battlePrepOverlay'),battle:group('#game')},home:AFPHomeV207.state().visible};
 };
})();localStorage.setItem('afpFtueOffV1','1');"""
class Server(BaseHTTPRequestHandler):
 def log_message(self,*_): pass
 def do_GET(self):
  self.send_response(200);self.send_header('Content-Type','text/html;charset=utf-8');self.end_headers()
  try:self.wfile.write(doc)
  except BrokenPipeError:pass
srv=ThreadingHTTPServer(('127.0.0.1',0),Server);Thread(target=srv.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{srv.server_port}/'
report={'input':want,'instrumented':sha256(doc).hexdigest(),'rows':[]}
def save():(out/'results.json').write_text(json.dumps(report,indent=2)+'\n')
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROMIUM'],args=['--no-sandbox','--disable-dev-shm-usage'])
 w=int(os.getenv('QA_WIDTH','740'));cx=b.new_context(viewport={'width':w,'height':360},has_touch=True,is_mobile=True,device_scale_factor=1)
 cx.route('**/*',lambda r:r.continue_() if r.request.url==url else r.abort());cx.add_init_script(init);p=cx.new_page()
 errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.goto(url,wait_until='load',timeout=90000)
 p.wait_for_function("window.afp309BootReady&&window.__qaArtPackMenu")
 guest=p.locator('button[data-act=guest]').first;guest.tap();guest.wait_for(state='hidden')
 p.wait_for_function('AFPHomeV207.state().visible')
 p.wait_for_timeout(1800)
 cdp=cx.new_cdp_session(p);cdp.send('HeapProfiler.enable')
 def measure(gc=False):
  d={}
  if gc:
   cdp.send('HeapProfiler.collectGarbage');d['heap']=cdp.send('Runtime.getHeapUsage');d['dom']=cdp.send('Memory.getDOMCounters')
  d.update(p.evaluate('__qaMenuCache()'));return d
 trace=b.new_browser_cdp_session();trace_done=[]
 trace.on('Tracing.tracingComplete',lambda e:trace_done.append(e))
 def save_codec_trace(i):
  trace.send('Tracing.end')
  for _ in range(100):
   if trace_done:break
   p.wait_for_timeout(25)
  if not trace_done or 'stream' not in trace_done[-1]:return {'blocked':'no trace stream'}
  handle=trace_done.pop()['stream']; chunks=[]
  while True:
   r=trace.send('IO.read',{'handle':handle});chunks.append(r['data'])
   if r['eof']:break
  trace.send('IO.close',{'handle':handle});rawTrace=''.join(chunks).encode()
  (out/f'{i+1:02}-decode-trace.json.gz').write_bytes(gzip.compress(rawTrace))
  e=json.loads(rawTrace)['traceEvents'];q=Counter()
  for x in e:
   n=x.get('name','').lower()
   if x.get('ph') in ('X','B') and 'decod' in n and ('image' in n or 'bitmap' in n):q[x['name']]+=1
  return {'events':dict(q),'totalTraceEvents':len(e),'sha256':sha256(rawTrace).hexdigest()}
 report['width']=w;report['base']=measure(True);save()
 p.evaluate("window.qaMenuWeak=[]")
 route=os.environ['QA_ROUTE']; assert route in ('deck','collection')
 sel='#af36Col' if route=='collection' else '#battlePrepOverlay'
 for i in range(4):
  xy=p.evaluate("""k=>{const e=document.getElementById("af207Mount").shadowRoot.querySelector('[data-home-action="'+k+'"]');const r=e.getBoundingClientRect();if(!r.width||!r.height)throw Error("unavailable home control");return [r.x+r.width/2,r.y+r.height/2]}""",route)
  p.touchscreen.tap(*xy)
  p.wait_for_function('s=>!!document.querySelector(s)?.getClientRects().length',arg=sel,timeout=10000)
  p.evaluate("""([sel,route,i])=>{
    const e=document.querySelector(sel), body=e.querySelector(route==='deck'?'#hmdDeckSlots':'.c-body');
    const label='qaRetainerDeckMenu__'+route+'_'+i;
    if(route==='deck'){ e.__qaRetentionID=label+'_root';body.__qaRetentionID=label+'_body';}
    const shots=[...e.querySelectorAll('.hmdDeckSlot.filled')].map(x=>[x.dataset.deckType||x.title,x.querySelector('img')?.naturalWidth||0]);
    qaMenuWeak.push({label,root:new WeakRef(e),body:new WeakRef(body),shots});
  }""",[sel,route,i])
  close=f'{sel} [data-af36close]' if route=='collection' else '#hmdDeckClose'
  xy=p.evaluate('s=>{const el=document.querySelector(s),r=el.getBoundingClientRect();if(!r.width||!r.height)throw Error("hidden close");return [r.x+r.width/2,r.y+r.height/2]}',close)
  p.touchscreen.tap(*xy)
  p.wait_for_function('s=>!document.querySelector(s)?.getClientRects().length',arg=sel,timeout=10000)
  p.wait_for_function('AFPHomeV207.state().visible')
  p.wait_for_timeout(300)
  cdp.send('Runtime.discardConsoleEntries')
  p.wait_for_timeout(75)
  before_gc=p.evaluate('qaMenuWeak.map(({root,body})=>[!!root.deref(),!!body.deref()])')
  d=measure(True);d['beforeGC']=before_gc
  d['pointerOwnerAndSlots']=p.evaluate("()=>({pointerOwner:typeof window.__afDeckDocOff==='function',renderOwner:typeof window.__af333DeckRender==='function',slots:!!document.getElementById('hmdDeckSlots')})")
  d['weak']=p.evaluate('qaMenuWeak.map(({label,root,body})=>[label,!!root.deref(),!!body.deref()])')
  d['lastSlots']=p.evaluate('qaMenuWeak.at(-1).shots')
  report['rows'].append(d);save()
 if route=='deck' and os.environ.get('QA_SNAPSHOT','1')=='1':
  with (out/'deck-private.heapsnapshot').open('w',encoding='utf-8') as f:
   cdp.on('HeapProfiler.addHeapSnapshotChunk',lambda e:f.write(e['chunk']))
   cdp.send('HeapProfiler.takeHeapSnapshot',{'reportProgress':False})
 report['final']=measure(True);report['errors']=errors;report['complete']=True;save()
 assert not errors
 b.close()
srv.shutdown()
