# Haftalık ve başarım ödülü, izole kaynak adayı

Exact shared fc9cc97f08b2367dcee6b1a9ff73ab2024545d75ae69bcfc1265d166092c06bb, scoped runtime candidate c5691a73ec175507ecdf18ec283202878e29df3bec56f53b10ee1ffe54ed79c5, no merge. Active original af328Claim in executing script mutates credit and receipt before save; wrapper derives success from live credit/receipt. Alternate escaped archival text unchanged. Mocked genuine source RED at weekly 250→400 and receipt w_b after a direct save false; persisted 250/no receipt. Two synchronous dispatch branches restore only credit and just-appended receipt when real save returns false, unchanged prices, cap, condition/id and success paths. Canonical save catches failed active V19 write and tolerates backup failures internally; rollback is only on false. Exact reverse cmp passed. Unit candidate 4/4: weekly and achievement refuse, then retry once; credit cap; locked/unknown. No actual browser acceptance yet. Browser fixture syntax OK and queued: real weekly UI benchmark 740/800, seed 15 progress only; one intentional pre-commit quota error scoped to V19 payload containing w_b. Private archive SHA 7329c5bbc20e32080ed91e5ac594f0befc7511007bdf374350b0e2d97dc4616f owner-only verified. No live/player/profile edits.

### apply.py

~~~text
import argparse
import hashlib
from pathlib import Path
p=argparse.ArgumentParser()
p.add_argument('--reverse',action='store_true')
p.add_argument('source',type=Path)
p.add_argument('output',type=Path)
args=p.parse_args()
source=args.source.read_bytes()
base='fc9cc97f08b2367dcee6b1a9ff73ab2024545d75ae69bcfc1265d166092c06bb'
pairs=[]
for ledger,t in [('ach','a'),('weekly','q')]:
 old=f"  p.{ledger}.claimed.push(id);profile.credits=Math.min(999999,(+profile.credits||0)+{t}.r);const ok=saveProfile();if(ok===false)return 'Ödül uygulandı ama kayıt doğrulanamadı.';return '';}}"
 new=f"  const beforeCredits=profile.credits;p.{ledger}.claimed.push(id);profile.credits=Math.min(999999,(+beforeCredits||0)+{t}.r);const ok=saveProfile();if(ok===false){{p.{ledger}.claimed.pop();profile.credits=beforeCredits;return 'Ödül kaydedilemedi. Tekrar dene.';}}return '';}}"
 pairs.append((old.encode(),new.encode()))
if not args.reverse:
 assert hashlib.sha256(source).hexdigest()==base
for old,new in pairs:
 if args.reverse: old,new=new,old
 assert source.count(old)==1
 source=source.replace(old,new,1)
if args.reverse:
 assert hashlib.sha256(source).hexdigest()==base
args.output.write_bytes(source)
print(hashlib.sha256(source).hexdigest(),len(source))
~~~

### check.cjs

~~~text
const fs=require('node:fs'),A=require('node:assert/strict'),vm=require('node:vm');
const source=fs.readFileSync(process.argv[2],'utf8');
function slice(start,end){const i=source.lastIndexOf(start);const j=source.indexOf(end,i);
 A.ok(i>=0&&j>i);return source.slice(i,j);}
const fn=slice('function af328Claim(kind,id){','\n/* ---------------- gelen kutusu');
const cfg=slice('var AF328_WEEKLY=','\n');
function create(credits=250){
 const p={weekly:{progress:{battles:15,wins:8},claimed:[]},ach:{claimed:[]}};
 const context={profile:{credits},af328P:()=>p,AF328_ACH:[{id:'a',goal:1,r:100}],af328AchVal:()=>1};
 let allowed=false,attempts=0;
 let disk={p:JSON.parse(JSON.stringify(p)),credits};
 context.saveProfile=()=>{attempts++;if(!allowed)return false;disk=JSON.parse(JSON.stringify({p,credits:context.profile.credits}));return true;};
 vm.createContext(context);vm.runInContext(cfg+'\n'+fn,context);
 return {context,p,save:()=>disk,allow:()=>{allowed=true},attempts:()=>attempts,claim:(id,k='week')=>context.af328Claim(k,id)};
}
for(const [kind,id,claimed,award] of [['week','w_b','weekly',150],['ach','a','ach',100]]){
 const g=create();A.ok(g.claim(id,kind));A.deepEqual([g.context.profile.credits,[...g.p[claimed].claimed],g.save().credits,g.save().p[claimed].claimed],[250,[],250,[]],kind+' rollback must restore live credit and receipt');
 g.allow();A.equal(g.claim(id,kind),'');A.ok(g.claim(id,kind));A.equal(g.attempts(),2);
 A.deepEqual([g.context.profile.credits,[...g.p[claimed].claimed],g.save().credits,g.save().p[claimed].claimed],[250+award,[id],250+award,[id]],kind+' once');
}
const cap=create(999999);A.ok(cap.claim('w_b'));A.equal(cap.context.profile.credits,999999);A.equal(cap.p.weekly.claimed.length,0);
cap.allow();A.equal(cap.claim('w_b'),'');A.equal(cap.context.profile.credits,999999);A.equal(cap.p.weekly.claimed.length,1);
const locked=create();locked.p.weekly.progress.battles=14;A.ok(locked.claim('w_b'));A.ok(locked.claim('bogus'));A.equal(locked.attempts(),0);
console.log('4 cases pass: weekly rollback/retry, achievement rollback/retry, capped balance, locked/unknown.');
~~~

