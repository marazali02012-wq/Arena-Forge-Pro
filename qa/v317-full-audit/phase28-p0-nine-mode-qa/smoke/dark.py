#!/usr/bin/env python3
"""Exact Phase 28, localhost only. Actual Dark Passage unlock and battle buttons, card drags and natural victory/loss."""
import os, sys, json, hashlib, time
from pathlib import Path
from checkpoint import record as atomic
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright

src,out=map(Path,sys.argv[1:3])
width=int(sys.argv[3]) if len(sys.argv)>3 else 740
assert width in (740,800)
out.mkdir(exist_ok=True,parents=True)
with src.open('rb') as fh: sha=hashlib.file_digest(fh,'sha256').hexdigest()
assert sha=='79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73'
class LocalHtml(BaseHTTPRequestHandler):
 def log_message(self,*_):pass
 def do_GET(self):
  if self.path!='/': self.send_error(404); return
  self.send_response(200)
  self.send_header('Content-Length',str(src.stat().st_size))
  self.send_header('Content-Type','text/html; charset=utf-8')
  self.end_headers()
  try:
   with src.open('rb') as fh:
    for b in iter(lambda:fh.read(262144),b''):self.wfile.write(b)
  except (BrokenPipeError,ConnectionResetError):pass
server=ThreadingHTTPServer(('127.0.0.1',0),LocalHtml)
Thread(target=server.serve_forever,daemon=True).start()
origin=f'http://127.0.0.1:{server.server_port}/'
state="""()=>{const p=__AFP171Bridge.getProfile(), s=p.af35Secret||{}, l=window.__AFPModeRewardSystemV37858.status('dark');
return {unlocked:AFPDarkPass.status().unlocked,darkWins:s.darkWins||0,secretStage:s.stage||0,
credits:p.credits,cups:p.trophies,battles:p.battles||0,tokens:l.tokens,wins:l.wins,losses:l.losses,draws:l.draws,receipts:l.history.map(m=>({stage:m.stage,result:m.result,tokens:m.tokens}))};}"""
record={'sha256':sha,'width':width,'kind':'local Chromium solo Dark Passage natural mode result'}
errors=[]
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path=os.environ.get('CHROME','/workspace/shared/km-p0-natural/tools/chrome-headless-shell-linux64/chrome-headless-shell'),
  args=['--no-sandbox','--disable-dev-shm-usage','--proxy-server=127.0.0.1:9','--proxy-bypass-list=127.0.0.1'])
 cx=browser.new_context(viewport={'width':width,'height':360})
 cx.route('**/*',lambda r:r.continue_() if r.request.url.startswith(origin) or r.request.url.startswith('data:') else r.abort())
 cx.add_init_script("""(()=>{localStorage.setItem('afpFtueOffV1','1'); const Raw=WebSocket;
 window.WebSocket=new Proxy(Raw,{construct(){throw Error('QA Dark Passage is offline only');}});
 })()""")
 p=cx.new_page();p.on('pageerror',lambda e:errors.append(str(e)))
 def enter_page():
  p.goto(origin,wait_until='load',timeout=90000)
  p.wait_for_function("window.afp309BootReady===true && typeof window.AFXHub?.showMap==='function'")
  guest=p.locator('button[data-act=guest]').first
  if guest.is_visible():guest.click();guest.wait_for(state='hidden')
  p.wait_for_function('window.AFPHomeV207.state().visible')
 enter_page()
 p.evaluate("""()=>{let seed=317;Math.random=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
 const prior=window.__AF39OnEnd;window.darkQAEnds=[];window.__AF39OnEnd=function(...args){window.darkQAEnds.push(args[0]);return prior?.apply(this,args);};
 }""")
 cover=p.locator('button[data-home-action="mode:dark"]').first
 cover.scroll_into_view_if_needed(timeout=10000)
 cover.click(timeout=10000)
 mode=p.locator('#afxModeScreen[data-mode=dark]:not([hidden])')
 start=mode.locator('[data-afx-ms=start]')
 assert start.is_visible() and 'KİLİTLİ' in start.inner_text()
 before_locked=p.evaluate(state)
 assert not before_locked['unlocked']
 start.click()
 assert mode.is_visible() and not p.evaluate('__AFP171Bridge.isPlaying()')
 after_locked=p.evaluate(state)
 assert before_locked==after_locked
 record['lockedGate']={'before':before_locked,'after':after_locked,'started':False}
 p.screenshot(path=out/'dark-locked.png')
 # Synthetic existing eligible progression, not earned here. No minion/HP/energy or reward changes.
 p.evaluate("()=>{window.profile.trophies=400;window.profile.bestFloor=5;window.profile.wins=5;window.AFPHomeV207.refresh();}")
 mode.locator('button.afx-back[data-afx-ms=back]').click()
 p.wait_for_function('window.AFPHomeV207.state().visible')
 cover.scroll_into_view_if_needed(timeout=10000)
 cover.click(timeout=10000)
 unlock=mode.locator('[data-afx-ms=unlock]')
 unlock.wait_for()
 before_unlock=p.evaluate(state)
 unlock.click()
 p.wait_for_function('AFPDarkPass.status().unlocked')
 after_unlock=p.evaluate(state)
 assert not before_unlock['unlocked'] and after_unlock['unlocked']
 assert all(after_unlock[k]==before_unlock[k] for k in ('credits','tokens','cups','wins','losses','darkWins','battles','receipts'))
 record['unlock']={'before':before_unlock,'after':after_unlock,'requirements':p.evaluate('AFPDarkPass.status().reqs')}
 record['lobby']=mode.inner_text()
 p.screenshot(path=out/'dark-lobby.png')
 mode.locator('[data-afx-ms=rules]').click()
 guide=p.locator('dialog.af283-guide[open]')
 guide.wait_for()
 record['guide']=guide.inner_text()
 p.screenshot(path=out/'dark-guide.png')
 guide.locator('[data-af283-close]').click()
 guide.wait_for(state='hidden')
 record['before']=p.evaluate(state)
 assert record['before']==after_unlock
 start.click()
 p.wait_for_function("__AFP171Bridge.isPlaying() || !!document.querySelector('#afpModeOnlineQueueOverlay [data-choice=bot]')",timeout=12000)
 bot=p.locator('#afpModeOnlineQueueOverlay [data-choice=bot]')
 if bot.is_visible():
  record['startPath']='native guest offline option'
  record['offlineChoice']=bot.inner_text()
  p.screenshot(path=out/'dark-offline-choice.png')
  bot.click()
 else:
  record['startPath']='native direct local fight'
 p.wait_for_function("__AFP171Bridge.isPlaying() && __AF39.mode()==='duel' && document.getElementById('battleProMode')?.textContent.includes('KARANLIK GEÇİT')",timeout=30000)
 assert not p.evaluate('!!window.__AFPUseModeNetworkV1 || !!window.__AFPOnlineContext?.matchId')
 t=time.monotonic(); drags=0; observed_units=0; health=[]; live_capture=False; next_checkpoint=t
 atomic(out/'progress.json',{**record,'phase':'battle-start'})
 while time.monotonic()-t<180:
  b=p.evaluate("()=>({ended:window.darkQAEnds.length,d:__AFP295Debug.snap()})")
  if b['ended']:
   atomic(out/'progress.json',{**record,'phase':'engine-terminal','events':p.evaluate('window.'+('skyQAEnds' if 'dark'=='sky' else 'darkQAEnds')),'drags':drags})
   break
  d=b['d']; observed_units=max(observed_units,len(d['units']))
  pair=[d['allyHP'],d['enemyHP']]
  if not health or health[-1]!=pair:health.append(pair)
  if time.monotonic()>=next_checkpoint:
   next_checkpoint=time.monotonic()+12
   atomic(out/'progress.json',{**record,'phase':'battle-in-progress','drags':drags,'hp':pair,'seconds':round(time.monotonic()-t,2)})
  if not live_capture and observed_units>=3 and len(health)>3:
   p.screenshot(path=out/'dark-battle.png');live_capture=True
  card=p.locator('#battleRoster .battlePick.energy-ready:visible').first
  if card.count() and (box:=card.bounding_box(timeout=1800)):
   p.mouse.move(box['x']+box['width']/2,box['y']+box['height']/2)
   p.mouse.down();p.mouse.move(width*.39,d['lanes'][1],steps=9);p.mouse.up();drags+=1
  p.wait_for_timeout(680)
 record['seconds']=round(time.monotonic()-t,2)
 record.update(ends=p.evaluate('darkQAEnds'),drags=drags,peakUnits=observed_units,healthStates=health,errors=errors)
 (out/'progress.json').write_text(json.dumps(record,ensure_ascii=False,indent=2))
 assert len(record['ends'])==1 and observed_units>0 and drags>1 and len(health)>1 and not errors,record
 p.wait_for_timeout(1100)
 record['after']=p.evaluate(state)
 record['title']=p.locator('#endTitle').inner_text()
 record['resultUi']=p.locator('div.afqv:not([hidden])').first.inner_text() if p.locator('div.afqv:not([hidden])').count() else p.locator('#endText').text_content()
 record['nativeRewardDetail']=p.locator('#endText').text_content()
 p.screenshot(path=out/'dark-result.png')
 record['reopened']=[]
 for n in range(2):
  p.reload(wait_until='load',timeout=90000)
  p.wait_for_function('window.afp309BootReady===true')
  record['reopened'].append(p.evaluate(state));atomic(out/'progress.json',{**record,'phase':'reopened'})
 record['errors']=errors
 (out/'result.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n')
 r=record['ends'][0];a=record['after'];z=record['before']
 assert r['mode']=='duel' and r['kind']=='dark' and r['v'] in ('win','loss','draw') and not errors,record
 assert record['reopened']==[a,a] and len(a['receipts'])==len(z['receipts'])+1 and a['unlocked'],record
 reward={'win':(32,2,1),'loss':(-10,0,0),'draw':(0,0,0)}
 assert (a['cups']-z['cups'],a['tokens']-z['tokens'],a['darkWins']-z['darkWins'])==reward[r['v']],record
 assert a['credits']-z['credits']==r['gain']['credits'] and a['receipts'][0]['result']==r['v'],record
 assert a['secretStage']==z['secretStage'] and a['battles']-z['battles']==1,record
 assert (not r['gain']['credits']) or ('+'+str(r['gain']['credits'])) in record['resultUi'],record
 record['status']='PASS';atomic(out/'result.json',record)
 browser.close()
server.shutdown()
