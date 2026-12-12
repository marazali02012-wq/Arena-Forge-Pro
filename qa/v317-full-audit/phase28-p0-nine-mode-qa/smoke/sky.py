#!/usr/bin/env python3
"""Exact Phase 28, localhost only. Actual sky mode button, card drags and natural victory/loss."""
import os, sys, json, hashlib, time
from pathlib import Path
from checkpoint import record as atomic
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright
import hashlib
src,out=map(Path,sys.argv[1:3])
width=int(sys.argv[3]) if len(sys.argv)>3 else 740
assert width in (740,800)
out.mkdir(exist_ok=True,parents=True)
with src.open('rb') as f:sha=hashlib.file_digest(f,'sha256').hexdigest()
assert sha=='79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73'
candidate=True
size=src.stat().st_size
class LocalHtml(BaseHTTPRequestHandler):
 def log_message(self,*_):pass
 def do_GET(self):
  if self.path!='/': self.send_error(404); return
  self.send_response(200)
  self.send_header('Content-Length',str(size))
  self.send_header('Content-Type','text/html; charset=utf-8')
  self.end_headers()
  try:
   with src.open('rb') as f:
    for b in iter(lambda:f.read(262144),b''):self.wfile.write(b)
  except (BrokenPipeError,ConnectionResetError):pass
