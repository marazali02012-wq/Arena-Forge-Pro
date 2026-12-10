# Haftalık ve başarı ödülü aynı kayıtta | 800×360 shared DEV

Exact combined HTML 3431e70d77d682509dd8bb276f784a2d243b0be80d29bb82c6e909ff7d6e5b63, shared runtime c1606d033e5624ee0edddbbf104e9f0611bce4a3. No gameplay change. This is the final combination check, not the earlier independent branch tests. Two task eligibility counters prepared in a local guest profile, real UI interactions. Weekly 250→400, one w_b receipt. Synthetic quota refusal only for active V19 write containing win1: stays 400 and old w_b receipt is unchanged in both memory and storage; win1 remains available. Genuine retry adds only +50, both receipts persist once after reload, both buttons unavailable, cups unchanged. Exit 0 plus zero uncaught JS; only expected QuotaExceededError logged. Independently tested source both orders (week→fail ach and vice versa); reverse order not browser-claimed. Native local Chromium not C55 or live. Private proof checksum 24e771e22af73685c68939c7f19239d495ddd263211e2b0e8d02e9c30fa41295; no public artifacts or production change.

~~~text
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



 snap="""()=>{const f=x=>({credits:x.credits,trophies:x.trophies,weekly:x.af328?.weekly?.claimed||[],achievement:x.af328?.ach?.claimed||[]});return {memory:f(profile),saved:f(JSON.parse(localStorage.getItem('arenaForgeProProfileV19')||'{}'))}}"""
 def panel(page,kind):
  dialog,op,sel=('#afxWeek','openWeekly','.afx-q') if kind=='weekly' else ('#afxBadges','openBadges','.afx-bd')
  page.evaluate('AFXHub.'+op+'()')
  modal=page.locator(dialog)
  modal.wait_for(state='visible',timeout=7000)
  modal.get_by_text('Bu hafta 15 savaşa gir' if kind=='weekly' else 'İlk Zafer',exact=True).first.wait_for(state='visible',timeout=8500)
  return modal
 def tap_claim(page,modal,kind):
  cid='week:w_b' if kind=='weekly' else 'ach:win1'
  modal.locator(f'button[data-afx-claim="{cid}"]').tap(timeout=6500)
 def after(page):
  page.wait_for_function("!document.documentElement.classList.contains('afx-328silent')",timeout=9000)
  return page.evaluate(snap)
 def close(modal):
  modal.locator('button.afx-x').tap(timeout=4500);modal.wait_for(state='hidden',timeout=4000)
 try:
  p=boot()
  assert p.evaluate("""()=>{const d=new Date(),t=new Date(Date.UTC(d.getFullYear(),d.getMonth(),d.getDate()));t.setUTCDate(t.getUTCDate()+4-(t.getUTCDay()||7));const y=new Date(Date.UTC(t.getUTCFullYear(),0,1)),week=t.getUTCFullYear()+'-H'+String(Math.ceil(((t-y)/864e5+1)/7)).padStart(2,'0');profile.af328||={};profile.af328.weekly={week,progress:{battles:15,wins:0,abilities:0,portals:0},claimed:[]};profile.af328.stats||={};profile.af328.stats.wins=1;profile.af328.ach={claimed:[]};return __AFP171Bridge.saveTrophyProfile()}""")
  week=panel(p,'weekly')
  start=after(p);result['start']=start
  assert start['memory']==start['saved'] and not start['memory']['weekly'] and not start['memory']['achievement']
  tap_claim(p,week,'weekly');p.wait_for_function("profile.af328.weekly.claimed.includes('w_b')",timeout=8500)
  before=after(p);result['after_weekly']=before;flush()
  assert before['memory']==before['saved']==dict(start['saved'],credits=start['saved']['credits']+150,weekly=['w_b'])
  close(week);ach=panel(p,'achievement')
  p.evaluate("""()=>{const set=Storage.prototype.setItem;window.qaDenied=0;
    window.qaRestoreSet=()=>{Storage.prototype.setItem=set;delete window.qaRestoreSet};
    Storage.prototype.setItem=function(k,v){
     if(this===localStorage&&k==='arenaForgeProProfileV19'&&window.qaDenied===0&&
       JSON.parse(v).af328?.ach?.claimed?.includes('win1')){
      window.qaDenied++;window.qaRejectedAt=performance.now();throw new DOMException('Local QA only','QuotaExceededError');
     }return set.apply(this,arguments);
    };
  }""")
  try:
   tap_claim(p,ach,'achievement');p.wait_for_function('window.qaDenied===1',timeout=9000)
   result['ach_refused']=after(p);flush()
   assert result['ach_refused']==before and ach.locator('button[data-afx-claim="ach:win1"]').is_enabled()
  finally:
   p.evaluate('window.qaRestoreSet?.()')
  p.wait_for_function('performance.now()-window.qaRejectedAt>=700',timeout=4000)
  tap_claim(p,ach,'achievement');p.wait_for_function("profile.af328.ach.claimed.includes('win1')",timeout=9000)
  final=after(p);result['both_claimed']=final;flush()
  assert final['memory']==final['saved']==dict(before['saved'],credits=before['saved']['credits']+50,achievement=['win1'])
  p.screenshot(path=str(out/'achievement.jpg'),type='jpeg',quality=86,timeout=6000)
  p.close();p=boot()
  week=panel(p,'weekly')
  assert not week.locator('button[data-afx-claim="week:w_b"]').count()
  close(week);ach=panel(p,'achievement')
  assert not ach.locator('button[data-afx-claim="ach:win1"]').count() and not result['errors']
  result['reopen']=after(p);assert result['reopen']==final
  result['pass']=True
 finally:
  flush();c.close();b.close()
{
  "html": "3431e70d77d682509dd8bb276f784a2d243b0be80d29bb82c6e909ff7d6e5b63",
  "width": 800,
  "errors": [],
  "consoleErrors": [
    "Profil kaydı başarısız QuotaExceededError: Local QA only"
  ],
  "checks": [],
  "start": {
    "memory": {
      "credits": 250,
      "trophies": 0,
      "weekly": [],
      "achievement": []
    },
    "saved": {
      "credits": 250,
      "trophies": 0,
      "weekly": [],
      "achievement": []
    }
  },
  "after_weekly": {
    "memory": {
      "credits": 400,
      "trophies": 0,
      "weekly": [
        "w_b"
      ],
      "achievement": []
    },
    "saved": {
      "credits": 400,
      "trophies": 0,
      "weekly": [
        "w_b"
      ],
      "achievement": []
    }
  },
  "ach_refused": {
    "memory": {
      "credits": 400,
      "trophies": 0,
      "weekly": [
        "w_b"
      ],
      "achievement": []
    },
    "saved": {
      "credits": 400,
      "trophies": 0,
      "weekly": [
        "w_b"
      ],
      "achievement": []
    }
  },
  "both_claimed": {
    "memory": {
      "credits": 450,
      "trophies": 0,
      "weekly": [
        "w_b"
      ],
      "achievement": [
        "win1"
      ]
    },
    "saved": {
      "credits": 450,
      "trophies": 0,
      "weekly": [
        "w_b"
      ],
      "achievement": [
        "win1"
      ]
    }
  },
  "reopen": {
    "memory": {
      "credits": 450,
      "trophies": 0,
      "weekly": [
        "w_b"
      ],
      "achievement": [
        "win1"
      ]
    },
    "saved": {
      "credits": 450,
      "trophies": 0,
      "weekly": [
        "w_b"
      ],
      "achievement": [
        "win1"
      ]
    }
  },
  "pass": true
}

~~~
