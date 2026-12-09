#!/usr/bin/env python3
"""Relay fresh real V317 battle snapshots to four local sockets, not a 2v2 match."""
import hashlib, json, os, subprocess, sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
from playwright.sync_api import sync_playwright
here=Path(__file__).resolve().parent
src,out=map(Path,sys.argv[1:3])
width=int(sys.argv[3]) if len(sys.argv)>3 else 740
raw=src.read_bytes(); sha=hashlib.sha256(raw).hexdigest()
assert sha=='1f422eaca8033a59f7fcd5c8632d0110d4acd091fde3580c7fb80e6aa5353dd2'
marker=b'})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">'
assert raw.count(marker)==1
hook=b"""
window.__h10Probe={
 init:()=>{
 const engine={
 read:()=>({energy:gold,hand:battleHandSlots,disc:battleDiscardPile,queue:battleDeckQueue,draws:[...af264AllyDraws]}),
 write:s=>{gold=s.energy;battleHandSlots=s.hand;battleDiscardPile=s.disc;battleDeckQueue=s.queue;af264AllyDraws.splice(0,af264AllyDraws.length,...s.draws);},
 send:c=>AFP_LocalMatchAdapter.send(c)
 };
 window.h10OwnQA=createFourEngineProbe(engine,engine.read());
 return {hand:[...battleHandSlots],card:battleHandSlots.find(cardId=>af330ValidateAllyPlay({cardId,lane:1,x:.39}).ok),energy:gold};
 },
 ready:()=>battleHandSlots.some(cardId=>af330ValidateAllyPlay({cardId,lane:1,x:.39}).ok),
 batch:rows=>{
 const snapshot=()=>({deployed:matchStats.deployed,units:units.filter(u=>u.team==='ally').map(u=>({id:af330Uid(u),lane:u.lane})),
 seats:[1,2,3,4].map(s=>{const p=window.h10OwnQA.read(s);return {energy:p.energy,hand:p.hand};})});
 const before=snapshot();
 return {before,steps:rows.map(row=>{const result=window.h10OwnQA.apply(row);return {result,after:snapshot()}})};
 }
};
"""
doc=raw.replace(marker,(here/'../kolosus-four-engine/four.js').read_bytes()+hook+marker)
out.mkdir(parents=True,exist_ok=True)
class Handler(BaseHTTPRequestHandler):
 def log_message(self,*_):pass
 def do_GET(self):
  if self.path!='/':self.send_error(404);return
  self.send_response(200);self.send_header('Content-Type','text/html; charset=utf-8');self.end_headers()
  try:self.wfile.write(doc)
  except BrokenPipeError:pass
srv=ThreadingHTTPServer(('127.0.0.1',0),Handler)
Thread(target=srv.serve_forever,daemon=True).start()
errors=[]
try:
 with subprocess.Popen(['node',str(here/'../kolosus-engine-probe/queue.cjs')],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True) as q, subprocess.Popen(['node',str(here/'loopback.cjs'),'--stream',str(width),sha],cwd=here,stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True) as relay, sync_playwright() as pw:
  def ask(op,**kw):
   q.stdin.write(json.dumps(dict(op=op,**kw))+'\n');q.stdin.flush()
   return json.loads(q.stdout.readline())
  def broadcast(f,revision):
   relay.stdin.write(json.dumps(f)+'\n');relay.stdin.flush()
   assert json.loads(relay.stdout.readline())=={'seenBy':4,'revision':revision}
  try:
   b=pw.chromium.launch(executable_path=os.environ['CHROME'],args=['--no-sandbox','--disable-dev-shm-usage'])
   p=b.new_page(viewport={'width':width,'height':360})
   p.add_init_script("localStorage.setItem('afpFtueOffV1','1')")
   p.route('**/*',lambda r:r.continue_() if r.request.url.startswith('http://127.0.0.1:') else r.abort())
   p.on('pageerror',lambda e:errors.append(str(e)))
   p.goto(f'http://127.0.0.1:{srv.server_port}/',wait_until='load',timeout=90000)
   p.wait_for_function("window.afp309BootReady===true && typeof window.__AFPStartColossusBotFallback==='function'")
   p.locator('button[data-act=guest]').first.click()
   p.locator('button[data-act=guest]').first.wait_for(state='hidden')
   assert p.evaluate("window.__AFPSStartColossusBattleV36074()")
   p.wait_for_function("window.__AFP171Bridge.isPlaying() && window.__AF39.mode()==='boss' && window.__h10Probe.ready()")
   initial=p.evaluate("window.__h10Probe.init()")
   p.screenshot(path=str(out/'before.png'))
   rows=[]
   for seat,lane in enumerate([0,1,2,0],1):
    card=dict(type='playCard',seq=1,cardId=initial['card'],lane=lane,x=.18 if seat==1 else .39)
    assert ask('card',seat=seat,card=card)=={'ok':True,'order':seat}
   # One real engine call per queue head. Retry the fourth before ack.
   trace=[]
   first=None
   for seat in range(1,5):
    row=ask('peek'); assert row['seat']==seat
    run=p.evaluate('rows=>window.__h10Probe.batch(rows)',[row,row])
    applied,retry=run['steps']; assert applied['result']['result']['ok'],run
    assert retry['result']['duplicate'] and retry['after']==applied['after'],run
    if first is None:
     first=run['before'];broadcast(first,1)
    expected=initial['energy']-applied['result']['result']['cost']
    for i,st in enumerate(applied['after']['seats'],1):
     assert st['energy']==(expected if i==seat else run['before']['seats'][i-1]['energy']),run
     if i==seat:assert initial['card'] not in st['hand'],run
     else:assert st['hand']==run['before']['seats'][i-1]['hand'],run
    fresh={e['id']:e for e in applied['after']['units'] if e not in run['before']['units']}
    assert applied['result']['result']['unit'] in fresh and all(e['lane']==row['lane'] for e in fresh.values()),run
    trace.append(dict(row=row,before=run['before'],after=applied['after'],verdict=applied['result']))
    broadcast(applied['after'],seat+1)
    assert ask('ack',order=seat)
   assert ask('peek') is None
   assert trace[-1]['after']['deployed']==first['deployed']+4
   p.wait_for_timeout(250)
   p.screenshot(path=str(out/'after.png'))
   assert not errors,errors
   relay.stdin.write('end\n');relay.stdin.flush()
   coverage=json.loads(relay.stdout.readline())
   assert relay.wait(timeout=10)==0
   assert coverage['sharedRevisions']==5 and coverage['reconnectedAtRevision']==3
   (out/'coverage.json').write_text(json.dumps(coverage)+'\n')
   (out/'result.json').write_text(json.dumps(dict(width=width,sha256=sha,initial=initial,trace=trace,pageErrors=errors),ensure_ascii=False,indent=2)+'\n')
   print(width,'PASS',initial,'four seats spent separately, four play commands, shared PvE field, 0 page errors',flush=True)
   b.close()
  finally:q.stdin.close();relay.stdin.close()
finally:srv.shutdown()
