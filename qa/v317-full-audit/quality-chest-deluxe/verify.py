from playwright.sync_api import sync_playwright
from pathlib import Path
from http.server import SimpleHTTPRequestHandler,ThreadingHTTPServer
from threading import Thread
import os,json,hashlib
out=Path('evidence');out.mkdir(exist_ok=True)
a=b'function afOpenBattleChest(index){'
s=Path('candidate.html').read_bytes()
expected=os.environ.get('EXPECTED_SHA','6748de5e1b17395894f5b02b110afbc246711698b1e47d470aff9e03c4e0292c')
assert hashlib.sha256(s).hexdigest()==expected
t=b"""window.__chestLookQA={
 lock:v=>{af3259ProfileWriteLocked=v;},
 seed:(tier)=>{const n=trustedNow(),d=CHEST_TYPES[tier].duration;profile.battleChests=[{id:'qa-first',type:tier,earnedAt:n-d,startedAt:n-d+2700,readyAt:n+2700},{id:'qa-next',type:'small',earnedAt:n,startedAt:0,readyAt:0},null,null];},
 state:()=>{const saved=JSON.parse(localStorage.getItem('arenaForgeProProfileV19')||'{}');return {guards:[!!window.AFPV165Switching,!!window.AFPV165ProfileError,!!af3259ProfileWriteLocked,window.AFPLocalProfileV165?.isCurrentContext()],credits:profile.credits,opened:profile.packsOpened||0,ids:afBattleChestSlots().map(c=>c?.id??null),now:trustedNow(),readyAt:profile.battleChests[0]?.readyAt,savedCredits:saved.credits,savedOpened:saved.packsOpened||0};}
};\n"""
assert s.count(a)==1
Path('fixture.html').write_bytes(s.replace(a,t+a))
class S(SimpleHTTPRequestHandler):
 def log_message(self,*args):pass
