from playwright.sync_api import sync_playwright
from pathlib import Path
from http.server import SimpleHTTPRequestHandler,ThreadingHTTPServer
from threading import Thread
import os,json,sys
out=Path(sys.argv[2]).resolve();out.mkdir(parents=True,exist_ok=True)
a=b'function af326Upgrade(kind)'
s=Path(sys.argv[1]).read_bytes()
t=b"""window.__deckGrowthQA={
 read:i=>preparedDeckTypes[i],
 stage:(id,has)=>{af132S().pu[id]=5; (profile.heroXP||(profile.heroXP={}))[id]=0;
  profile.credits=has?250:0;profile.shards[id]=af132ShardReq(id,heroLevel(id));},
 setLevel:(x,l)=>{profile.heroLevels[x]=l;}, battle:x=>{const s=heroStats(x);return {atk:s.atk,hp:s.hp,power:s.power};},
 state:x=>{const saved=JSON.parse(localStorage.getItem('arenaForgeProProfileV19')||'{}');
 return {level:heroLevel(x),credit:profile.credits,shards:profile.shards[x],need:af132ShardReq(x,heroLevel(x)),saved:saved.heroLevels?.[x],deck:preparedDeckTypes.slice()};}
};"""
assert s.count(a)==1
src=s.replace(a,t+a)
class Server(SimpleHTTPRequestHandler):
 def log_message(self,*args):pass
 def do_GET(self):
  self.send_response(200);self.send_header('Content-Type','text/html; charset=utf-8');self.end_headers();self.wfile.write(src)
sv=ThreadingHTTPServer(('127.0.0.1',0),Server);Thread(target=sv.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{sv.server_port}/'
rows={}
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROMIUM'],args=['--no-sandbox','--disable-dev-shm-usage'])
 for w in (740,800):
  cx=b.new_context(viewport=dict(width=w,height=360),has_touch=True,is_mobile=True,device_scale_factor=1)
  cx.route('**/*',lambda r:r.continue_() if r.request.url.startswith(url) or r.request.url.startswith('data:') else r.abort())
  cx.add_init_script("localStorage.setItem('afpFtueOffV1','1')")
  p=cx.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  p.goto(url+'fixture.html',wait_until='load',timeout=90000)
  p.wait_for_function('window.afp309BootReady===true',timeout=30000)
  g=p.locator('button[data-act=guest]').first;g.tap();g.wait_for(state='hidden')
  p.get_by_role('button',name='Desteler').first.tap()
  slot=p.locator('#battlePrepOverlay .hmdDeckSlot.filled').first
  slot.wait_for(state='visible')
  i=int(slot.get_attribute('data-slot'));typ=p.evaluate('i=>__deckGrowthQA.read(i)',i);assert typ
  p.evaluate('x=>__deckGrowthQA.stage(x,false)',typ);slot.tap()
  detail=p.locator('#hmdHeroDetailOverlay.open');detail.wait_for(state='visible')
  assert detail.get_attribute('data-hero-type')==typ
  btn=detail.locator('#afp93Upgrade');assert btn.is_disabled()
  assert not detail.locator('[data-afp-growth-feedback],.afp93-rank-fx').count()
  p.screenshot(path=out/f'{w}-blocked.png')
  detail.locator('.hmdHeroDetailClose').tap();detail.wait_for(state='hidden')
  p.evaluate('x=>__deckGrowthQA.stage(x,true)',typ);slot.tap()
  btn.wait_for(state='visible');assert btn.is_enabled()
  snap=lambda:p.evaluate('x=>__deckGrowthQA.state(x)',typ)
  pre=snap()
  snapshot=lambda:p.evaluate('x=>__deckGrowthQA.battle(x)',typ)
  before=snapshot()
  diffs=lambda:detail.locator('[data-afp-next-stat]:visible').evaluate_all("""es=>Object.fromEntries(es.map(e=>[e.dataset.afpNextStat,{new:Number(e.dataset.value),diff:Number(e.dataset.delta),text:e.textContent,fit:(()=>{const a=e.getBoundingClientRect(),b=e.closest('.hmdHeroDetailStats > div').getBoundingClientRect();return a.left>=b.left&&a.right<=b.right&&a.bottom<=b.bottom&&a.top>=b.top})()}]))""")
  preview=diffs()
  p.screenshot(path=out/f'{w}-before.png')
  assert sorted(preview)==['atk','hp'], ('Missing next-rank stats',w,preview)
  assert detail.locator('[data-afp-next-label]').inner_text()=='SV 2 FARKI'
  p.screenshot(path=out/f'{w}-preview.png')
  btn.tap()
  p.wait_for_function("x=>__deckGrowthQA.state(x).level===2",arg=typ)
  post=snap();actual=snapshot()
  assert post['credit']==pre['credit']-50 and post['saved']==2 and pre['shards']-post['shards']==pre['need'] and pre['deck']==post['deck'] and len(post['deck'])==12,(pre,post)
  for k in ['hp','atk']:
   assert preview[k]['new']==actual[k] and preview[k]['diff']==actual[k]-before[k] and preview[k]['fit'], (k,before,preview,actual)
  assert actual['power']==before['power']
  assert detail.locator('[data-afp-next-label]').inner_text()=='SV 3 FARKI'
  detail.locator('.hmdHeroDetailClose').tap();slot.tap();detail.wait_for(state='visible')
  assert 'SV 2' in detail.locator('[data-afp93="levelBadge"]').inner_text()
  detail.locator('.hmdHeroDetailClose').tap()
  last=p.locator('#battlePrepOverlay .hmdDeckSlot.filled').last
  last.tap();detail.wait_for(state='visible')
  other=detail.get_attribute('data-hero-type')
  assert other!=typ and sorted(diffs())==['atk','hp']
  p.screenshot(path=out/f'{w}-other.png')
  detail.locator('.hmdHeroDetailClose').tap()
  p.evaluate('x=>__deckGrowthQA.setLevel(x,30)',typ);slot.tap()
  assert btn.is_disabled() and not diffs() and not detail.locator('[data-afp-next-label]').is_visible()
  p.screenshot(path=out/f'{w}-max.png')
  assert not errors,errors
  rows[w]={'card':typ,'other':other,'before':before,'preview':preview,'post':actual,'paid_credits':50,'paid_shards':pre['need'],'unchanged_deck_size':12,'max_has_no_preview':True}
  cx.close()
 b.close()
(out/'checks.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2))
print(rows)
