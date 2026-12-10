# V317 DEV | Ödül avcısı, 740×360

Exact shared development HTML SHA256 b837987d6893b283f7c65cd35db5b783bed51216c685c0e4f23e2e18c54c7c52; runtime 6e26ac4cc279ac200da13fb597947418659ec1ca. Chromium local touch viewport, guest profile, network blocked, no game code change, process exit 0. Used a locally seeded ready Basit Sandık only; not natural loot provenance. Actual menu actions opened it and then claimed the task. Locked 0/1 beforehand; paned game UI showed +150 and ALINDI afterward. The ready chest and task were separate actual actions: 250→325→475, one chest and one `chests` task receipt, no battle or win increments. Same browser/session fresh page persisted both; repeat controls unavailable before and after fresh page. No uncaught JavaScript errors. Not physical-device or live verification. Previous fixtures failed on harness selectors/scope only; this fixture is the passing one.

Private QA ZIP SHA256 a69d28feebf61320ae7d71a242e33b05a010e2f03bd7e914202ab6a02675c022; Drive byte checksum and owner-only sharing independently confirmed. Raw JSON and reproducible script below; screenshot in private archive.

```text
import hashlib, json, os, sys
from pathlib import Path
from threading import Thread
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from playwright.sync_api import sync_playwright

source=Path(sys.argv[1]).read_bytes()
expected=sys.argv[4]
assert hashlib.sha256(source).hexdigest()==expected
width=int(sys.argv[2]); out=Path(sys.argv[3]); out.mkdir(parents=True,exist_ok=True)
class Handler(BaseHTTPRequestHandler):
 def log_message(self,*_): pass
 def do_GET(self):
  if self.path!='/': self.send_error(404); return
  self.send_response(200); self.send_header('Content-Type','text/html;charset=utf-8'); self.send_header('Content-Length',str(len(source))); self.end_headers()
  try: self.wfile.write(source)
  except BrokenPipeError: pass
server=ThreadingHTTPServer(('127.0.0.1',0),Handler)
Thread(target=server.serve_forever,daemon=True).start(); url=f'http://127.0.0.1:{server.server_port}/'
result={'html':expected,'width':width,'errors':[],'checks':[]}
def flush(): (out/'result.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROMIUM'],args=['--no-sandbox','--disable-dev-shm-usage'])
 c=b.new_context(viewport={'width':width,'height':360},has_touch=True,is_mobile=True,reduced_motion='reduce')
 c.route('**/*',lambda q:q.continue_() if q.request.url==url or q.request.url.startswith('data:') else q.abort())
 c.add_init_script("localStorage.setItem('afpFtueOffV1','1')")
 def boot():
  p=c.new_page();p.on('pageerror',lambda e:result['errors'].append(str(e)))
  p.goto(url,wait_until='load',timeout=90000)
  p.wait_for_function('window.afp309BootReady && window.AFXHub && window.AFP36Col',timeout=40000)
  g=p.locator('button[data-act=guest]:visible').first
  if g.count():g.tap()
  p.wait_for_function('window.AFPHomeV207.state().visible',timeout=24000)
  return p
 try:
  p=boot()
  snap="""()=>{const f=x=>({credits:x.credits,opened:x.packsOpened||0,day:x.dailyMissions?.date,progress:x.dailyMissions?.progress||{},claimed:x.dailyMissions?.claimed||[],slots:(x.battleChests||[]).map(o=>o?.id||null)});return{memory:f(profile),saved:f(JSON.parse(localStorage.getItem('arenaForgeProProfileV19')||'{}'))}}"""
  def missions(p):
   p.evaluate("window.__AF324.go('event|missions')")
   p.get_by_text('Ödül avcısı',exact=False).and_(p.locator(':visible')).first.wait_for(state='visible',timeout=8500)
  claim=lambda p:p.locator('button[data-act="claimMission:chests"]:visible,button[data-claim-mission="chests"]:visible').first
  missions(p); a=p.evaluate(snap);result['start']=a
  assert a['memory']['progress'].get('chests',0)==0 and (not claim(p).count() or claim(p).is_disabled())
  assert p.evaluate("""()=>{const n=Date.now();profile.battleChests=[{id:'qa-daily-mission-only',type:'small',earnedAt:n-3605000,startedAt:n-3605000,readyAt:n-5000},null,null,null];return __AFP171Bridge.saveTrophyProfile();}""")
  result['stage']='seeded';flush()
  p.evaluate("window.__AF324.go('packs')")
  slot=p.locator('button[data-chest-slot="0"][data-act="chestslot:0"]:visible').first
  slot.wait_for(state='visible',timeout=7000)
  result['stage']='packs';flush()
  open_btn=p.get_by_role('button',name='SANDIĞI AÇ',exact=True).and_(p.locator(':visible')).first
  if not open_btn.count(): slot.tap(timeout=4500)
  open_btn.tap(timeout=6500)
  overlay=p.locator('#chestRevealBackdrop');overlay.wait_for(state='visible',timeout=8000)
  after=p.evaluate(snap);result['after_chest']=after;flush()
  assert after['saved']['credits']==a['saved']['credits']+75 and after['saved']['opened']==a['saved']['opened']+1
  assert after['saved']['progress']['chests']==1 and after['saved']['claimed']==[]
  overlay.locator('.chestRevealClose').tap()
  missions(p);result['stage']='mission open';flush();claim(p).tap(timeout=8000);overlay.wait_for(state='visible',timeout=8500)
  assert 'GÖREV ÖDÜLÜ' in overlay.inner_text()
  final=p.evaluate(snap);result['after_task']=final;flush()
  assert final['saved']['credits']==after['saved']['credits']+150 and final['saved']['claimed']==['chests']
  assert final['saved']['opened']==after['saved']['opened'] and final['saved']['progress']==after['saved']['progress']
  overlay.locator('.chestRevealClose').tap();missions(p);assert not claim(p).count() or claim(p).is_disabled()
  p.screenshot(path=str(out/'done.jpg'),type='jpeg',quality=84,timeout=7000)
  p.close();p=boot();missions(p);assert not claim(p).count() or claim(p).is_disabled()
  again=p.evaluate(snap);result['after_reopen']=again;assert again==final and not result['errors']
  result['pass']=True
 finally:
  flush();c.close();b.close()
{
  "html": "b837987d6893b283f7c65cd35db5b783bed51216c685c0e4f23e2e18c54c7c52",
  "width": 740,
  "errors": [],
  "checks": [],
  "start": {
    "memory": {
      "credits": 250,
      "opened": 0,
      "day": "2026-12-10",
      "progress": {
        "battles": 0,
        "wins": 0,
        "chests": 0
      },
      "claimed": [],
      "slots": [
        null,
        null,
        null,
        null
      ]
    },
    "saved": {
      "credits": 250,
      "opened": 0,
      "day": "2026-12-10",
      "progress": {
        "battles": 0,
        "wins": 0,
        "chests": 0
      },
      "claimed": [],
      "slots": [
        null,
        null,
        null,
        null
      ]
    }
  },
  "stage": "mission open",
  "after_chest": {
    "memory": {
      "credits": 325,
      "opened": 1,
      "day": "2026-12-10",
      "progress": {
        "battles": 0,
        "wins": 0,
        "chests": 1
      },
      "claimed": [],
      "slots": [
        null,
        null,
        null,
        null
      ]
    },
    "saved": {
      "credits": 325,
      "opened": 1,
      "day": "2026-12-10",
      "progress": {
        "battles": 0,
        "wins": 0,
        "chests": 1
      },
      "claimed": [],
      "slots": [
        null,
        null,
        null,
        null
      ]
    }
  },
  "after_task": {
    "memory": {
      "credits": 475,
      "opened": 1,
      "day": "2026-12-10",
      "progress": {
        "battles": 0,
        "wins": 0,
        "chests": 1
      },
      "claimed": [
        "chests"
      ],
      "slots": [
        null,
        null,
        null,
        null
      ]
    },
    "saved": {
      "credits": 475,
      "opened": 1,
      "day": "2026-12-10",
      "progress": {
        "battles": 0,
        "wins": 0,
        "chests": 1
      },
      "claimed": [
        "chests"
      ],
      "slots": [
        null,
        null,
        null,
        null
      ]
    }
  },
  "after_reopen": {
    "memory": {
      "credits": 475,
      "opened": 1,
      "day": "2026-12-10",
      "progress": {
        "battles": 0,
        "wins": 0,
        "chests": 1
      },
      "claimed": [
        "chests"
      ],
      "slots": [
        null,
        null,
        null,
        null
      ]
    },
    "saved": {
      "credits": 475,
      "opened": 1,
      "day": "2026-12-10",
      "progress": {
        "battles": 0,
        "wins": 0,
        "chests": 1
      },
      "claimed": [
        "chests"
      ],
      "slots": [
        null,
        null,
        null,
        null
      ]
    }
  },
  "pass": true
}

```