### verify.py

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


 snap="""()=>{const f=x=>({credits:x.credits,trophies:x.trophies,week:x.af328?.weekly?.week,battles:x.af328?.weekly?.progress?.battles||0,claimed:x.af328?.weekly?.claimed||[]});return {memory:f(profile),saved:f(JSON.parse(localStorage.getItem('arenaForgeProProfileV19')||'{}'))}}"""
 def open_week(page):
  page.evaluate('AFXHub.openWeekly()')
  page.locator('#afxWeek:visible .afx-q').first.wait_for(state='visible',timeout=8000)
 def claim(page):
  return page.locator('#afxWeek:visible button[data-afx-claim="week:w_b"]')
 try:
  p=boot()
  assert p.evaluate("""()=>{const w=af328P().weekly;w.progress.battles=15;return __AFP171Bridge.saveTrophyProfile()}""")
  open_week(p);before=p.evaluate(snap);result['before']=before;flush()
  assert before['memory']==before['saved'] and before['saved']['battles']==15 and before['saved']['claimed']==[] and claim(p).is_enabled()
  p.evaluate("""()=>{const set=Storage.prototype.setItem;window.qaDenied=0;
    window.qaRestoreSet=()=>{Storage.prototype.setItem=set;delete window.qaRestoreSet};
    Storage.prototype.setItem=function(k,v){
     if(this===localStorage&&k==='arenaForgeProProfileV19'&&window.qaDenied===0&&
       JSON.parse(v).af328?.weekly?.claimed?.includes('w_b')){
      window.qaDenied++;window.qaRejectedAt=performance.now();throw new DOMException('Local QA only','QuotaExceededError');
     }return set.apply(this,arguments);
    };
  }""")
  try:
   claim(p).tap(timeout=6000);p.wait_for_function('window.qaDenied===1',timeout=9000)
   p.wait_for_function("!document.documentElement.classList.contains('afx-328silent')",timeout=9000)
   result['refused']=p.evaluate(snap);flush()
   p.screenshot(path=str(out/'refused.jpg'),type='jpeg',quality=86,timeout=8000)
   assert result['refused']==before,(before,result['refused'])
  finally:
   p.evaluate('window.qaRestoreSet?.()')
  p.wait_for_function('performance.now()-window.qaRejectedAt>=700',timeout=4000)
  claim(p).tap(timeout=7000)
  p.wait_for_function("profile.af328.weekly.claimed.includes('w_b')&&!document.documentElement.classList.contains('afx-328silent')",timeout=9000)
  after=p.evaluate(snap);result['after']=after;flush()
  for layer in ['memory','saved']:
   assert after[layer]==dict(before[layer],credits=before[layer]['credits']+150,claimed=['w_b'])
  assert not claim(p).count()
  p.screenshot(path=str(out/'claimed.jpg'),type='jpeg',quality=86,timeout=8000)
  p.close();p=boot();open_week(p)
  result['reopen']=p.evaluate(snap);assert not claim(p).count() and result['reopen']==after and not result['errors']
  result['pass']=True
 finally:
  flush();c.close();b.close()
~~~

### stock.log

~~~text
node:assert:152
  throw new AssertionError(obj);
  ^

AssertionError [ERR_ASSERTION]: week rollback must restore live credit and receipt
+ actual - expected

  [
+   400,
+   [
+     'w_b'
+   ],
    250,
    [],
-   250,
-   []
  ]

    at Object.<anonymous> (/tmp/arena-weekly-rollback/check.cjs:17:44)
    at Module._compile (node:internal/modules/cjs/loader:1929:14)
    at Object..js (node:internal/modules/cjs/loader:2060:10)
    at Module.load (node:internal/modules/cjs/loader:1651:32)
    at Module._load (node:internal/modules/cjs/loader:1443:12)
    at wrapModuleLoad (node:internal/modules/cjs/loader:261:19)
    at Module.executeUserEntryPoint [as runMain] (node:internal/modules/run_main:154:5)
    at node:internal/main/run_main_module:33:47 {
  generatedMessage: false,
  code: 'ERR_ASSERTION',
  actual: [ 400, [ 'w_b' ], 250, [] ],
  expected: [ 250, [], 250, [] ],
  operator: 'deepStrictEqual',
  diff: 'simple'
}

Node.js v24.22.3
~~~
