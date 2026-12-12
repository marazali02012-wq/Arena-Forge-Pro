"""Local natural Campaign loss, same-stage retry then a win; no end / HP injection."""
import hashlib,json,os,sys
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from pathlib import Path
from threading import Thread
from playwright.sync_api import sync_playwright
src,sha,w,out=Path(sys.argv[1]),sys.argv[2],int(sys.argv[3]),Path(sys.argv[4])
out.mkdir(parents=True,exist_ok=True)
expect=os.environ.get('AFQV_EXPECT','green')
assert expect in {'red','green'}
loss_delay=float(os.environ.get('AFQV_LOSS_DELAY','0'))
import mmap
from prior_compose import chunks,total,digest
assert sha=='79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73'
fp=src.open('rb')
mapped=mmap.mmap(fp.fileno(),0,access=mmap.ACCESS_READ)
doc=[(mapped,0,len(mapped))]
assert digest(doc)==sha
class H(BaseHTTPRequestHandler):
 def log_message(self,*args):pass
 def do_GET(self):
  if self.path!='/':self.send_error(404);return
  self.send_response(200); self.send_header('Content-Type','text/html; charset=utf-8')
  self.send_header('Content-Security-Policy',"connect-src 'self'")
  self.send_header('Content-Length',str(total(doc)))
  self.end_headers()
  try:
   for chunk in chunks(doc):self.wfile.write(chunk)
  except (BrokenPipeError,ConnectionResetError):pass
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
      return {sky:{level:s.sky.level,history:p.af36Sky?.history},story:{level:story.level||1,active:story.activeLevel||0,history:story.history},lastMode:s.run.lastMode,run:s.run.mode,playing:window.__AF39.playing(),mode:window.__AF39.mode(),credits:p.credits,cups:p.trophies,chestIds:(p.battleChests||[]).filter(Boolean).map(x=>x.id),progress:{xp:+p.xp||0,level:+p.level||1,season:+p.seasonPass?.xp||0},book:{items:(r.items||[]).filter(x=>x.src==="storybook:1").map(({id,hero,slot,rar,lv,src})=>({id,hero,slot,rar,lv,src})),claimed:!!p.afpStoryLoot?.claimed?.["1"],shards:+r.heroes?.ruul?.shards||0},ledger:window.__AFPModeRewardSystemV37858.status("campaign")};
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
   n=0;actions=[];clock0=None
   for _ in range(180):
    a=p.evaluate("()=>({d:window.__AFP295Debug.snap(),r:window.resultsRX,clock:180-(document.querySelector('#matchTime')?.textContent.match(/[0-9]+/g)||['3','0']).reduce((a,b)=>a*60+Number(b),0)})")
    if len(a['r'])>=num:break
    if clock0 is None:clock0=a['clock']
    card=p.locator('#battleRoster .battlePick.energy-ready').first
    if (drag or (n==0 and (a['clock']>=clock0+loss_delay or a['d']['allyHP']<22000))) and card.count() and (r:=card.bounding_box(timeout=2000)):
     x,y=r['x']+r['width']/2,r['y']+r['height']/2
     lane=1 if drag else next((u['lane'] for u in sorted(a['d']['units'],key=lambda u:u['x']) if u['team']=='enemy' and u['hp']>0),0)
     actions.append({'clock':a['clock'],'lane':lane,'card':card.get_attribute('data-hero-type'),'allyHP':a['d']['allyHP'],'enemyHP':a['d']['enemyHP']})
     p.mouse.move(x,y);p.mouse.down();p.mouse.move(w*(.39 if drag else .17),a['d']['lanes'][lane],steps=7);p.mouse.up();n+=1
    p.wait_for_timeout(600)
   p.wait_for_function("document.querySelector('#end')?.classList.contains('afqv-open')",timeout=16000)
   row['loss' if num==1 else 'win']={'state':snap(),'drags':n,'actions':actions,'result':p.evaluate('window.resultsRX.at(-1)')};save()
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
  p.wait_for_function("document.querySelector('#end [data-afqv=tp]')?.textContent.includes('35')")
  p.wait_for_function('''() => {
   const tile=window.__AFQV.compute().tiles.find(x=>x[1]==='Sandık');
   const count=(window.profile.battleChests||[]).filter(Boolean).length;
   return count===1&&tile?.[2]===1;
  }''')
  p.wait_for_function('''() => {
    const q=window.__AFQV.compute(), e=document.querySelector('#end');
    const num=x=>Number(x?.replace(/\D/g,''));
    if(num(e?.querySelector('[data-afqv=tp]')?.textContent)!==q.tp ||
       num(e?.querySelector('[data-afqv=season]')?.textContent)!==q.season) return false;
    const chest=q.tiles.find(x=>x[1]==='Sandık');
    return !chest || [...e.querySelectorAll('.afqv-tile')].some(t=>t.innerText.includes('Sandık')&&num(t.innerText)===chest[2]);
  }''', timeout=8000)
  row['lossUI']=shown();row['loss']['settled']=snap();shot(p,'loss');save()
  assert row['loss']['result']['v']=='loss' and row['loss']['result']['stats']['deployed']==1, row['loss']['result']
  retry=p.locator('[data-afqv-act=again]:visible').first
  row['retryLabel']=retry.inner_text();assert 'TEKRAR DENE' in row['retryLabel']
  retry.click(timeout=8000)
  turn_pages()
  p.wait_for_function("window.__AF39.playing() && window.__AF39.mode()==='campaign'")
  row['retryStart']=snap();shot(p,'retry');save()
  match('campaign',2,True)
  p.wait_for_function("document.querySelector('#end [data-afqv=tp]')?.textContent.includes('100')")
  p.wait_for_function('''() => {
    const q=window.__AFQV.compute(), e=document.querySelector('#end');
    const num=x=>Number(x?.replace(/\D/g,''));
    if(num(e?.querySelector('[data-afqv=tp]')?.textContent)!==q.tp ||
       num(e?.querySelector('[data-afqv=season]')?.textContent)!==q.season) return false;
    const chest=q.tiles.find(x=>x[1]==='Sandık');
    return !chest || [...e.querySelectorAll('.afqv-tile')].some(t=>t.innerText.includes('Sandık')&&num(t.innerText)===chest[2]);
  }''', timeout=8000)
  row['winUI']=shown();row['win']['settled']=snap();shot(p,'win');save()
  row['reopened']=[]
  for _ in range(2):
   p.close();p=c.new_page();p.on('pageerror',lambda e:row['errors'].append(str(e)))
   p.goto(url,wait_until='load',timeout=85000)
   p.wait_for_function("window.afp309BootReady===true")
   g=p.locator('button[data-act=guest]').first
   if g.is_visible():g.click();g.wait_for(state='hidden')
   row['reopened'].append(snap());save()
  b1,l,r1,a=(row['before'],row['loss']['settled'],row['retryStart'],row['win']['settled'])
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
   for k in ['story','credits','cups','progress','chestIds','ledger','book']:assert reopened[k]==a[k],(k,reopened[k],a[k])
  assert l['chestIds']==r1['chestIds']
  assert len(a['chestIds'])==len(set(a['chestIds']))
  def credited(ui): return next(x[2] for x in ui['read']['tiles'] if x[1]=='Kredi')
  def gain(before,after):
   p,q=before['progress'],after['progress']
   tp=q['xp']-p['xp']+sum(level*100 for level in range(p['level'],q['level']))
   return (after['credits']-before['credits'],tp,q['season']-p['season'])
  def display(ui):
   return (credited(ui),int(ui['xp']),int(ui['season']))
  loss_delta,win_delta=gain(b1,l),gain(l,a)
  assert loss_delta==(40,35,45),loss_delta
  assert win_delta[:2]==(row['win']['result']['gain']['credits'],row['win']['result']['gain']['tp'])
  assert display(row['lossUI'])==loss_delta
  expected=win_delta if expect=='green' else tuple(sum(values) for values in zip(loss_delta,win_delta))
  def chest_shown(ui):
   return next((x[2] for x in ui['read']['tiles'] if x[1]=='Sandık'),0)
  loss_chest=len(l['chestIds'])-len(b1['chestIds'])
  win_chest=len(a['chestIds'])-len(l['chestIds'])
  assert chest_shown(row['lossUI'])==loss_chest
  assert chest_shown(row['winUI'])==win_chest+(loss_chest if expect=='red' else 0)
  row['chest_delta']={'loss_actual':loss_chest,'win_actual':win_chest,'win_shown':chest_shown(row['winUI'])}
  row['dimensions']={'before_loss':loss_delta,'retry_win_actual':win_delta,
                     'retry_win_shown':display(row['winUI']),'expected':expected}
  assert display(row['winUI'])==expected,row['dimensions']
  assert any(str(expected[0]) in tile and 'Kredi' in tile for tile in row['winUI']['cards']),row['winUI']
  row['status']=expect.upper()
  print(row['dimensions'],flush=True)
  b.close()
finally:
 save()
 s.shutdown()