sv=ThreadingHTTPServer(('127.0.0.1',0),S);Thread(target=sv.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{sv.server_port}/'
rows={}
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROMIUM'],args=['--no-sandbox','--disable-dev-shm-usage'])
 for w,tier,cost,n in [(w,t,c,n) for w in (740,800) for t,c,n in [('epic',350,3),('small',75,1),('battle',175,2)]]:
  cx=b.new_context(viewport=dict(width=w,height=360))
  cx.route('**/*',lambda r:r.continue_() if r.request.url.startswith(url) or r.request.url.startswith('data:') else r.abort())
  cx.add_init_script("localStorage.setItem('afpFtueOffV1','1')")
  p=cx.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.on('console',lambda m:print(m.type,m.text,flush=True) if 'Profil kaydı' in m.text else None)
  def boot():
   p.goto(url+'fixture.html',wait_until='load',timeout=90000)
   p.wait_for_function('window.afp309BootReady===true',timeout=30000)
   g=p.locator('button[data-act=guest]').first
   if g.is_visible():g.click();g.wait_for(state='hidden')
   p.wait_for_function('AFPHomeV207.state().visible')
  boot()
  p.evaluate('t=>__chestLookQA.seed(t)',tier)
  p.get_by_role('button',name='Sandıklar').first.click()
  selector='button[data-chest-slot="0"][data-act="chestslot:0"]'
  btn=p.locator(selector).first
  btn.wait_for(state='visible')
  snap=lambda:p.evaluate('__chestLookQA.state()')
  modal=p.locator('#chestRevealBackdrop')
  pre=snap();assert pre['readyAt']>pre['now']
  btn.click()
  assert not modal.count()
  assert snap()['ids']==pre['ids'] and snap()['credits']==pre['credits']
  p.screenshot(path=out/f'{w}-{tier}-waiting.png')
  p.wait_for_function("()=>__chestLookQA.state().readyAt<=__chestLookQA.state().now")
  p.get_by_role('button',name='SANDIĞI AÇ',exact=True).first.wait_for(state='visible')
  p.evaluate('__chestLookQA.lock(true)')
  btn.click()
  assert not modal.count()
  assert snap()['ids']==pre['ids'] and snap()['credits']==pre['credits'] and snap()['opened']==pre['opened']
  p.evaluate('__chestLookQA.lock(false)')
  p.wait_for_timeout(850)
  print('guards before second call',snap(),flush=True)
  p.get_by_role('button',name='SANDIĞI AÇ',exact=True).first.click()
  p.wait_for_timeout(150);print('after click',snap(),errors,flush=True);p.screenshot(path=out/f'{w}-{tier}-debug.png');modal.wait_for(state='visible',timeout=4500)
  fx=modal.locator('.afp-chest-layers');fx.wait_for(state='visible')
  assert modal.locator('.chestRevealCard').count()==n
  p.wait_for_function("()=>[...document.querySelectorAll('.afp-chest-layers img')].every(im=>im.complete&&im.naturalWidth>0)")
  for name,ms,cond in [('sealed',160,True),('burst',610,False),('open',1320,False)]:
   p.evaluate('(ms)=>document.querySelector("#chestRevealBackdrop").getAnimations({subtree:true}).forEach(a=>{a.pause();a.currentTime=ms})',ms)
   x=fx.evaluate("el=>({closed:+getComputedStyle(el.querySelector('.afp-chest-sealed')).opacity,open:+getComputedStyle(el.querySelector('.afp-chest-open')).opacity,different:el.querySelector('.afp-chest-sealed').src!==el.querySelector('.afp-chest-open').src})")
   assert x['different'] and (x['closed']>.88 and x['open']<.05 if cond else x['open']>.6),x
   p.screenshot(path=out/f'{w}-{tier}-{name}.png')
   if name=='open':
    boxes=modal.evaluate('''d=>{
      const box=e=>{const r=e.getBoundingClientRect();return {left:r.left,top:r.top,right:r.right,bottom:r.bottom}};
      return {chest:box(d.querySelector('.afp-chest-open')),cards:[...d.querySelectorAll('.chestRevealCard')].map(box),footer:box(d.querySelector('.chestRevealReward')),panel:box(d.querySelector('.chestRevealPanel'))};
    }''')
    assert min(c['left'] for c in boxes['cards']) >= boxes['chest']['right']+6,boxes
    assert all(c['right']<=boxes['panel']['right']-8 and c['bottom']<boxes['footer']['top'] for c in boxes['cards']),boxes

  if w==800 and tier=='epic':
   for j in range(8):
    p.evaluate('(ms)=>document.querySelector("#chestRevealBackdrop").getAnimations({subtree:true}).forEach(a=>{a.pause();a.currentTime=ms})',j*180)
    p.screenshot(path=out/f'clip-{j:02d}.png')
  post=snap()
  assert post['credits']==pre['credits']+cost and post['opened']==pre['opened']+1 and post['savedCredits']==post['credits'] and post['savedOpened']==post['opened']
  assert post['ids'][0] is None and post['ids'][1]=='qa-next'
  p.emulate_media(reduced_motion='reduce')
  p.wait_for_function("()=>[...document.querySelectorAll('.afp-chest-layers > *')].every(el=>getComputedStyle(el).animationName==='none')",timeout=3000)
  modal.get_by_role('button',name='DEVAM ET',exact=True).click();assert not modal.count()
  p.reload(wait_until='load',timeout=90000)
  p.wait_for_function('afp309BootReady===true')
  g=p.locator('button[data-act=guest]').first
  if g.is_visible():g.click();g.wait_for(state='hidden')
  again=snap();assert [again[k] for k in ['credits','opened','ids']]==[post[k] for k in ['credits','opened','ids']],(again,post)
  assert not errors,errors
  rows[f'{w}-{tier}']={'tier':tier,'credits_once':cost,'cards_shown':n,'early_no_animation':True,'rejected_save_no_animation_or_reward':True,'next_chest_preserved':True,'after_reload_unchanged':True,'reduce_motion':True,'layout':boxes}
  cx.close()
 b.close()
(out/'checks.json').write_text(json.dumps(rows,indent=2));print(rows)
