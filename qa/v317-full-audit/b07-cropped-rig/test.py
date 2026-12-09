#!/usr/bin/env python3
"""Real Chromium validation: exact mesh/weapon/anchor fingerprints plus startup pixel readback."""
import hashlib,json,os,sys,threading
from pathlib import Path
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from playwright.sync_api import sync_playwright
p,out,w=Path(sys.argv[1]),Path(sys.argv[2]),int(sys.argv[3])
raw=p.read_bytes()
needle=b'  K.midX=(R.fL[0]+R.fR[0])/2;\n}'
assert raw.count(needle)==1
doc=raw.replace(needle,needle[:-1]+b'  (window.__b07RigSnapshot??=Object.create(null))[K.name]=Promise.all([crypto.subtle.digest("SHA-256",K.mesh.data),crypto.subtle.digest("SHA-256",K.mesh.index)]).then(ds=>({m:K.meta,a:K.anchor,items:K.items,v:K.mesh.nv,n:K.mesh.bodyCount,h:ds.map(d=>Array.from(new Uint8Array(d),v=>v.toString(16).padStart(2,"0")).join(""))}));\n}')
class H(BaseHTTPRequestHandler):
 def log_message(self,*_):pass
 def do_GET(self):
  if self.path!='/':self.send_error(404);return
  self.send_response(200);self.send_header('Content-Type','text/html');self.end_headers();self.wfile.write(doc)
srv=ThreadingHTTPServer(('127.0.0.1',0),H);threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME'],args=['--no-sandbox'])
 c=b.new_context(viewport={'width':w,'height':360})
 url=f'http://127.0.0.1:{srv.server_port}/'
 c.route('**/*',lambda r:r.continue_() if r.request.url==url else r.abort())
 c.add_init_script(r"""(()=>{
 localStorage.setItem('afpFtueOffV1','1');
 const f=CanvasRenderingContext2D.prototype.getImageData;
 const rows=window.__b07RigReads=[];
 CanvasRenderingContext2D.prototype.getImageData=function(...a){
  const v=f.apply(this,a), s=(new Error()).stack;
  if (/at build \(/.test(s)&&/at K.img.onload \(/.test(s))rows.push([this.canvas.width,this.canvas.height,v.width,v.height,v.data.byteLength]);
  return v;
 };
 })();""")
 page=c.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.goto(url,wait_until='load',timeout=90000)
 try:
  page.wait_for_function('window.afp309BootReady&&window.__b07RigSnapshot',timeout=12000)
  g=page.locator('button[data-act=guest]').first; g.click(); g.wait_for(state='hidden')
 except Exception:
  print('setup',page.evaluate('()=>({boot:window.afp309BootReady,type:typeof window.__b07RigSnapshot,reads:window.__b07RigReads?.length,body:document.body?.innerText?.slice(0,90),secure:isSecureContext,subtle:!!crypto.subtle})'),errors,flush=True); raise
 page.wait_for_function('()=>{window.__AFPBossGaitQA?.ready();return Object.keys(window.__b07RigSnapshot||{}).length>=77}',timeout=25000)
 meshes=page.evaluate('async()=>Object.fromEntries(await Promise.all(Object.entries(__b07RigSnapshot).map(async([k,p])=>[k,await p])))')
 reads=page.evaluate('__b07RigReads')
 r={'sha256':hashlib.sha256(raw).hexdigest(),'width':w,'meshes':meshes,'reads':reads,'errors':errors}
 out.write_text(json.dumps(r,indent=2)+'\n')
 print(w,'meshes',len(meshes),'reads',len(reads),'max_rgba',max(x[-1] for x in reads),'bytes',sum(x[-1] for x in reads),'errors',errors,flush=True)
 assert len(reads)>=60 and len(reads)==len(meshes) and not errors
 if len(sys.argv)>4:
  q=json.loads(Path(sys.argv[4]).read_text())
  assert q['meshes']==meshes,'mesh/weapon/anchor regression'
 assert all(row==[256,256,256,256,262144] for row in reads),'unneeded right-half RGBA readback'
