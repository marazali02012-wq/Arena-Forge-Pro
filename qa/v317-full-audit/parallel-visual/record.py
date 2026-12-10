"""Exact Arena HTML, isolated Chrome guest queue. Only scripted player inputs; no live network or state writes."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import hashlib,json,sys,time,os,base64
src=Path(sys.argv[1]).resolve(); out=Path(sys.argv[2]); width=int(sys.argv[3])
expected={'v319.html':'4ede02f15b2936a894c277b66479ba7462f1e32c9ebaa38e318e9690655d51f0','v320.html':'585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777'}
sha=hashlib.sha256(src.read_bytes()).hexdigest()
assert sha==expected[src.name]
out.mkdir(parents=True,exist_ok=False); (out/'frames').mkdir()
proof={'version':src.name,'sha':sha,'width':width,'height':360,'errors':[],'samples':[],'actions':[], 'capture':'CDP native page screencast; timestamps are wall clock, not exact engine frames'}
def save():
 (out/'trace.json').write_text(json.dumps(proof,ensure_ascii=False,indent=2)+'\n')
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROMIUM'],args=['--no-sandbox','--disable-dev-shm-usage','--disable-background-timer-throttling','--disable-renderer-backgrounding'])
 cx=b.new_context(viewport={'width':width,'height':360},has_touch=True,is_mobile=True,offline=True)
 cx.add_init_script("""(()=>{
  localStorage.setItem('afpFtueOffV1','1');
  let seed=317;Math.random=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
 })()""")
 cx.route('**/*',lambda r:r.continue_() if r.request.url.startswith(('file:','data:')) else r.abort())
 pg=cx.new_page();pg.on('pageerror',lambda e:proof['errors'].append(str(e)))
 frame_log=[]
 session=cx.new_cdp_session(pg)
 def capture(evt):
  try:
   n=len(frame_log)
   if n<18000:
    (out/'frames'/f'{n:05}.jpg').write_bytes(base64.b64decode(evt['data']))
    frame_log.append([n,evt['metadata'].get('timestamp')])
   session.send('Page.screencastFrameAck',{'sessionId':evt['sessionId']})
  except Exception as e:
   proof.setdefault('captureErrors',[]).append(str(e))
 session.on('Page.screencastFrame',capture)
 def state():
  return pg.evaluate("""()=>{const c=window.__AFPOnlineContext||{}, p=window.__AFP171Bridge?.getProfile?.(), raw=window.__AFP295Debug?.snap?.();
   return {started:!!window.__AFP171Bridge?.isPlaying?.(), ready:!!window.__AFPBattleSceneArtReady,
     localBot:!!c.localBot, active:!!c.active, reason:window.__AFPBotMatchReason??null,
     timer:document.querySelector('#matchTime')?.textContent,
     hp:[document.querySelector('#homeTowerScore')?.textContent,document.querySelector('#enemyTowerScore')?.textContent],
     energy:document.querySelector('#gold')?.textContent, score:[p?.wins,p?.losses,p?.credits,p?.trophies],
     result:window.qaResults||[], units:(raw?.units||[]).map(u=>[u.type??u.key??u.heroType??null,u.team,u.lane,u.x,u.hp]),
     laneY:raw?.lanes??[], rawElapsed:raw?.elapsed??raw?.t??null, resultText:[...document.querySelectorAll('[id*="esult"]')].filter(e=>e.checkVisibility()&&e.clientHeight>0&&e.closest('body')).map(e=>e.innerText?.slice(0,250)).filter(Boolean).slice(-12)};
  }""")
 try:
  pg.goto(src.as_uri(),wait_until='load',timeout=90000)
  pg.wait_for_function('window.afp309BootReady===true',timeout=22000)
  pg.locator('button[data-act=guest]').first.tap(timeout=22000)
  pg.wait_for_function('window.AFPHomeV207?.state().visible && window.AFPModeQueueV2?.startModeQueue',timeout=22000)
  pg.evaluate("""()=>{const original=window.__AF39OnEnd;window.qaResults=[];
    window.__AF39OnEnd=function(...args){window.qaResults.push(args[0]);return original?.apply(this,args)};}""")
  pg.screenshot(path=out/'guest.png')
  session.send('Page.startScreencast',{'format':'jpeg','quality':75,'maxWidth':width,'maxHeight':360,'everyNthFrame':1})
  t0=time.monotonic(); proof['epoch']=time.time()
  assert pg.evaluate("window.AFPModeQueueV2.startModeQueue('arena','arena')")
  pg.wait_for_function('window.__AFP171Bridge?.isPlaying?.()',timeout=30000)
  # Natural fallback path. Starting hand, energy, portal HP, combat clock and results are never written.
  pg.wait_for_function('window.__AFPBattleSceneArtReady===true',timeout=35000)
  live0=time.monotonic(); proof['entrySeconds']=round(live0-t0,3); proof['entryEpoch']=time.time()
  proof['initial']=state();print('entry',proof['entrySeconds'],proof['initial'],flush=True)
  pg.screenshot(path=out/'entry.png')
  ended=False; next_action=0; next_sample=0
  while time.monotonic()-live0<280:
   t=time.monotonic()-live0
   st=state()
   if t>=next_sample:
    proof['samples'].append({'wallSeconds':round(t,3),'frame':len(frame_log)-1,**st});next_sample+=1
    if int(t)%15==0:print('match',round(t,2),st['timer'],st['hp'],len(st['units']),len(proof['actions']),flush=True); save()
   if st['result'] or (t>3 and not st['started']):
    ended=True;break
   if t>=next_action:
    next_action=t+.70
    card=pg.locator('#battleRoster .battlePick.energy-ready:visible').first
    if card.count() and (box:=card.bounding_box(timeout=1500)) and len(st['laneY'])==3:
     n=len(proof['actions']);lane=(0,0,1,0,2,0)[n%6]
     y=st['laneY'][lane]
     if not 0<=y<=360: raise RuntimeError(('lane viewport mismatch',y,st))
     typ=card.get_attribute('data-hero-type') or card.inner_text().strip()[:40]
     pg.mouse.move(box['x']+box['width']/2,box['y']+box['height']/2)
     pg.mouse.down();pg.mouse.move(width*.37,y,steps=8);pg.mouse.up()
     proof['actions'].append([round(t,3),lane,typ])
   pg.wait_for_timeout(140)
  pg.wait_for_timeout(1500)
  pg.screenshot(path=out/'result.png')
  proof['final']=state()
  assert ended and len(proof['final']['result'])==1 and proof['actions'] and not proof['errors'],proof
  proof['pass']=True
 finally:
  try: session.send('Page.stopScreencast')
  except Exception as e: proof.setdefault('captureErrors',[]).append(str(e))
  proof['recordedFrames']=len(frame_log)
  (out/'frames.json').write_text(json.dumps(frame_log,separators=(',',':')))
  save()
  b.close()
