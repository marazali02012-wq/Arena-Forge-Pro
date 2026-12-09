#!/usr/bin/env python3
"""Controlled in-game frame with two armed minions; exact viewport and same poses."""
import hashlib,json,os,sys,threading
from pathlib import Path
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from playwright.sync_api import sync_playwright
source,out,w=Path(sys.argv[1]),Path(sys.argv[2]),int(sys.argv[3])
raw=source.read_bytes()
class H(BaseHTTPRequestHandler):
 def log_message(self,*_):pass
 def do_GET(self):
  if self.path!='/':self.send_error(404);return
  self.send_response(200);self.send_header('Content-Type','text/html');self.end_headers();self.wfile.write(raw)
srv=ThreadingHTTPServer(('127.0.0.1',0),H)
threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME'],args=['--no-sandbox','--enable-unsafe-swiftshader','--use-gl=angle','--use-angle=swiftshader'])
 c=b.new_context(viewport={'width':w,'height':360})
 url=f'http://127.0.0.1:{srv.server_port}/'
 c.route('**/*',lambda r:r.continue_() if r.request.url==url else r.abort())
 c.add_init_script("localStorage.setItem('afpFtueOffV1','1')")
 p=c.new_page();err=[];p.on('pageerror',lambda e:err.append(str(e)))
 p.goto(url,wait_until='load',timeout=90000)
 p.wait_for_function('window.afp309BootReady&&window.__AFPBossGaitQA')
 g=p.locator('button[data-act=guest]').first;g.click();g.wait_for(state='hidden')
 p.evaluate("""()=>{
  Math.random=()=>.5;
  window.__afVsPass=true;try{window.__AFP171Bridge.startGame('tower');}finally{window.__afVsPass=false;}
  __AFPBossGaitQA.lab.begin();
 }""")
 p.wait_for_timeout(1300)
 data=p.evaluate("""()=>{
  const L=__AFPBossGaitQA.lab;L.clear();L.mode('tower');
  const sword=L.dummy({x:.42,lane:1}),archer=L.dummy({x:.58,lane:1,team:'enemy'});
  L.set(sword,{heroType:'af37_agir_zirhli'});L.set(archer,{heroType:'af37_orman_okcu'});
  L.step(12,.016667);
  L.attack(sword,archer);L.attack(archer,sword);L.step(8,.016667);
  return {s:L.probe(sword),a:L.probe(archer),d:__af321Diag().engine.gl};
 }""")
 assert not err and data['s']['type']=='hero-mesh' and data['a']['type']=='hero-mesh',(err,data)
 p.screenshot(path=out.with_suffix('.png'),clip={'x':int(w*.28),'y':75,'width':int(w*.44),'height':170})
 out.with_suffix('.json').write_text(json.dumps({'sha256':hashlib.sha256(raw).hexdigest(),'width':w,'frame':data},indent=2)+'\n')
 print(w,data['s']['type'],data['a']['type'],data['d'],flush=True)
