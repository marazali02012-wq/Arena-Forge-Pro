#!/usr/bin/env python3
"""Verify an isolated card queue against the real V317 battle engine; not a 2v2 match."""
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
const kolosusProbe=createKolosusV317Probe(AFP_LocalMatchAdapter,{seat:1,team:'A'});
window.__h10Probe={
 apply:row=>{
 const snapshot=()=>({energy:gold,deployed:matchStats.deployed,hand:[...battleHandSlots],allies:units.filter(u=>u.team==='ally').map(u=>({id:af330Uid(u),lane:u.lane,type:u.heroType||u.type}))});
 const before=snapshot(),answer=kolosusProbe.apply(row),after=snapshot();
 return {before,answer,after};
 },
 choices:()=>({inHand:battleHandSlots.filter(id=>af330ValidateAllyPlay({cardId:id,lane:1,x:.39}).ok),notInHand:Object.keys(battleCardMap).map(Number).filter(id=>!battleHandSlots.includes(id))})
};
"""
doc=raw.replace(marker,(here/'v317-bridge.js').read_bytes()+hook+marker)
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
 with subprocess.Popen(['node',str(here/'queue.cjs')],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True) as q, sync_playwright() as pw:
  def ask(op,**kw):
   q.stdin.write(json.dumps(dict(op=op,**kw))+'\n');q.stdin.flush()
   return json.loads(q.stdout.readline())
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
   p.wait_for_function("window.__AFP171Bridge.isPlaying() && window.__AF39.mode()==='boss' && window.__h10Probe.choices().inHand.length>0")
   choices=p.evaluate('window.__h10Probe.choices()')
   p.screenshot(path=str(out/'before.png'))
   def queued(seq,cid):
    card=dict(type='playCard',seq=seq,cardId=cid,lane=1,x=.39)
    assert ask('card',seat=1,card=card)=={'ok':True,'order':seq}
    return ask('peek')
   bad=queued(1,choices['notInHand'][0])
   rejected=p.evaluate('r=>window.__h10Probe.apply(r)',bad)
   assert rejected['answer']['result']['ok'] is False and rejected['answer']['result']['code']=='no_card' and rejected['before']==rejected['after'],rejected
   assert ask('ack',order=1)
   row=queued(2,choices['inHand'][0])
   played,retry=p.evaluate('r=>[window.__h10Probe.apply(r),window.__h10Probe.apply(r)]',row)
   verdict=played['answer']['result']
   assert verdict['ok'] and verdict['cost']>0,played
   count=verdict.get('spawnedCount') or 1
   assert played['before']['energy']-played['after']['energy']==verdict['cost']
   assert played['after']['deployed']==played['before']['deployed']+1
   assert len(played['after']['allies'])-len(played['before']['allies'])==count
   assert any(u['lane']==1 and u['id']==verdict['unit'] for u in played['after']['allies'])
   assert retry['answer']['duplicate'] and retry['before']==retry['after']
   assert ask('ack',order=2) and ask('peek') is None
   p.wait_for_timeout(350)
   p.screenshot(path=str(out/'after.png'))
   assert not errors,errors
   (out/'result.json').write_text(json.dumps(dict(width=width,sha256=sha,rejected=rejected,played=played,retry=retry,pageErrors=errors),ensure_ascii=False,indent=2)+'\n')
   print(width,'PASS',verdict,'rejected card, real spawn, exact cost, retry withheld, 0 page errors',flush=True)
   b.close()
  finally:q.stdin.close()
finally:srv.shutdown()
