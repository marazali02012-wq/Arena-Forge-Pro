#!/usr/bin/env python3
"""Check live mode-caption legibility on high- and low-luminance arenas."""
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
window.__afQ08={
  prepare:(n)=>{profile.worldLevel=n;profile.battles=0;},
  selection:()=>({key:af349ArenaKeyForCurrentMode(),drawKey:AFP295_STATE.activeKey,layered:AFP295_STATE.activeMain,cached:!!battlefieldCacheCanvas&&battlefieldCacheKey.split('|')[8]===af349ArenaKeyForCurrentMode(),lanes:[0,1,2].map(i=>afLaneRoad(i).c),w:W,h:H})
};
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
keys=[(6,'afboss0'),(7,'afboss1')]
rows=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME'],args=['--no-sandbox','--disable-dev-shm-usage'])
 c=b.new_context(viewport={'width':w,'height':360})
 url=f'http://127.0.0.1:{srv.server_port}/'
 c.route('**/*',lambda r:r.continue_() if r.request.url==url else r.abort())
 c.add_init_script("localStorage.setItem('afpFtueOffV1','1')")
 p=c.new_page(); errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
 p.goto(url,wait_until='load',timeout=90000)
 p.wait_for_function('window.afp309BootReady&&window.__afQ08')
 g=p.locator('button[data-act=guest]').first;g.click();g.wait_for(state='hidden')
 p.evaluate("""()=>{window.__afVsPass=true;try{window.__AFPQueueFallbackBypass=true;__AFP171Bridge.startGame('arena');}finally{window.__afVsPass=false;}}""")
 p.wait_for_function("()=>__AF39.playing()&&__AF39.mode()==='arena'&&window.__AFPBattleSceneFrameReady",timeout=24000)
 for n,key in keys:
  p.evaluate('n=>__afQ08.prepare(n)',n)
  p.wait_for_function("key=>{const q=__afQ08.selection();return q.key===key&&q.drawKey===key&&q.cached;}",arg=key,timeout=14000)
  p.wait_for_timeout(650)
  q=p.evaluate('__afQ08.selection()')
  assert q['key']==key and q['drawKey']==key and len(q['lanes'])==3,q
  label=p.locator('#battleProMode')
  label.wait_for(state='visible',timeout=18000)
  q['label']=label.evaluate('''e=>{
    const s=getComputedStyle(e),r=e.getBoundingClientRect();return {
      text:e.textContent,fg:s.color,bg:s.backgroundColor,
      x:r.x,y:r.y,width:r.width,height:r.height,font:s.font,pointer:s.pointerEvents,
      textWidth:e.scrollWidth,clientWidth:e.clientWidth,overlap:!!document.querySelector('#battleProStrip.notice-active')
    };
  }''')
  assert not q['label']['overlap'] and 'ARENA' in q['label']['text'] and q['label']['textWidth']<=q['label']['clientWidth']+1
  assert q['label']['pointer']=='none'
  p.screenshot(path=out/f'{key}.png',timeout=12000)

  rows.append(q)
  print(w,key,q,flush=True)
 assert not errors,errors
 b.close()
(out/'result.json').write_text(json.dumps(dict(sha256=sha,width=w,rows=rows,errors=errors),indent=2)+'\n')
srv.shutdown()
