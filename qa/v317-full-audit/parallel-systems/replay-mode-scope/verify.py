"""Read-only natural two-match local replay test. No end or game state injection."""
import hashlib,json,os,sys
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from pathlib import Path
from threading import Thread
from playwright.sync_api import sync_playwright
src,sha,w,out=Path(sys.argv[1]),sys.argv[2],int(sys.argv[3]),Path(sys.argv[4])
out.mkdir(parents=True,exist_ok=True)
doc=src.read_bytes(); assert hashlib.sha256(doc).hexdigest()==sha
class H(BaseHTTPRequestHandler):
 def log_message(self,*args):pass
 def do_GET(self):
  if self.path!='/':self.send_error(404);return
  self.send_response(200); self.send_header('Content-Type','text/html; charset=utf-8')
  self.send_header('Content-Security-Policy',"connect-src 'self'")
  self.end_headers();self.wfile.write(doc)
s=ThreadingHTTPServer(('127.0.0.1',0),H);Thread(target=s.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{s.server_port}/'
row={'sha256':sha,'width':w,'errors':[]}
def save(): (out/'result.json').write_text(json.dumps(row,indent=2,ensure_ascii=False))
shot=lambda p,n:p.screenshot(path=out/(n+'.png'),timeout=6000)
try:
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path=os.environ['CHROME'],args=['--no-sandbox','--disable-dev-shm-usage'])
  c=b.new_context(viewport={'width':w,'height':360})
  c.add_init_script("localStorage.setItem('afpFtueOffV1','1')")
  c.route('**/*',lambda r:r.continue_() if r.request.url.startswith(url) else r.abort())
  p=c.new_page();p.on('pageerror',lambda e:row['errors'].append(str(e)))
  p.goto(url,wait_until='load',timeout=85000)
  p.wait_for_function("window.afp309BootReady===true && window.AFXHub")
  p.locator('button[data-act=guest]').first.click()
  p.locator('button[data-act=guest]').first.wait_for(state='hidden')
  p.evaluate("""() => {
    let seed=317;Math.random=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
    const f=window.__AF39OnEnd;window.resultsRX=[];
    window.__AF39OnEnd=function(x){window.resultsRX.push(x);return f.apply(this,arguments)};
    const bridge=window.__AFP171Bridge,p=window.profile;
    for(const id of Object.keys(window.HERO_INFO).filter(bridge.isActiveMinion)){
      p.unlocked[id]=true;p.heroLevels[id]=20;
    }
  }""")
  def snap():
   return p.evaluate("""() => {
      const p=window.profile,s=window.AFP36.status(),story=p.afpCampaignBattle||{};
      return {sky:{level:s.sky.level,history:p.af36Sky?.history},story:{level:story.level||1,active:story.activeLevel||0,history:story.history},lastMode:s.run.lastMode,run:s.run.mode,playing:window.__AF39.playing(),mode:window.__AF39.mode(),credits:p.credits,cups:p.trophies};
   }""")
  def match(mode,num):
   p.wait_for_function("(mode)=>window.__AF39.playing()&&window.__AF39.mode()===mode",arg=mode,timeout=22000)
   n=0
   for _ in range(180):
    a=p.evaluate("()=>({d:window.__AFP295Debug.snap(),r:window.resultsRX})")
    if len(a['r'])>=num:break
    card=p.locator('#battleRoster .battlePick.energy-ready').first
    if card.count() and (r:=card.bounding_box(timeout=2000)):
     x,y=r['x']+r['width']/2,r['y']+r['height']/2
     p.mouse.move(x,y);p.mouse.down();p.mouse.move(w*.39,a['d']['lanes'][1],steps=7);p.mouse.up();n+=1
    p.wait_for_timeout(600)
   p.wait_for_function("document.querySelector('#end')?.classList.contains('afqv-open')",timeout=16000)
   row[mode]={'state':snap(),'drags':n,'result':p.evaluate('window.resultsRX.at(-1)')};save()
   print(mode,row[mode],flush=True)
  def turn_pages():
   for _ in range(24):
    if p.evaluate('window.__AF39.playing()'): return
    button=p.locator('.afp-story [data-s=next]:visible').first
    if button.count(): button.click(timeout=4000)
    p.wait_for_timeout(200)
  def begin(mode):
   p.evaluate("(m)=>window.AFXHub.openModeScreen(m)",mode)
   lobby=p.locator(f'#afxModeScreen[data-mode={mode}]')
   lobby.wait_for(state='visible',timeout=7000)
   lobby.locator('[data-afx-ms=start]:visible').first.click(timeout=7000)
   if mode=='campaign': turn_pages()
  row['before']=snap();save()
  begin('sky');match('sky',1)
  p.locator('[data-afqv-act=go]:visible').first.click(timeout=8000)
  p.wait_for_function("document.querySelector('#end')?.classList.contains('hide')")
  sky_lobby=p.locator('#afxModeScreen[data-mode=sky]')
  sky_lobby.wait_for(state='visible',timeout=7000)
  row['skyReturn']=snap();row['skyReturn']['lobbyTitle']=sky_lobby.locator('#afxModeTitle').inner_text();save()
  sky_lobby.locator('.afx-back[data-afx-ms=back]').click(timeout=7000)
  sky_lobby.wait_for(state='hidden',timeout=7000)
  begin('campaign');match('campaign',2)
  p.wait_for_timeout(950)
  shot(p,'campaign-finish')
  p.locator('[data-afqv-act=again]:visible').first.click(timeout=8000)
  turn_pages()
  p.wait_for_function("window.__AF39.playing()",timeout=20000)
  row['actualReplay']=snap();shot(p,'replay');save()
  assert not row['errors']
  assert row['sky']['result']['v']=='win' and row['sky']['state']['lastMode']=='sky'
  assert row['campaign']['result']['v']=='win' and row['campaign']['state']['mode']=='campaign'
  assert row['campaign']['state']['lastMode']=='sky'
  assert row['sky']['state']['sky']['level']==row['before']['sky']['level']+1
  assert row['campaign']['state']['story']['level']==row['before']['story']['level']+1
  assert len(row['campaign']['state']['story']['history'])==1
  assert row['skyReturn']['sky']==row['sky']['state']['sky']
  assert row['skyReturn']['credits']==row['sky']['state']['credits']
  assert row['actualReplay']['story']['history']==row['campaign']['state']['story']['history']
  assert row['actualReplay']['cups']==row['campaign']['state']['cups']
  assert row['actualReplay']['mode']==sys.argv[5]
  assert row['actualReplay']['sky']==row['campaign']['state']['sky'] and row['actualReplay']['credits']==row['campaign']['state']['credits']
  if sys.argv[5]=='campaign': assert row['actualReplay']['story']['active']==row['campaign']['state']['story']['level']
  else: assert row['actualReplay']['run']=='sky'
  b.close()
finally:
 save()
 s.shutdown()