server=ThreadingHTTPServer(('127.0.0.1',0),LocalHtml)
Thread(target=server.serve_forever,daemon=True).start()
origin=f'http://127.0.0.1:{server.server_port}/'
state="""()=>{const p=__AFP171Bridge.getProfile(), s=p.af36Sky||{}, l=window.__AFPModeRewardSystemV37858.status('sky');
return {level:s.level||1, highest:s.highest||0, skyHistory:(s.history||[]).map(m=>({level:m.level,result:m.result})),
credits:p.credits,cups:p.trophies,battles:p.battles||0,tokens:l.tokens,wins:l.wins,losses:l.losses,draws:l.draws,receipts:l.history.map(m=>({stage:m.stage,result:m.result,tokens:m.tokens}))};}"""
record={'sha256':sha,'width':width,'kind':'local Chromium solo Sky Islands natural mode result'}
errors=[]
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path=os.environ.get('CHROME','/workspace/shared/km-p0-natural/tools/chrome-headless-shell-linux64/chrome-headless-shell'),
  args=['--no-sandbox','--disable-dev-shm-usage','--proxy-server=127.0.0.1:9','--proxy-bypass-list=127.0.0.1'])
 cx=browser.new_context(viewport={'width':width,'height':360})
 cx.route('**/*',lambda r:r.continue_() if r.request.url.startswith(origin) or r.request.url.startswith('data:') else r.abort())
 cx.add_init_script("""(()=>{localStorage.setItem('afpFtueOffV1','1'); const Raw=WebSocket;
 window.WebSocket=new Proxy(Raw,{construct(){throw Error('QA end-to-end Sky is offline only');}});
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
 const prior=window.__AF39OnEnd;window.skyQAEnds=[];window.__AF39OnEnd=function(...args){window.skyQAEnds.push(args[0]);return prior?.apply(this,args);};
 }""")
 cover=p.locator('button[data-home-action="mode:sky"]').first
 cover.scroll_into_view_if_needed(timeout=10000)
 cover.click(timeout=10000)
 mode=p.locator('#afxModeScreen[data-mode=sky]:not([hidden])')
 start=mode.locator('[data-afx-ms=start]')
 assert start.is_visible() and 'ADA 1' in start.inner_text()
 record['lobby']=mode.inner_text()
 p.screenshot(path=out/'sky-lobby.png')
 mode.locator('[data-afx-ms=rules]').click()
 guide=p.locator('dialog.af283-guide[open]')
 guide.wait_for()
 record['guide']=guide.inner_text()
 record['guideFit']=guide.evaluate("e=>({x:e.getBoundingClientRect().x,y:e.getBoundingClientRect().y,right:e.getBoundingClientRect().right,bottom:e.getBoundingClientRect().bottom,scrollWidth:e.scrollWidth,clientWidth:e.clientWidth})")
 if candidate:
  assert 'Genel maç ödülüne ek ada bonusu: +65 kredi.' in record['guide'] and '+2 Gök Kristali' in record['guide'],record['guide']
  g=record['guideFit'];assert g['x']>=0 and g['right']<=width and g['y']>=0 and g['bottom']<=360 and g['scrollWidth']==g['clientWidth'],g
  assert 'Zaferde +65 kredi' in record['lobby'],record['lobby']
 p.screenshot(path=out/'sky-guide.png')
 guide.locator('[data-af283-close]').click()
 guide.wait_for(state='hidden')
 record['before']=p.evaluate(state)
 start.click()
 p.wait_for_function("__AFP171Bridge.isPlaying() && __AF39.mode()==='sky' && AFP36.status().run.level===1",timeout=23000)
 t=time.monotonic(); drags=0; observed_units=0; health=[]; live_capture=False; next_checkpoint=t
 atomic(out/'progress.json',{**record,'phase':'battle-start'})
 while time.monotonic()-t<180:
  b=p.evaluate("()=>({ended:window.skyQAEnds.length,d:__AFP295Debug.snap()})")
  if b['ended']:
   atomic(out/'progress.json',{**record,'phase':'engine-terminal','events':p.evaluate('window.'+('skyQAEnds' if 'sky'=='sky' else 'darkQAEnds')),'drags':drags})
   break
  d=b['d']; observed_units=max(observed_units,len(d['units']))
  pair=[d['allyHP'],d['enemyHP']]
  if not health or health[-1]!=pair:health.append(pair)
  if time.monotonic()>=next_checkpoint:
   next_checkpoint=time.monotonic()+12
   atomic(out/'progress.json',{**record,'phase':'battle-in-progress','drags':drags,'hp':pair,'seconds':round(time.monotonic()-t,2)})
  if not live_capture and observed_units>=3 and len(health)>3:
   p.screenshot(path=out/'sky-battle.png');live_capture=True
  card=p.locator('#battleRoster .battlePick.energy-ready:visible').first
  if card.count() and (box:=card.bounding_box(timeout=1800)):
   p.mouse.move(box['x']+box['width']/2,box['y']+box['height']/2)
   p.mouse.down();p.mouse.move(width*.39,d['lanes'][1],steps=9);p.mouse.up();drags+=1
  p.wait_for_timeout(680)
 record['seconds']=round(time.monotonic()-t,2)
 record.update(ends=p.evaluate('skyQAEnds'),drags=drags,peakUnits=observed_units,healthStates=health,errors=errors)
 (out/'progress.json').write_text(json.dumps(record,ensure_ascii=False,indent=2))
 assert len(record['ends'])==1 and observed_units>0 and drags>1 and len(health)>1 and not errors,record
 p.wait_for_timeout(1100)
 record['after']=p.evaluate(state)
 record['title']=p.locator('#endTitle').inner_text()
 record['resultUi']=p.locator('div.afqv:not([hidden])').first.inner_text() if p.locator('div.afqv:not([hidden])').count() else p.locator('#endText').text_content()
 record['nativeRewardDetail']=p.locator('#endText').text_content()
 p.screenshot(path=out/'sky-result.png')
 record['reopened']=[]
 for n in range(2):
  p.reload(wait_until='load',timeout=90000)
  p.wait_for_function('window.afp309BootReady===true')
  record['reopened'].append(p.evaluate(state));atomic(out/'progress.json',{**record,'phase':'reopened'})
 record['errors']=errors
 (out/'result.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n')
 r=record['ends'][0];a=record['after'];z=record['before']
 assert r['mode']=='sky' and a['cups']==z['cups'] and not errors,record
 assert record['reopened']==[a,a] and len(a['skyHistory'])==len(z['skyHistory'])+1 and len(a['receipts'])==len(z['receipts'])+1,record
 assert (a['level'],a['tokens']-z['tokens'])==((2,2) if r['v']=='win' else (1,0)),record
 assert a['skyHistory'][0]['result']==r['v'] and a['receipts'][0]['result']==r['v'],record
 if candidate:
  assert r['v']=='win' and a['credits']-z['credits']==265 and '+265' in record['resultUi'] and a['battles']-z['battles']==1,record
 record['status']='PASS';atomic(out/'result.json',record)
 browser.close()
server.shutdown()
