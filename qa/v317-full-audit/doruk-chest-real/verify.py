#!/usr/bin/env python3
"""Exact V317 browser QA, real clock, click-through wins and an earned chest."""
import hashlib,json,os,sys,time,re
from pathlib import Path
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright

src,out,width=Path(sys.argv[1]),Path(sys.argv[2]),int(sys.argv[3])
out.mkdir(parents=True,exist_ok=True)
doc=src.read_bytes()
assert hashlib.sha256(doc).hexdigest()=='591a4bb8d0caa207abd48b1bb4871dca928bd3b1e6a84d6ac919286e48b94b7b'
class Handler(BaseHTTPRequestHandler):
 def log_message(self,*_):pass
 def do_GET(self):
  if self.path!='/':return self.send_error(404)
  self.send_response(200);self.send_header('Content-Type','text/html; charset=utf-8');self.send_header('Content-Length',str(len(doc)));self.end_headers();self.wfile.write(doc)
srv=ThreadingHTTPServer(('127.0.0.1',0),Handler)
origin=f'http://127.0.0.1:{srv.server_port}/'
Thread(target=srv.serve_forever,daemon=True).start()

errors=[];evidence={'width':width,'errors':errors}
def save(phase,**kw):
 evidence.update(kw,phase=phase)
 (out/'partial.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2))
 print(phase,flush=True)
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path=os.environ['CHROMIUM'],args=['--no-sandbox','--disable-dev-shm-usage'])
 c=browser.new_context(viewport={'width':width,'height':360})
 c.route('**/*',lambda r:r.continue_() if r.request.url.startswith(origin) else r.abort())
 def enter():
  p=c.new_page();p.on('pageerror',lambda e:errors.append(str(e)))
  p.goto(origin,timeout=90000,wait_until='load')
  p.wait_for_function('window.afp309BootReady===true',timeout=40000)
  g=p.locator('button[data-act=guest]').first
  if g.is_visible():g.click(timeout=10000);g.wait_for(state='hidden')
  return p
 def profile(p):
  return p.evaluate("""() => {const x=window.__AFP171Bridge.getProfile();return {battles:x.battles,wins:x.wins,xp:x.xp,credits:x.credits,opened:x.packsOpened||0,slots:(x.battleChests||[]).filter(Boolean),floor:x.towerFloor,trophies:x.trophies,unlocked:x.unlocked,shards:x.shards};}""")
 def drag(p):
  card=p.locator('#battleRoster .battlePick.energy-ready').first
  if not card.count() or not card.is_visible():return False
  box=card.bounding_box(timeout=2000)
  if not box:return False
  x,y=box['x']+box['width']/2,box['y']+box['height']/2
  q=p.evaluate('window.__AFP295Debug.snap()')
  p.mouse.move(x,y);p.mouse.down();p.mouse.move(width*.39,q['lanes'][1],steps=10);p.mouse.up()
  return True
 def close_reward(p):
  p.locator('#chestRevealBackdrop .chestRevealClose').click();p.locator('#chestRevealBackdrop').wait_for(state='hidden')
 def chest_panel(p, empty=False):
  p.get_by_role('button',name='Sandıklar',exact=True).first.click(timeout=12000)
  if empty:
   room=p.locator('.af40-chest-room:visible')
   room.wait_for(state='visible')
   slots=room.locator('article.af40-chest-slot.is-empty')
   assert slots.count()==4 and all(v.is_visible() for v in slots.all())
   assert not room.locator('button[data-chest-slot]').count()
  else:
   p.locator('button[data-chest-slot="0"][data-act="chestslot:0"]').first.wait_for(state='visible')
 def buttons(p):
  return p.get_by_role('button').all_inner_texts()
 p=enter()
 p.locator('#afpFtue [data-f=go]').wait_for(timeout=38000)
 p.locator('#afpFtue [data-f=go]').click()
 p.get_by_text('İLK SAVAŞ · 1/2',exact=True).wait_for(timeout=25000)
 assert drag(p)
 p.get_by_text('İLK SAVAŞ · 2/2',exact=True).wait_for(timeout=15000)
 p.wait_for_function('window.__AF39?.playing?.()===false',timeout=100000)
 p.wait_for_timeout(1300)
 training=profile(p);assert (training['wins'],training['battles'],training['credits'])==(1,1,300),training
 save('training',training=training)
 p.close();p=enter()
 chest_panel(p)
 p.get_by_role('button',name='SANDIĞI AÇ',exact=True).first.click(timeout=15000)
 p.locator('#chestRevealBackdrop .chestRevealCard').wait_for()
 close_reward(p)
 start=profile(p)
 assert start['opened']==1 and start['credits']==375 and start['slots']==[],start
 save('tutorial_chest_only',after_tutorial_chest=start)
 p.close();p=enter()
 p.get_by_role('button',name=re.compile(r'Diğer Modlar',re.I)).first.click(timeout=12000)
 p.screenshot(path=out/'modes.png')
 save('modes',visible_buttons=buttons(p))
 p.get_by_role('button',name=re.compile(r'Doruk Kulesi',re.I)).last.click(timeout=12000)
 p.screenshot(path=out/'tower-entry.png')
 save('tower_entry',tower_buttons=buttons(p))
 start_btn=p.locator('#afxModeScreen[data-mode=tower] [data-afx-ms=start]')
 start_btn.click(timeout=13000)
 p.wait_for_function("window.__AFP171Bridge.isPlaying()&&window.__AF39.mode()==='tower'",timeout=25000)
 moves=0
 for i in range(250):
  if not p.evaluate("window.__AFP171Bridge.isPlaying()"):break
  moves+=bool(drag(p))
  if i==15:p.screenshot(path=out/'battle.png')
  p.wait_for_timeout(650)
 else:raise AssertionError('Doruk battle did not reach natural end')
 p.wait_for_timeout(1200)
 won=profile(p)
 p.screenshot(path=out/'result.png')
 assert won['wins']==2 and won['battles']==2 and won['floor']==2 and won['credits']==619 and len(won['slots'])==1 and not won['slots'][0]['startedAt'],won
 assert moves>0
 save('doruk_win',moves=moves,doruk=won)
 p.close();p=enter()
 chest_panel(p);slot=p.locator('button[data-chest-slot="0"][data-act="chestslot:0"]').first
 elapsed_start=time.monotonic()
 slot.click()
 timed=profile(p)
 s=timed['slots'][0];assert s['type']=='small' and s['readyAt']-s['startedAt']==1800000
 slot.click()
 assert profile(p)==timed and not p.locator('#chestRevealBackdrop').count()
 p.screenshot(path=out/'early.png')
 p.close();p=enter();assert profile(p)==timed
 chest_panel(p)
 save('timer_real',started=timed,early_attempt=True)
 if os.environ.get('QA_PRECHECK_ONLY')=='1':sys.exit(0)
 p.get_by_role('button',name='SANDIĞI AÇ',exact=True).first.wait_for(timeout=1860000)
 elapsed=time.monotonic()-elapsed_start
 assert elapsed>=1799,elapsed
 p.get_by_role('button',name='SANDIĞI AÇ',exact=True).first.click()
 modal=p.locator('#chestRevealBackdrop')
 modal.wait_for()
 assert modal.locator('.chestRevealCard').count()==1
 p.screenshot(path=out/'reward.png')
 claimed=profile(p)
 assert claimed['credits']==timed['credits']+75 and claimed['opened']==timed['opened']+1 and not claimed['slots']
 assert (claimed['wins'],claimed['battles'],claimed['xp'],claimed['floor'],claimed['trophies'])==(timed['wins'],timed['battles'],timed['xp'],timed['floor'],timed['trophies'])
 close_reward(p)
 observed=[]
 for i in range(2):
  p.close();p=enter();observed.append(profile(p));assert observed[-1]==claimed,observed
 save('claimed_and_reopened',elapsed_seconds=elapsed,claimed=claimed,reopens=observed)
 chest_panel(p, empty=True)
 assert not p.get_by_role('button',name='SANDIĞI AÇ',exact=True).count()
 p.screenshot(path=out/'final-reopen.png')
 assert not errors,errors
 save('passed',elapsed_seconds=elapsed,claimed=claimed,reopens=observed)
 (out/'result.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2))
 browser.close()
srv.shutdown()
