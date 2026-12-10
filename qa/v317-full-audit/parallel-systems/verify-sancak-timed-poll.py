#!/usr/bin/env python3
"""Isolated Chromium run through existing engine and offline initializer, not an online match."""
import json, os, sys, hashlib
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright

src, out, goal = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
doc=src.read_bytes()
assert hashlib.sha256(doc).hexdigest()=='205362b2842ffef77a902a3356b0f8d413528ff30bb37c373d4b4268ed7e1ddc'
out.mkdir(parents=True,exist_ok=True)
class Handler(BaseHTTPRequestHandler):
    def log_message(self,*_): pass
    def do_GET(self):
        if self.path != '/': self.send_error(404); return
        self.send_response(200); self.send_header('Content-Type','text/html; charset=utf-8'); self.send_header('Content-Security-Policy',"connect-src 'self'")
        self.end_headers()
        try: self.wfile.write(doc)
        except BrokenPipeError: pass
srv=ThreadingHTTPServer(('127.0.0.1',0),Handler)
Thread(target=srv.serve_forever,daemon=True).start()
rows=[]
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/chromium'),args=['--no-sandbox','--disable-dev-shm-usage'])
    for width in [int(sys.argv[4])]:
        errors=[]
        c=browser.new_context(viewport={'width':width,'height':360})
        c.add_init_script("""
          localStorage.setItem('afpFtueOffV1','1');
          const di=CanvasRenderingContext2D.prototype.drawImage;
          window.b04Draws=[];
          CanvasRenderingContext2D.prototype.drawImage=function(img,...rest){
            if(img===window.__AFPColossusBattleAssetsV36074?.images.idle){
              window.b04Draws.push(rest);
              if(window.b04Draws.length>60)window.b04Draws.shift();
            }
            return di.call(this,img,...rest);
          }
        """)
        c.route('**/*',lambda r:r.continue_() if r.request.url.startswith('http://127.0.0.1:') else r.abort())
        blocked_ws=[]
        p=c.new_page()
        p.on('websocket',lambda ws:blocked_ws.append(ws.url))
        p.on('pageerror',lambda e:errors.append(str(e)))
        print(width,"navigate",flush=True)
        p.goto(f'http://127.0.0.1:{srv.server_port}/',wait_until='load',timeout=90000)
        print(width,"loaded",flush=True)
        print("diag", p.evaluate("() => ({boot:window.afp309BootReady, net:!!window.AFPModeNetworkV1, home:!!window.__AF39, ui:!!window.AFPModeQueueUI, engine:!!window.AFPOnlineBattleInternal, body:document.body.innerText.slice(0,200)})"),errors[:12],flush=True)
        p.wait_for_function("window.afp309BootReady===true&&typeof window.__AFPStartColossusBotFallback==='function'",timeout=16000)
        print(width,"booted",flush=True)
        p.locator('button[data-act=guest]').first.click()
        p.locator('button[data-act=guest]').first.wait_for(state='hidden')
        print(width,"guest",flush=True)
        p.wait_for_function("window.AFP36 && window.__AFPModeQueueStatus && window.AFPModeNetworkV1",timeout=18000)
        print(width,"queue ready",flush=True)
        initial=p.evaluate("""() => ({guest:window.AFPModeNetworkV1.isGuest(),hasSession:window.AFPModeNetworkV1.hasSession(),queue:window.__AFPModeQueueStatus()})""")
        print(width,initial,flush=True)
        started=p.evaluate("""() => {
          window.timing0=performance.now();
          const r=window.AFP36.start('flag');return r;
        }""")
        print(width,"queue started",started,flush=True)
        milestones=[];last=None
        for i in range(320):
          state=p.evaluate("""() => {
            const q=window.__AFPModeQueueStatus();const running=window.__AFP171Bridge.isPlaying();
            return {ms:+(performance.now()-window.timing0).toFixed(1),stage:q.stage,remaining:q.remainingSeconds,room:q.peerRoom,realPvP:q.realPvP,
                    localOpponent:q.localOpponent,running,network:q.networkStatus};
          }""")
          marker=[state[k] for k in ('stage','remaining','realPvP','localOpponent','running')]
          if marker!=last:
            milestones.append(state);last=marker;print(width,state,flush=True)
          if state['running']:break
          p.wait_for_timeout(65)
        sample={'initial':initial,'result':started,'milestones':milestones,'mode':p.evaluate('window.__AF39.mode()'),'final':p.evaluate('window.__AFPModeQueueStatus()')}
        # A real actor on the opposite side confirms the started match is running, rather than merely changing a queue label.
        p.wait_for_function("window.__AFP295Debug.snap().units.some(u=>u.team==='enemy')",timeout=18000)
        battle=p.evaluate("() => {const s=window.__AFP295Debug.snap();return {playing:s.playing,lanes:s.lanes,enemyUnits:s.units.filter(u=>u.team==='enemy').length}}")
        p.screenshot(path=out/f'{width}-started.png',timeout=5000)
        row={'width':width,'sample':sample,'battle':battle,'blocked_ws':blocked_ws,'errors':errors}
        rows.append(row);print(json.dumps(row),flush=True);c.close()
    browser.close()
srv.shutdown()
(out/'result.json').write_text(json.dumps({'sha256':hashlib.sha256(doc).hexdigest(),'rows':rows},indent=2)+'\n')
for r in rows:
  s=r['sample'];m=s['milestones']
  assert s['initial']['guest'] and s['result']['queued'] is True,r
  first_search=next(x for x in m if x['stage']=='queue')
  first_found=next(x for x in m if x['stage']=='matched')
  started=next(x for x in m if x['running'])
  assert first_search['remaining']==10 and 9800<=first_found['ms']<=11500,r
  assert 13000<=started['ms']<=18000 and started['localOpponent'] and s['mode']=='flag',r
  assert not any(x['realPvP'] or x['room'] for x in m) and not r['blocked_ws'] and not r['errors'],r
  assert r['battle']['playing'] and r['battle']['enemyUnits']>=1 and len(r['battle']['lanes'])==3,r
