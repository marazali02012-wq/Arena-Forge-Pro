"""Local natural Campaign loss, same-stage retry then a win; no end / HP injection."""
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
      const p=window.profile,s=window.AFP36.status(),story=p.afpCampaignBattle||{},r=p.af332||{};
      return {sky:{level:s.sky.level,history:p.af36Sky?.history},story:{level:story.level||1,active:story.activeLevel||0,history:story.history},lastMode:s.run.lastMode,run:s.run.mode,playing:window.__AF39.playing(),mode:window.__AF39.mode(),credits:p.credits,cups:p.trophies,book:{items:(r.items||[]).filter(x=>x.src==="storybook:1").map(({id,hero,slot,rar,lv,src})=>({id,hero,slot,rar,lv,src})),claimed:!!p.afpStoryLoot?.claimed?.["1"],shards:+r.heroes?.ruul?.shards||0},ledger:window.__AFPModeRewardSystemV37858.status("campaign")};
   }""")
  def shown():
   return p.evaluate("""() => ({
    cards:[...document.querySelectorAll('#end .afqv-tile')].map(x=>x.innerText),
    xp:document.querySelector('#end [data-afqv=tp]')?.innerText,
    season:document.querySelector('#end [data-afqv=season]')?.innerText,
    classes:document.querySelector('#hud')?.className,
    read:window.__AFQV.compute()
   })""")
  def match(mode,num,drag):
   p.wait_for_function("(mode)=>window.__AF39.playing()&&window.__AF39.mode()===mode",arg=mode,timeout=22000)
   n=0
   for _ in range(180):
    a=p.evaluate("()=>({d:window.__AFP295Debug.snap(),r:window.resultsRX})")
    if len(a['r'])>=num:break
    card=p.locator('#battleRoster .battlePick.energy-ready').first
    if (drag or n==0) and card.count() and (r:=card.bounding_box(timeout=2000)):
     x,y=r['x']+r['width']/2,r['y']+r['height']/2
     p.mouse.move(x,y);p.mouse.down();p.mouse.move(w*(.39 if drag else .17),a['d']['lanes'][1 if drag else 0],steps=7);p.mouse.up();n+=1
    p.wait_for_timeout(600)
   p.wait_for_function("document.querySelector('#end')?.classList.contains('afqv-open')",timeout=16000)
   row['loss' if num==1 else 'win']={'state':snap(),'drags':n,'result':p.evaluate('window.resultsRX.at(-1)')};save()
   print(mode,num,row['loss' if num==1 else 'win']['result'],flush=True)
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
  begin('campaign');match('campaign',1,False)
  p.wait_for_timeout(1200);row['lossUI']=shown();shot(p,'loss');save()
  retry=p.locator('[data-afqv-act=again]:visible').first
  row['retryLabel']=retry.inner_text();assert 'TEKRAR DENE' in row['retryLabel']
  retry.click(timeout=8000)
  turn_pages()
  p.wait_for_function("window.__AF39.playing() && window.__AF39.mode()==='campaign'")
  row['retryStart']=snap();shot(p,'retry');save()
  match('campaign',2,True)
  p.wait_for_timeout(1500);row['winUI']=shown();shot(p,'win');save()
  row['reopened']=[]
  for _ in range(2):
   p.close();p=c.new_page();p.on('pageerror',lambda e:row['errors'].append(str(e)))
   p.goto(url,wait_until='load',timeout=85000)
   p.wait_for_function("window.afp309BootReady===true")
   g=p.locator('button[data-act=guest]').first
   if g.is_visible():g.click();g.wait_for(state='hidden')
   row['reopened'].append(snap());save()
  b1,l,r1,a=(row['before'],row['loss']['state'],row['retryStart'],row['win']['state'])
  assert not row['errors']
  assert row['loss']['result']['v']=='loss' and row['win']['result']['v']=='win'
  assert row['loss']['drags']==row['loss']['result']['stats']['deployed']==1
  assert row['loss']['result']['stats']['spells']==0
  assert b1['story']['level']==l['story']['level']==r1['story']['active']==1
  assert l['credits']-b1['credits']==40
  assert l['credits']==r1['credits'] and l['ledger']==r1['ledger'] and l['story']['history']==r1['story']['history']
  assert l['book']==r1['book'] and l['book']==b1['book'] and not l['book']['claimed']
  assert a['book']['claimed'] and a['book']['shards']-l['book']['shards']==2
  assert a['story']['level']==2 and a['credits']-l['credits']==182+100*row['win']['result']['gain']['levels']
  assert [(x['level'],x['result']) for x in a['story']['history'][:2]]==[(1,'win'),(1,'loss')]
  assert a['cups']==b1['cups']
  assert len([x for x in a['book'].get('items',[]) if x.get('src')=='storybook:1'])==1
  for reopened in row['reopened']:
   for k in ['story','credits','cups','ledger','book']:assert reopened[k]==a[k],(k,reopened[k],a[k])
  def credited(ui): return next(x[2] for x in ui['read']['tiles'] if x[1]=='Kredi')
  assert credited(row['lossUI'])==40 and row['lossUI']['xp']=='+35' and row['lossUI']['season']=='+45'
  assert credited(row['winUI'])==282 and row['winUI']['xp']=='+100' and row['winUI']['season']=='+120', row['winUI']
  assert any('282' in tile and 'Kredi' in tile for tile in row['winUI']['cards']),row['winUI']
  b.close()
finally:
 save()
 s.shutdown()
