# Etkinlik görevi: 3 zafer / 800×360

Exact current DEV fc9cc97f08b2367dcee6b1a9ff73ab2024545d75ae69bcfc1265d166092c06bb / runtime 94f49ce. Local Chromium actual UI, network blocked, only win progress seeded; no claim of natural wins. 2 locked; 3 enables AL. One deliberate native active-profile Storage quota error produces one expected console error, no uncaught page error; memory and persisted profile retain 0 seals and zero receipt. Initial b6126 harness too-early retry timed out; exact current waits beyond the source's 650 ms per-action cooldown without overriding it. Actual retry grants +10 seals only, one win3 claim, unchanged 250 credits/0 trophies/zero purchases and other win target still 3/5. Repeat controls absent and fresh page matches. Exit 0; extracted original source handler mocks 4/4. No game bytes changed, no real account, device, or live claim. Screenshot visibly ALINDI and +10. Private proof SHA b3186d47ccf5f305a93716d7ded393d26d66a737852ac5bbb41fcd9d5a83b92a, owner-only verified.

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
result={'html':expected,'width':width,'errors':[],'consoleErrors':[],'checks':[]}
def flush(): (out/'result.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROMIUM'],args=['--no-sandbox','--disable-dev-shm-usage'])
 c=b.new_context(viewport={'width':width,'height':360},has_touch=True,is_mobile=True,reduced_motion='reduce')
 c.route('**/*',lambda q:q.continue_() if q.request.url==url or q.request.url.startswith('data:') else q.abort())
 c.add_init_script("localStorage.setItem('afpFtueOffV1','1')")
 def boot():
  p=c.new_page();p.on('pageerror',lambda e:result['errors'].append(str(e)))
  p.on('console',lambda msg:result['consoleErrors'].append(msg.text) if msg.type=='error' else None)
  p.goto(url,wait_until='load',timeout=90000)
  p.wait_for_function('window.afp309BootReady && window.AFXHub && window.AFP36Col',timeout=40000)
  g=p.locator('button[data-act=guest]:visible').first
  if g.count():g.tap()
  p.wait_for_function('window.AFPHomeV207.state().visible',timeout=24000)
  return p

 snap="""()=>{const f=x=>({credits:x.credits,trophies:x.trophies,event:{id:x.eventTrack?.id,wins:x.eventTrack?.progress?.wins||0,tokens:x.eventTrack?.tokens||0,claimed:x.eventTrack?.claimed||[],purchases:x.eventTrack?.purchases||[]}});return {memory:f(profile),saved:f(JSON.parse(localStorage.getItem('arenaForgeProProfileV19')||'{}'))}}"""
 def missions(p):
  p.evaluate("window.__AF324.go('event|missions')")
  p.get_by_text('3 zafer kazan',exact=True).and_(p.locator(':visible')).first.wait_for(state='visible',timeout=8000)
 def seed(p,wins):
  assert p.evaluate("""n=>{profile.eventTrack.progress.wins=n;return __AFP171Bridge.saveTrophyProfile()}""",wins)
  p.evaluate("window.__AF324.go('home')");missions(p)
 def claim(p):
  return p.locator('button[data-act="eventClaim:win3"]:visible,button[data-event-claim="win3"]:visible').first
 def available(p):
  return claim(p).count()==1 and claim(p).is_enabled()
 try:
  p=boot();missions(p);seed(p,2)
  result['locked']=p.evaluate(snap)
  assert result['locked']['saved']['event']['wins']==2 and not available(p)
  seed(p,3);before=p.evaluate(snap);result['eligible']=before
  assert before['saved']['event']['wins']==3 and before['saved']['event']['tokens']==0 and available(p)
  p.evaluate("""()=>{ const set=Storage.prototype.setItem;
   window.qaDenied=0;window.qaRestoreSet=()=>{Storage.prototype.setItem=set;delete window.qaRestoreSet};
   Storage.prototype.setItem=function(k,v){if(this===localStorage&&k==='arenaForgeProProfileV19'&&window.qaDenied===0){window.qaDenied++;window.qaRejectedAt=performance.now();throw new DOMException('Local QA only','QuotaExceededError')}return set.apply(this,arguments)};
  }""")
  try:
   claim(p).tap(timeout=5000);p.wait_for_function('window.qaDenied===1',timeout=5000)
   result['refused']=p.evaluate(snap);assert result['refused']==before
  finally:
   p.evaluate('window.qaRestoreSet?.()')
  p.evaluate("window.__AF324.go('home')");missions(p)
  assert available(p)
  # Honor the existing guarded-action 650 ms tap cooldown; do not bypass it.
  p.wait_for_function('performance.now()-window.qaRejectedAt>=675',timeout=4000)
  claim(p).tap(timeout=5000)
  p.wait_for_function("profile.eventTrack.claimed.includes('win3')",timeout=5000)
  after=p.evaluate(snap);result['after']=after
  for layer in ['memory','saved']:
   assert after[layer]['event']==dict(before[layer]['event'],tokens=10,claimed=['win3'])
   assert after[layer]['credits']==before[layer]['credits'] and after[layer]['trophies']==before[layer]['trophies']
  p.evaluate("window.__AF324.go('home')");missions(p);assert not available(p) and p.evaluate(snap)==after
  p.screenshot(path=str(out/'claimed.jpg'),type='jpeg',quality=86,timeout=6000)
  p.close();p=boot();missions(p)
  result['reopen']=p.evaluate(snap);assert not available(p) and result['reopen']==after and not result['errors']
  result['pass']=True
 finally:
  flush();c.close();b.close()
{
  "html": "fc9cc97f08b2367dcee6b1a9ff73ab2024545d75ae69bcfc1265d166092c06bb",
  "width": 800,
  "errors": [],
  "consoleErrors": [
    "Profil kaydı başarısız QuotaExceededError: Local QA only"
  ],
  "checks": [],
  "locked": {
    "memory": {
      "credits": 250,
      "trophies": 0,
      "event": {
        "id": "roots-awakening",
        "wins": 2,
        "tokens": 0,
        "claimed": [],
        "purchases": []
      }
    },
    "saved": {
      "credits": 250,
      "trophies": 0,
      "event": {
        "id": "roots-awakening",
        "wins": 2,
        "tokens": 0,
        "claimed": [],
        "purchases": []
      }
    }
  },
  "eligible": {
    "memory": {
      "credits": 250,
      "trophies": 0,
      "event": {
        "id": "roots-awakening",
        "wins": 3,
        "tokens": 0,
        "claimed": [],
        "purchases": []
      }
    },
    "saved": {
      "credits": 250,
      "trophies": 0,
      "event": {
        "id": "roots-awakening",
        "wins": 3,
        "tokens": 0,
        "claimed": [],
        "purchases": []
      }
    }
  },
  "refused": {
    "memory": {
      "credits": 250,
      "trophies": 0,
      "event": {
        "id": "roots-awakening",
        "wins": 3,
        "tokens": 0,
        "claimed": [],
        "purchases": []
      }
    },
    "saved": {
      "credits": 250,
      "trophies": 0,
      "event": {
        "id": "roots-awakening",
        "wins": 3,
        "tokens": 0,
        "claimed": [],
        "purchases": []
      }
    }
  },
  "after": {
    "memory": {
      "credits": 250,
      "trophies": 0,
      "event": {
        "id": "roots-awakening",
        "wins": 3,
        "tokens": 10,
        "claimed": [
          "win3"
        ],
        "purchases": []
      }
    },
    "saved": {
      "credits": 250,
      "trophies": 0,
      "event": {
        "id": "roots-awakening",
        "wins": 3,
        "tokens": 10,
        "claimed": [
          "win3"
        ],
        "purchases": []
      }
    }
  },
  "reopen": {
    "memory": {
      "credits": 250,
      "trophies": 0,
      "event": {
        "id": "roots-awakening",
        "wins": 3,
        "tokens": 10,
        "claimed": [
          "win3"
        ],
        "purchases": []
      }
    },
    "saved": {
      "credits": 250,
      "trophies": 0,
      "event": {
        "id": "roots-awakening",
        "wins": 3,
        "tokens": 10,
        "claimed": [
          "win3"
        ],
        "purchases": []
      }
    }
  },
  "pass": true
}

```
