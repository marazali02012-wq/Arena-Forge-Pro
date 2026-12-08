from playwright.sync_api import sync_playwright
from pathlib import Path
from http.server import SimpleHTTPRequestHandler,ThreadingHTTPServer
from threading import Thread
import os,json
out=Path('evidence');out.mkdir(exist_ok=True)
a=b'function af326Upgrade(kind)'
s=Path('candidate.html').read_bytes()
t=b"""window.__deckGrowthQA={
 read:i=>preparedDeckTypes[i],
 stage:(id,has)=>{af132S().pu[id]=5; (profile.heroXP||(profile.heroXP={}))[id]=0;
  profile.credits=has?250:0;profile.shards[id]=af132ShardReq(id,heroLevel(id));},
 state:x=>{const saved=JSON.parse(localStorage.getItem('arenaForgeProProfileV19')||'{}');
 return {level:heroLevel(x),credit:profile.credits,shards:profile.shards[x],need:af132ShardReq(x,heroLevel(x)),saved:saved.heroLevels?.[x],deck:preparedDeckTypes.slice()};}
};"""
assert s.count(a)==1
Path('fixture.html').write_bytes(s.replace(a,t+a))
class Server(SimpleHTTPRequestHandler):
 def log_message(self,*args):pass
sv=ThreadingHTTPServer(('127.0.0.1',0),Server);Thread(target=sv.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{sv.server_port}/'
rows={}
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROMIUM'],args=['--no-sandbox','--disable-dev-shm-usage'])
 for w in (740,800):
  cx=b.new_context(viewport=dict(width=w,height=360))
  cx.route('**/*',lambda r:r.continue_() if r.request.url.startswith(url) or r.request.url.startswith('data:') else r.abort())
  cx.add_init_script("localStorage.setItem('afpFtueOffV1','1')")
  p=cx.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  p.goto(url+'fixture.html',wait_until='load',timeout=90000)
  p.wait_for_function('window.afp309BootReady===true',timeout=30000)
  g=p.locator('button[data-act=guest]').first;g.click();g.wait_for(state='hidden')
  p.get_by_role('button',name='Desteler').first.click()
  slot=p.locator('#battlePrepOverlay .hmdDeckSlot.filled').first
  slot.wait_for(state='visible')
  i=int(slot.get_attribute('data-slot'));typ=p.evaluate('i=>__deckGrowthQA.read(i)',i);assert typ
  p.evaluate('x=>__deckGrowthQA.stage(x,false)',typ);slot.click()
  detail=p.locator('#hmdHeroDetailOverlay.open');detail.wait_for(state='visible')
  assert detail.get_attribute('data-hero-type')==typ
  btn=detail.locator('#afp93Upgrade');assert btn.is_disabled()
  assert not detail.locator('[data-afp-growth-feedback],.afp93-rank-fx').count()
  p.screenshot(path=out/f'{w}-blocked.png')
  detail.locator('.hmdHeroDetailClose').click();detail.wait_for(state='hidden')
  p.evaluate('x=>__deckGrowthQA.stage(x,true)',typ);slot.click()
  btn.wait_for(state='visible');assert btn.is_enabled()
  snap=lambda:p.evaluate('x=>__deckGrowthQA.state(x)',typ)
  pre=snap()
  if w==800:p.screenshot(path=out/"base800.png")
  btn.click()
  fx=detail.locator('.afp93-artbox .afp93-rank-fx')
  fx.wait_for(state='visible',timeout=2600)
  assert fx.locator('.afp93-rank-mark').inner_text().replace('\n',' ').strip()=='SV 1 › SV 2'
  assert not detail.locator('.afp93-upgrade[data-afp-growth-feedback]').count()
  if w==800:
   for j in range(7):
    fx.evaluate('(el,j)=>el.getAnimations({subtree:true}).forEach(a=>{a.pause();a.currentTime=j*178})',j)
    p.screenshot(path=out/f'clip-{j:02d}.png')
  else:
   p.wait_for_timeout(330)
   p.screenshot(path=out/f'{w}-ok.png')
  post=snap();assert post['level']==pre['level']+1 and post['credit']==pre['credit']-50 and post['saved']==post['level'] and pre['shards']-post['shards']==pre['need'] and pre['deck']==post['deck'],(pre,post)
  fx.wait_for(state="hidden",timeout=2600)
  if w==800:p.screenshot(path=out/"end800.png")
  detail.locator('.hmdHeroDetailClose').click();slot.click();detail.wait_for(state='visible')
  assert not detail.locator('[data-afp-growth-feedback],.afp93-rank-fx').count()
  assert 'SV '+str(post['level']) in detail.locator('[data-afp93="levelBadge"]').inner_text()
  assert len(post['deck'])==12
  assert not errors,errors
  rows[w]={'card':typ,'slot':i,'no_glow_if_short':True,'one_saved_level':True,'credit_cost':50,'one_glow_on_shortcut':True,'reopen_no_glow':True,'same_12_cards':True}
  cx.close()
 b.close()
(out/'checks.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2))
print(rows)
