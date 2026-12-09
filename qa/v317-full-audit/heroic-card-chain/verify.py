"""Exact candidate, natural guest reward -> same card -> deck -> play -> reopen.
No profile injection, fake rewards, modified timers, forced card draws or direct engine actions.
First failing checkpoint for each real viewport is retained, not treated as a game defect without diagnosis.
"""
import hashlib,json,os,re,sys,time,traceback
from pathlib import Path
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright

raw=Path(sys.argv[1]).read_bytes()
sha=hashlib.sha256(raw).hexdigest()
assert sha=='3757dd8d602c097695e09a09219d169829a89a05665a2f6109e5ecd248ad1028',sha
out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
src=raw.decode()
ids=json.loads(re.search(r'const AF59_SELECTED_IDS=Object.freeze\((\[[^\n]+?\])\);',src)[1])
rarity=json.loads(re.search(r'const AF273_RARITY=Object.freeze\((\{[^\n]+?\})\);',src)[1])
role_src=src[src.index('const AF290_CARDS=Object.freeze'):src.index('function energyCost(type)')]
roles={i:(r,int(e)) for i,r,e in re.findall(r"\b([a-z0-9_]+):\s*\['([^']+)',\s*(\d+),",role_src)}
assert len(ids)==len(set(ids))==59 and set(ids)<=set(roles) and set(ids)<=set(rarity)
class S(BaseHTTPRequestHandler):
 def log_message(self,*a):pass
 def do_GET(self):
  if self.path!='/':self.send_error(404);return
  self.send_response(200);self.send_header('Content-Type','text/html; charset=utf-8');self.send_header('Cache-Control','no-store');self.end_headers()
  try:self.wfile.write(raw)
  except BrokenPipeError:pass
