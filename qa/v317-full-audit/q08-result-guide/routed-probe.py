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
window.__q08EndFixture=()=>endGame(true,'Test fixture: result presentation');
window.__q08Guide=()=>{const p=__AFP171Bridge.getProfile(),s=AFPGuide.state();return {guide:s,credits:p.credits,chests:(p.battleChests||[]).filter(Boolean).map(v=>v.id),trophies:p.trophies};};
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
 p.wait_for_function('window.afp309BootReady&&window.__q08Guide')
 g=p.locator('button[data-act=guest]').first;g.click();g.wait_for(state='hidden')
 p.wait_for_function('window.AFPHomeV207.state().visible')
 p.evaluate('AFPGuide.restart()')
 guide=p.locator('#afpGuide');guide.wait_for(state='visible',timeout=8000)
 start=p.evaluate('__q08Guide()')
 p.evaluate("""()=>{window.__afVsPass=true;try{__AFP171Bridge.startGame('tower');}finally{window.__afVsPass=false;}}""")
 p.wait_for_function("()=>__AF39.playing()&&__AF39.mode()==='tower'&&window.__AFPBattleSceneFrameReady",timeout=24000)
 p.evaluate('__q08EndFixture()')
 p.locator('#end').wait_for(state='visible',timeout=12000)
 p.wait_for_timeout(1700)
 guide_on_result=guide.is_visible()
 result_state=p.evaluate('__q08Guide()')
 p.screenshot(path=out/'result.png')
 p.locator('[data-afqv-act="go"]:visible').first.click(timeout=15000)
 p.locator('#end').wait_for(state='hidden',timeout=12000)
 back=p.locator('#afxModeScreen [data-afx-ms="back"]:visible').first
 if not p.evaluate('AFXHub.state().mode===""'):
  back.click(timeout=10000)
 p.wait_for_function('window.AFPHomeV207.state().visible',timeout=15000)
 guide.wait_for(state='visible',timeout=8000)
 p.screenshot(path=out/'home.png')
 end=p.evaluate('__q08Guide()')
 summary=dict(sha256=sha,width=w,mode='controlled result using actual renderer and exit',start=start,result=result_state,home=end,visible_on_result=guide_on_result,visible_on_home=guide.is_visible(),home_text=guide.inner_text(),errors=errors)
 (out/'result.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
 print(summary,flush=True)
 assert not errors and end==result_state and start['guide']==end['guide'] and 'SANDIK AÇ' in summary['home_text']
 assert not guide_on_result,'chest guide overlays result panel'
 b.close()
srv.shutdown()
