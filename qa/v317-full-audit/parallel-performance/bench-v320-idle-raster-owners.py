#!/usr/bin/env python3
"""Exact V320 740x360 boot versus idle raster/portrait owner inventory.
Browser markup images and worker/GPU decode are outside JS hook coverage.
No extra draw/measure cycles, no source/art change, no FPS/CPU timing claim.
"""
from pathlib import Path
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright
import hashlib,json,os,re,sys
src,out=map(Path,sys.argv[1:3]);data=src.read_bytes()
sha=hashlib.sha256(data).hexdigest()
assert sha=='585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777'
out.mkdir(exist_ok=True,parents=True)
class Handler(BaseHTTPRequestHandler):
 def log_message(self,*_):pass
 def do_GET(self):
  if self.path!='/':return self.send_error(404)
  self.send_response(200);self.send_header('Content-Type','text/html; charset=utf-8')
  self.send_header('Cache-Control','no-store');self.send_header('Content-Length',str(len(data)));self.end_headers();self.wfile.write(data)
srv=ThreadingHTTPServer(('127.0.0.1',0),Handler)
Thread(target=srv.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{srv.server_port}/'
observer=r"""
(()=>{
 localStorage.setItem('afpFtueOffV1','1');
 let phase='boot',armed=true;
 const totals={},sites={},lost={};
 window.__qaRasterPhase=s=>{phase=s;};
 window.__qaRasterStop=()=>{armed=false;};
 window.__qaRasterRead=()=>({totals,sites,lost,stage:document.documentElement.classList.contains('afx-hub'),
  playing:window.__AF39?.playing?.(),afx:window.__AFXStats?.(),newMinions:window.AFNewMinions?.loaded?.()});
 function record(kind,assetBytes=0){
  if(!armed)return;
  const k=phase+' '+kind;totals[k]=(totals[k]||0)+1;
  // Bounded metadata does not keep canvas, images, typed arrays, or data strings alive.
  if(totals[k]>10000){lost[k]=(lost[k]||0)+1;return;}
  const stack=(new Error().stack||'').split('\n').slice(2,6);
  const callers=stack.map(x=>x.trim().replace(/https?:\/\/127\.0\.0\.1:\d+\//g,'stock/')).filter(x=>x.includes('stock/'));
  const key=k+' | '+callers.slice(0,3).join(' / ');
  const r=sites[key]??={count:0,srcChars:0};
  r.count++;r.srcChars+=assetBytes;
 }
 const d=Object.getOwnPropertyDescriptor(HTMLImageElement.prototype,'src');
 Object.defineProperty(HTMLImageElement.prototype,'src',{...d,set:function(s){
  if(typeof s==='string'&&s.startsWith('data:image/'))record('image.src',s.length);
  return Reflect.apply(d.set,this,arguments);
 }});
 function hook(obj,name,kind){
  const orig=obj?.[name];if(typeof orig!=='function')return;
  obj[name]=function(){record(kind);return Reflect.apply(orig,this,arguments);};
 }
 for(const n of ['drawImage','getImageData','putImageData','createImageData'])hook(CanvasRenderingContext2D.prototype,n,'2D.'+n);
 hook(HTMLImageElement.prototype,'decode','image.decode request');
 hook(window,'createImageBitmap','bitmap request');
})();
"""
R={'source_sha256':sha,'width':740,'height':360,'phases':[],'complete':False}
def save():
 t=out/'results.tmp';t.write_text(json.dumps(R,indent=2)+'\n');t.replace(out/'results.json')
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROMIUM'],args=['--no-sandbox','--disable-dev-shm-usage'])
 R['browser']=b.version
 c=b.new_context(viewport={'width':740,'height':360},is_mobile=True,has_touch=True,device_scale_factor=1)
 c.route('**/*',lambda r:r.continue_() if r.request.url==url else r.abort())
 c.add_init_script(observer);p=c.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
 def mark(name):
  s=p.evaluate("window.__qaRasterRead()");R['phases'].append({'name':name,**s});R['errors']=list(errors)
  save()
  print(name,s['totals'],s['afx'],flush=True)
 p.goto(url,wait_until='commit',timeout=90000)
 p.wait_for_function('window.afp309BootReady===true',timeout=30000)
 mark('boot')
 p.evaluate("window.__qaRasterPhase('signin-idle');");p.wait_for_timeout(1400);mark('signin-idle')
 p.evaluate("window.__qaRasterPhase('guest-entry');")
 g=p.locator('button[data-act=guest]').first;g.tap();g.wait_for(state='hidden')
 p.wait_for_function("document.documentElement.classList.contains('afx-hub')&&!window.__AF39.playing()",timeout=15000)
 mark('guest-entry')
 p.evaluate("window.__qaRasterPhase('hub-idle');");p.wait_for_timeout(2600);mark('hub-idle')
 p.evaluate('window.__qaRasterStop();')
 assert not errors,errors
 for row in R['phases']:assert row['playing'] is False and row['afx']['state']==0 and row['afx']['requested']==0
 for name in ('guest-entry','hub-idle'):assert next(r for r in R['phases'] if r['name']==name)['stage']
 f=out/'740-hub.png';p.screenshot(path=f,timeout=12000);R['hub_frame_sha256']=hashlib.sha256(f.read_bytes()).hexdigest()
 R['complete']=True;save();b.close()
srv.shutdown()
