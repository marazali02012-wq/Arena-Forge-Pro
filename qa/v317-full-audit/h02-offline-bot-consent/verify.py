import hashlib,json,re,sys,time
from pathlib import Path
from functools import partial
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from threading import Thread
from playwright.sync_api import sync_playwright
src=Path(sys.argv[1]);w=int(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
sha=hashlib.sha256(src.read_bytes()).hexdigest()
assert sha=="56fc91b8d440702c63b22076376bf91df7a243ccd5f9402e74e405e84d2af886"
srv=ThreadingHTTPServer(('127.0.0.1',18900+w),partial(SimpleHTTPRequestHandler,directory=src.parent))
Thread(target=srv.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{srv.server_port}/'; result={'sha':sha,'width':w,'errors':[]}
with sync_playwright() as pw:
 c=pw.chromium.launch_persistent_context(str(out/'offline-candidate-profile'),viewport={'width':w,'height':360},has_touch=True,executable_path='/workspace/shared/km-p0-natural/tools/chrome-headless-shell-linux64/chrome-headless-shell',args=['--no-sandbox','--disable-dev-shm-usage'])
 c.route('**/*',lambda r:r.continue_() if r.request.url.startswith(url) else r.abort())
 p=c.pages[0];p.on('pageerror',lambda e:result['errors'].append(str(e)[:300]))
 def boot():
  p.goto(url+src.name,wait_until='load',timeout=80000)
  p.wait_for_function('window.afp309BootReady===true',timeout=30000)
  g=p.locator('button[data-act=guest]:visible').first
  if g.count():g.tap(timeout=22000)
 def read():
  return p.evaluate("""() => {
   const get=k=>{const a=JSON.parse(localStorage.getItem('arenaForgeProProfileV19')||'{}');return a[k]};
   return {xp:get('xp'),credits:get('credits'),battles:get('battles')??0,wins:get('wins')??0,opened:get('packsOpened')??0,
     slots:(get('battleChests')||[]).map(s=>s?{type:s.type,startedAt:s.startedAt,readyAt:s.readyAt}:null)};
  }""")
 def drag(x,y,X,Y):p.mouse.move(x,y);p.mouse.down();p.mouse.move(X,Y,steps=11);p.mouse.up()
 try:
  boot()
  p.wait_for_timeout(1800)
  result['before']=base=read()
  assert base['battles']==base['wins']==2,base
  close=p.get_by_role('button',name='KAPAT',exact=True)
  for x in close.all():
   if x.is_visible():
    x.tap(timeout=2500)
    break
  arena=p.locator('button[data-home-action="mode:arena"]:visible').last
  arena.tap(timeout=10000)
  p.wait_for_timeout(850)
  result['pre_queue_buttons']=p.evaluate("""Array.from(document.querySelectorAll('button')).filter(e=>e.getClientRects().length).map(e=>[e.getAttribute('aria-label'),e.innerText.slice(0,70)]).slice(-70)""")
  p.screenshot(path=out/'offline-arena-entry.png')
  choose=p.get_by_role('button',name=re.compile(r'^SAVAŞ$|^SAVAŞA BAŞLA$|^RAKİP ARA$',re.I))
  def enter_queue():
   prep=p.get_by_role('button',name=re.compile(r'(?:⚔\s*)?SAVAŞA BAŞLA$',re.I)).last
   if not prep.is_visible(): choose.last.tap(timeout=10000)
   c.set_offline(True)
   assert p.evaluate('navigator.onLine') is False
   prep.tap(timeout=10000)
   result.setdefault('queue_samples',[])
   for _ in range(12):
    p.wait_for_timeout(1000)
    flag=p.evaluate('window.__AF39.playing()===true')
    result['queue_samples'].append(flag)
    assert not flag and read()==base
  enter_queue()
  bot=p.get_by_role('button',name=re.compile('BOTLA OYNA'))
  bot.wait_for(timeout=18000)
  result['bot_label']=bot.inner_text(timeout=6000);assert 'ÇEVRİM DIŞI' in result['bot_label'],result
  p.screenshot(path=out/'offline-explicit-offer.png')
  for _ in range(15):
   p.wait_for_timeout(850)
   assert not p.evaluate('window.__AF39.playing()===true'),'unexpected automatic bot battle'
   assert read()==base
  result['passive_no_battle']=True
  p.get_by_role('button',name='İPTAL',exact=True).last.tap(timeout=7000)
  bot.wait_for(state='hidden',timeout=7000)
  assert not p.evaluate('window.__AF39.playing()===true') and read()==base
  result['cancel_no_battle']=True
  if not p.get_by_role('button',name=re.compile('SAVAŞA BAŞLA')).last.is_visible() and not choose.last.is_visible():
   p.locator('button[data-home-action="mode:arena"]:visible').last.tap(timeout=9000)
  enter_queue()
  bot.wait_for(timeout=18000)
  bot.tap(timeout=7000)
  p.wait_for_function("window.__AF39.playing()===true",timeout=12000)
  result['explicit_bot_started']=True
  p.screenshot(path=out/'offline-explicit-battle.png')
  assert not result['errors'],result['errors']
 finally:
  (out/'OFFLINE-CANDIDATE.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n');c.close()
