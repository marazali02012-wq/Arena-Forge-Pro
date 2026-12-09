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
window.__b07Backing=()=>{
  const c=battlefieldCacheCanvas;
  if(!c)return null;
  const dims=['width','height'];
  const count=[0,0];
  for(let i=0;i<2;i++){
    const k=dims[i], orig=Object.getOwnPropertyDescriptor(HTMLCanvasElement.prototype,k);
    Object.defineProperty(c,k,{configurable:true,get(){return orig.get.call(this);},
      set(v){count[i]++;orig.set.call(this,v);}});
  }
  const stable=performance.now.bind(performance);
  const t=stable();
  Object.defineProperty(performance,'now',{configurable:true,value:()=>t});
  const capture=()=>c.toDataURL('image/png');
  const captures=[];
  try{for(let i=0;i<10;i++){battlefieldCacheKey='';drawBackground();
        if(c!==battlefieldCacheCanvas)throw new Error('cache object unexpectedly replaced');
        captures.push(capture());}}
  finally{delete performance.now;for(const k of dims)delete c[k];}
  return {count,key:AFP295_STATE.activeKey,captures,w:c.width,h:c.height};
};
window.__b07Prepare=()=>{
  profile.worldLevel=3;profile.battles=0;
};
window.__b07BackingReady=()=>!!battlefieldCacheCanvas&&battlefieldCacheKey.split('|')[8]==='aftower2';
'''
data=raw.replace(mark,args.encode()+mark)
class H(BaseHTTPRequestHandler):
 def log_message(self,*_):pass
 def do_GET(self):
  if self.path!='/':self.send_error(404);return
  self.send_response(200);self.send_header('Content-Type','text/html');self.end_headers()
  try:self.wfile.write(data)
  except BrokenPipeError:pass
srv=ThreadingHTTPServer(('127.0.0.1',0),H);threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME'],args=['--no-sandbox','--disable-dev-shm-usage'])
 c=b.new_context(viewport={'width':w,'height':360})
 url=f'http://127.0.0.1:{srv.server_port}/'
 c.route('**/*',lambda r:r.continue_() if r.request.url==url else r.abort())
 c.add_init_script("localStorage.setItem('afpFtueOffV1','1')")
 p=c.new_page(); errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
 p.goto(url,wait_until='load',timeout=90000)
 p.wait_for_function('window.afp309BootReady&&window.__b07Backing')
 g=p.locator('button[data-act=guest]').first;g.click();g.wait_for(state='hidden')
 p.evaluate("""()=>{__b07Prepare();window.__afVsPass=true;try{window.__AFPQueueFallbackBypass=true;__AFP171Bridge.startGame('arena');}finally{window.__afVsPass=false;}}""")
 p.wait_for_function("()=>__AF39.playing()&&__b07BackingReady()",timeout=24000)
 a=p.evaluate('__b07Backing()')
 captures=a.pop('captures')
 import base64
 decoded=[base64.b64decode(x.split(',',1)[1],validate=True) for x in captures]
 a['digests']=[hashlib.sha256(x).hexdigest() for x in decoded]
 assert len(a['digests'])==10 and len(set(a['digests']))==1,a
 expect=int(sys.argv[4]); assert a['count']==[expect,expect],a
 assert not errors,errors
 (out/'canvas.png').write_bytes(decoded[0])
 p.screenshot(path=out/'actual-game.png')
 a.update(sha256=sha,viewport=w,errors=errors)
 (out/'result.json').write_text(json.dumps(a,indent=2)+'\n')
 print(a,flush=True)
 b.close()
srv.shutdown()
