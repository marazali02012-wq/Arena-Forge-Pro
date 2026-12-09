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
const afQAColdTarget='af37_orman_okcu', afQAIndex=20;
const afQAImageKeys=new WeakMap();let afQAImageId=0;
const afQAActive=new WeakSet(), afQAObserved=new WeakSet(), afQALog=[];
const afQAOld=AF285_VFX.sheetfx;
let afQATally=0;
const afQAOrigDraw=ctx.drawImage;
ctx.drawImage=function(im,...a){if(im===AFP298_IMG[afQAIndex]&&a.length===8)afQATally++;return afQAOrigDraw.call(this,im,...a);};
AF285_VFX.sheetfx=function(f,p){
  const first=afQAActive.has(f)&&!afQAObserved.has(f),before=afQATally;
  const value=afQAOld.apply(this,arguments);
  if(first){afQAObserved.add(f);afQALog.push({sourceUnchanged:AFP298_IMG[afQAIndex]?.src===AFP298_SHEETS[afQAIndex],drawn:afQATally>before});}
  return value;
};
window.__afQAIdle={
  preload:()=>afp298Preload(afQAColdTarget),
  image:()=>{const im=AFP298_IMG[afQAIndex];if(!im)return null;
    if(!afQAImageKeys.has(im))afQAImageKeys.set(im,++afQAImageId);
    return {id:afQAImageKeys.get(im),ready:im.complete&&!!im.naturalWidth,w:im.naturalWidth,h:im.naturalHeight};},
  emit:()=>{const old=af285FxSeq;afp298Emit({heroType:afQAColdTarget,team:'ally',x:.35,lane:1},{x:.53},'impact');
    for(const f of af285Fx)if(f.id>old&&f.k==='sheetfx')afQAActive.add(f);},
  logs:()=>afQALog.slice()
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
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME'],args=['--no-sandbox','--disable-dev-shm-usage'])
 c=b.new_context(viewport={'width':w,'height':360})
 url=f'http://127.0.0.1:{srv.server_port}/'
 c.route('**/*',lambda r:r.continue_() if r.request.url==url else r.abort())
 c.add_init_script("localStorage.setItem('afpFtueOffV1','1')")
 p=c.new_page(); errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
 p.goto(url,wait_until='load',timeout=90000)
 p.wait_for_function('window.afp309BootReady&&window.__afQAIdle')
 g=p.locator('button[data-act=guest]').first;g.click();g.wait_for(state='hidden')
 def start():
  p.evaluate("""()=>{window.__afVsPass=true;try{__AFP171Bridge.startGame('tower');}finally{window.__afVsPass=false;}}""")
  p.wait_for_function("()=>__AF39.playing()&&__AF39.mode()==='tower'&&window.__AFPBattleSceneFrameReady",timeout=24000)
 def cast(n):
  p.evaluate('__afQAIdle.preload()')
  p.wait_for_timeout(350)
  prepared=p.evaluate('__afQAIdle.image()')
  p.evaluate('__afQAIdle.emit()')
  p.wait_for_function('n=>__afQAIdle.logs().length===n',arg=n,timeout=8000)
  p.screenshot(path=out/f'cast-{n}.png')
  return prepared
 def leave():
  p.locator('#exitBattle').click(timeout=10000);p.locator('#af274ExitYes').click(timeout=10000)
  p.wait_for_function("!__AF39.playing()&&document.querySelector('#end').classList.contains('hide')",timeout=12000)
 start(); first=cast(1);leave()
 warm=p.evaluate('__afQAIdle.image()')
 start(); warm_used=cast(2)
 p.wait_for_timeout(12500) # expiry from prior exit sees a live battle and must not evict.
 still_playing=p.evaluate('__afQAIdle.image()')
 leave();p.wait_for_timeout(13200);idle=p.evaluate('__afQAIdle.image()')
 start();cold_before=p.evaluate('__afQAIdle.image()');cold=cast(3)
 result=dict(sha256=sha,width=w,first=first,warm=warm,warm_used=warm_used,active_after_timer=still_playing,at_idle=idle,cold_before=cold_before,cold=cold,frames=p.evaluate('__afQAIdle.logs()'),errors=errors)
 (out/'result.json').write_text(json.dumps(result,indent=2)+'\n');print(result,flush=True)
 assert not errors and first['id']==warm['id']==warm_used['id']==still_playing['id']
 assert all(x['drawn'] and x['sourceUnchanged'] for x in result['frames'])
 assert idle is None and cold_before is None and cold['id']!=first['id'],'inactive menu retains ability graphics'
 b.close()
srv.shutdown()