s=ThreadingHTTPServer(('127.0.0.1',0),S);Thread(target=s.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{s.server_port}/'
results=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROMIUM'],args=['--no-sandbox','--disable-dev-shm-usage'])
 for w in (740,800):
  c=b.new_context(viewport={'width':w,'height':360},has_touch=True,is_mobile=True,device_scale_factor=1)
  c.route('**/*',lambda r:r.continue_() if r.request.url.startswith(url) or r.request.url.startswith('data:') else r.abort())
  p=c.new_page();p.set_default_timeout(10000);errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  row={'width':w,'sha256':sha,'stages':[],'errors':errors,'scope':'offline natural guest, not live account or physical phone'}
  stage='boot'
  def capture(label):
   p.screenshot(path=out/f'{w}-{label}.png',timeout=10000)
  def step(label,detail=None):
   nonlocal_unused=None
   row['stages'].append({'name':label,'data':detail})
   capture(label)
   print(w,label,flush=True)
  def saved():
   return p.evaluate("""() => {
     const a=JSON.parse(localStorage.getItem('arenaForgeProProfileV19')||'null');
     if(!a)throw Error('no persistent V19 profile');
     return {identity:a.af328?.id,credits:a.credits,xp:a.xp,battles:a.battles||0,wins:a.wins||0,
       packs:a.packsOpened||0,unlocked:a.unlocked||{},shards:a.shards||{},levels:a.heroLevels||{},
       deck:a.preparedDeckTypes,presets:a.preparedDeckPresets,active:a.activeDeckPresetIndex,
       commanders:a.af333?.decks,selected:a.af333?.sel,chests:a.battleChests||[]};
   }""")
  def boot():
   p.goto(url,wait_until='load',timeout=90000)
   p.wait_for_function('window.afp309BootReady===true && window.__AFP171Bridge && window.AF59Roster && window.AFPGuideHost',timeout=45000)
   g=p.locator('button[data-act=guest]:visible').first
   if g.count():g.tap();g.wait_for(state='hidden')
  def tap(sel,timeout=12000):
   loc=p.locator(sel).first;loc.wait_for(state='visible',timeout=timeout);loc.tap()
  def button(name,timeout=15000):
   q=p.get_by_role('button',name=name,exact=True).first;q.wait_for(state='visible',timeout=timeout);q.tap()
  def point(loc):
   loc.scroll_into_view_if_needed();r=loc.bounding_box();assert r
   return (r['x']+r['width']/2,r['y']+r['height']/2)
  cdp=c.new_cdp_session(p)
  def touch(kind,xy=None):
   cdp.send('Input.dispatchTouchEvent',{'type':kind,'touchPoints':[] if xy is None else [{'x':xy[0],'y':xy[1],'id':1}]})
  def drag(loc,dest,hold=0):
   a=point(loc);touch('touchStart',a)
   if hold:p.wait_for_timeout(hold)
   for i in range(1,7):
    touch('touchMove',tuple(a[j]+(dest[j]-a[j])*i/6 for j in (0,1)))
    p.wait_for_timeout(25)
   touch('touchEnd');p.wait_for_timeout(180)
  def battle_play(card):
   pre=p.evaluate('AFPGuideHost.battle().deployed')
   typ=card.get_attribute('data-hero-type');cid=card.get_attribute('data-card-id')
   field=p.locator('#game');r=field.bounding_box();assert r
   snap=p.evaluate('__AFP295Debug.snap()')
   dest=(r['x']+r['width']*.36,r['y']+r['height']*snap['lanes'][1]/snap['H'])
   drag(card,dest)
   post=p.evaluate('AFPGuideHost.battle().deployed')
   return {'type':typ,'cardId':cid,'deployedBefore':pre,'deployedAfter':post,
    'consumed':not p.locator('#battleRoster .battlePick[data-card-id="'+cid+'"]').count()}
  try:
   boot()
   stage='tutorial-entry'
   p.locator('[data-f=go]:visible,[data-f=skip]:visible').first.wait_for(state='visible',timeout=45000)
   skip=p.locator('[data-f=skip]:visible').first
   if skip.count():skip.tap()
   tap('[data-f=go]:visible')
   p.wait_for_function("AFPGuideHost.playing() && document.querySelector('#battleRoster .battlePick.energy-ready')",timeout=45000)
   step('01-training-entry')
   stage='tutorial-play'
   t0=time.monotonic()
   while p.evaluate('AFPGuideHost.playing()') and time.monotonic()-t0<100:
    q=p.locator('#battleRoster .battlePick[data-hero-type=afn_alize_bicakli].energy-ready:visible').first
    if not q.count():q=p.locator('#battleRoster .battlePick.energy-ready:visible').first
    if q.count():battle_play(q)
    p.wait_for_timeout(1100)
   p.wait_for_function("!AFPGuideHost.playing() && (+AFPGuideHost.profile().battles||0)===1",timeout=20000)
   step('02-training-result',saved())
   # Normal result navigation, followed by a regular browser reopen, no storage writes.
   next_btn=p.get_by_role('button',name=re.compile(r'^Devam\s*[»›>]*$',re.I)).first
   if next_btn.is_visible():next_btn.tap()
   p.wait_for_timeout(1200);boot()
   before=saved();assert before['battles']==before['wins']==1 and sum(bool(x) for x in before['chests'])==1,before
   stage='first-chest'
   button('Sandıklar')
   tap('button.af40-chestAction.is-ready:visible')
   p.locator('#chestRevealBackdrop:visible .chestRevealCard').first.wait_for(state='visible',timeout=20000)
   names=p.locator('#chestRevealBackdrop .chestRevealCard strong').all_text_contents()
   labels=p.locator('#chestRevealBackdrop .chestRevealCard small').all_text_contents()
   after=saved()
   gained=[i for i in ids if (not before['unlocked'].get(i) and after['unlocked'].get(i)) or (after['shards'].get(i,0)>before['shards'].get(i,0))]
   assert len(gained)==1 and after['packs']==before['packs']+1 and after['credits']-before['credits']==75 and sum(bool(x) for x in after['chests'])==0,(gained,after)
   target=gained[0];name=p.evaluate('(id)=>AFPGuideHost.minion(id).name',target)
   assert names==[name],(target,name,names,labels)
   assert labels and (('PARÇA' in labels[0]) if before['unlocked'].get(target) else ('YENİ' in labels[0])),labels
   step('03-first-chest',{'id':target,'name':name,'label':labels,'before':before,'after':after})
   tap('#chestRevealBackdrop .chestRevealClose:visible')
   # Reopen through the normal entry point if the chest overlay stays up.
   boot()
   stage='collection-and-detail'
   button('Desteler')
   slots=p.locator('#battlePrepOverlay .hmdDeckSlot.filled')
   slots.first.wait_for(state='visible')
   cards=p.locator('#battlePrepOverlay .hmdPoolCard')
   p.wait_for_function("document.querySelectorAll('#battlePrepOverlay .hmdPoolCard').length===59",timeout=20000)
   catalog=p.evaluate("""() => {
    const p=AFPGuideHost.profile(),b=__AFP171Bridge;
    return AF59Roster.ids().map(id=>{
      const n=document.querySelector('#battlePrepOverlay .hmdPoolCard[data-deck-type="'+id+'"]');
      return {id,name:AFPGuideHost.minion(id).name,energy:AFPGuideHost.minion(id).energy,
        rarity:b.getTrophyHeroInfo(id)?.rarity,locked:n?.classList.contains('locked'),
        level:+(p.heroLevels?.[id]||1),parts:+(p.shards?.[id]||0),starter:b.isStarterMinion(id),
        passLevel:b.passMinionLevel(id),trophyNeed:window.AFP36Col?.trophyNeed(id)??null,
        label:n?.getAttribute('aria-label')};
    });
   }""")
   assert len(catalog)==59 and set(x['id'] for x in catalog)==set(ids)
   for x in catalog:
    i=x['id'];x['role']=roles[i][0]
    assert x['rarity']==rarity[i] and x['energy']==roles[i][1] and isinstance(x['locked'],bool),x
    x['lock_source']='starter' if x['starter'] else ('premium entitlement' if x['passLevel'] else ('trophy route' if x['trophyNeed'] is not None else 'other route requires source verification'))
   (out/f'{w}-catalog.json').write_text(json.dumps(catalog,ensure_ascii=False,indent=2))
   fit=slots.evaluate_all("""es=>es.map(e=>{const r=e.getBoundingClientRect();return {slot:e.dataset.slot,x:r.x,y:r.y,w:r.width,h:r.height,hit:e.contains(document.elementFromPoint(r.x+r.width/2,r.y+r.height/2)),fit:r.x>=0&&r.y>=0&&r.right<=innerWidth&&r.bottom<=innerHeight};})""")
   assert len(fit)==12 and all(x['hit'] and x['fit'] for x in fit),fit
   assert p.locator('#battlePrepOverlay .hmdSpellRail .hmdSpellTile:visible').count()==2
   assert p.locator('#battlePrepOverlay [data-deck-preset]').count()==5
   step('04-collection-deck',{'slots':fit,'catalogCount':len(catalog)})
   pool=p.locator('#battlePrepOverlay .hmdPoolCard[data-deck-type="'+target+'"]')
   pool.scroll_into_view_if_needed();pool.tap()
   detail=p.locator('#hmdHeroDetailOverlay.open');detail.wait_for(state='visible')
   assert detail.get_attribute('data-hero-type')==target
   assert detail.locator('.hmdHeroDetailName').inner_text()==name
   assert detail.locator('#afp93Upgrade').is_visible()
   step('05-same-card-detail',{'id':target,'name':name,'stats':detail.locator('.hmdHeroDetailStats').inner_text(),'wallet':detail.locator('.afp93-wallet').inner_text()})
   detail.locator('.hmdHeroDetailClose').tap();detail.wait_for(state='hidden')
   stage='deck-placement'
   deck0=saved()['deck'];assert len(deck0)==12
   if target in deck0:
    old=deck0.index(target);dest=next(i for i in range(12) if deck0[i]!=target)
    srcslot=p.locator('#battlePrepOverlay .hmdDeckSlot[data-slot="'+str(old)+'"]')
    dst=p.locator('#battlePrepOverlay .hmdDeckSlot[data-slot="'+str(dest)+'"]')
    drag(srcslot,point(dst))
   else:
    dest=0;dst=p.locator('#battlePrepOverlay .hmdDeckSlot[data-slot="0"]')
    pool.scroll_into_view_if_needed();drag(pool,point(dst),hold=430)
   p.wait_for_function("(t)=>JSON.parse(localStorage.getItem('arenaForgeProProfileV19')).preparedDeckTypes[t.dest]===t.id",arg={'dest':dest,'id':target})
   placed=saved();assert len(placed['deck'])==12 and placed['deck']!=deck0 and placed['deck'][dest]==target
   step('06-card-placed',{'id':target,'old':deck0,'new':placed['deck'],'dest':dest})
   stage='first-post-reward-match'
   tap('#hmdStartBattle:visible')
   p.wait_for_function("AFPGuideHost.playing() && document.querySelector('#battleRoster .battlePick')",timeout=60000)
   step('07-match-start')
   played=None;t0=time.monotonic()
   while time.monotonic()-t0<165 and p.evaluate('AFPGuideHost.playing()'):
    q=p.locator('#battleRoster .battlePick[data-hero-type="'+target+'"].energy-ready:visible').first
    if q.count():
     t=battle_play(q)
     if t['deployedAfter']>t['deployedBefore'] and t['consumed']:played=t;break
    else:
     q=p.locator('#battleRoster .battlePick.energy-ready:visible').first
     if q.count():battle_play(q)
    p.wait_for_timeout(800)
   assert played and played['type']==target,{'reward':target,'hand':p.locator('#battleRoster .battlePick').count()}
   step('08-same-card-played',played)
   # Do not forge a result; let the match end using the normal UI.
   stage='match-result'
   t0=time.monotonic()
   while time.monotonic()-t0<195 and p.evaluate('AFPGuideHost.playing()'):
    q=p.locator('#battleRoster .battlePick.energy-ready:visible').first
    if q.count():battle_play(q)
    p.wait_for_timeout(1200)
   assert not p.evaluate('AFPGuideHost.playing()')
   p.wait_for_function("(n)=>(+AFPGuideHost.profile().battles||0)===n",arg=placed['battles']+1,timeout=15000)
   step('09-match-result',saved())
   stage='reopen'
   next_btn=p.get_by_role('button',name=re.compile(r'^Devam\s*[»›>]*$',re.I)).first
   if next_btn.is_visible():next_btn.tap()
   p.wait_for_timeout(1000);final=saved();boot();again=saved()
   assert all(again[k]==final[k] for k in ('identity','credits','xp','battles','wins','packs','unlocked','shards','levels','deck','presets')),{'final':final,'again':again}
   assert again['deck']==placed['deck']
   button('Desteler')
   p.locator('#battlePrepOverlay .hmdDeckSlot.filled').first.wait_for(state='visible')
   p.locator('#battlePrepOverlay .hmdDeckSlot[data-slot="'+str(dest)+'"]').tap()
   detail=p.locator('#hmdHeroDetailOverlay.open');detail.wait_for(state='visible')
   assert detail.get_attribute('data-hero-type')==target
   step('10-reopened-same-card',{'id':target,'deck':again['deck'],'packs':again['packs']})
   assert not errors,errors
   row['pass']=True
  except Exception as e:
   row['pass']=False;row['first_unfinished_stage']=stage;row['failure']=str(e);row['trace']=traceback.format_exc()
   try:capture('failure')
   except Exception:pass
   print(w,stage,type(e).__name__,str(e)[:600],flush=True)
  finally:
   (out/f'{w}-chain.json').write_text(json.dumps(row,ensure_ascii=False,indent=2))
   results.append(row);c.close()
 b.close()
(out/'summary.json').write_text(json.dumps({'sha256':sha,'results':results},ensure_ascii=False,indent=2))
assert all(r['pass'] for r in results),[(r['width'],r.get('first_unfinished_stage'),r.get('failure')) for r in results]
