"""Offline Chromium; exact V317 bytes and visible player input only."""
import hashlib,json,os,sys
from pathlib import Path
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright
src,out,w=Path(sys.argv[1]),Path(sys.argv[2]),int(sys.argv[3])
out.mkdir(parents=True,exist_ok=True)
doc=src.read_bytes()
sha=hashlib.sha256(doc).hexdigest()
assert sha=='12d636f784a7066e60343449644082c2339015c1b60e4d62a5ac3a33245656dc',sha
class Handler(BaseHTTPRequestHandler):
 def log_message(self,*_):pass
 def do_GET(self):
  if self.path!='/':return self.send_error(404)
  self.send_response(200)
  self.send_header('Content-Type','text/html; charset=utf-8')
  self.send_header('Content-Length',str(len(doc)))
  self.end_headers()
  self.wfile.write(doc)
srv=ThreadingHTTPServer(('127.0.0.1',0),Handler)
Thread(target=srv.serve_forever,daemon=True).start()
origin=f'http://127.0.0.1:{srv.server_port}/'
errors=[]
result={'width':w,'height':360,'sha256':sha,'screens':[],'page_errors':errors}
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROMIUM'],args=['--no-sandbox','--disable-dev-shm-usage'])
 c=b.new_context(viewport={'width':w,'height':360})
 c.route('**/*',lambda r:r.continue_() if r.request.url.startswith(origin) else r.abort())
 def enter():
  p=c.new_page();p.on('pageerror',lambda e:errors.append(str(e)))
  p.goto(origin,timeout=90000,wait_until='load')
  p.wait_for_function('window.afp309BootReady===true',timeout=30000)
  p.locator('button[data-act=guest]').first.click(timeout=12000)
  return p
 def capture(p,name):
  p.screenshot(path=out/(name+'.png'))
  result['screens'].append(name)
  (out/'partial.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
  print(name,flush=True)
 def profile(p):
  return p.evaluate("""() => {
   const x=window.__AFP171Bridge.getProfile();
   return {battles:x.battles,wins:x.wins,credits:x.credits,xp:x.xp,trophies:x.trophies};
  }""")
 p=enter()
 intro=p.locator('#afpFtue [data-f=skip]')
 intro.wait_for(timeout=22000)
 capture(p,'intro')
 # Let the story play itself; do not invoke its handlers from JS.
 gift=p.locator('#afpFtue [data-f=go]')
 gift.wait_for(timeout=30000)
 capture(p,'gift')
 result['profile_before']=profile(p)
 gift.click()
 p.wait_for_function('window.__AF39?.playing?.()===true&&window.__AFPBattleSceneArtReady',timeout=25000)
 card=p.locator('#battleRoster .battlePick.energy-ready').first
 card.wait_for(timeout=12000)
 p.get_by_text('İLK SAVAŞ · 1/2',exact=True).wait_for(timeout=12000)
 capture(p,'training')
 box=card.bounding_box();assert box
 x,y=box['x']+box['width']/2,box['y']+box['height']/2
 st=p.evaluate('window.__AFP295Debug.snap()')
 p.mouse.move(x,y);p.mouse.down();p.mouse.move(w*.39,st['lanes'][1],steps=12);p.mouse.up()
 p.get_by_text('İLK SAVAŞ · 2/2',exact=True).wait_for(timeout=12000)
 capture(p,'deployed')
 p.wait_for_function('window.__AF39?.playing?.()===false',timeout=100000)
 p.wait_for_timeout(1250)
 capture(p,'training-end')
 result['profile_after']=profile(p)
 p.close()
 p=enter()
 p.wait_for_timeout(2500)
 result['profile_reopened']=profile(p)
 capture(p,'reopened')
 assert not p.locator('#afpFtue [data-f=skip]').is_visible(),'Tutorial restarted'
 assert result['profile_reopened']==result['profile_after'],result
 assert not errors,errors
 b.close()
(out/'result.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
