#!/usr/bin/env python3
"""Isolated Chromium run through existing engine and offline initializer, not an online match."""
import json, os, sys, hashlib
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright

src, out, goal = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
doc=src.read_bytes()
out.mkdir(parents=True,exist_ok=True)
class Handler(BaseHTTPRequestHandler):
    def log_message(self,*_): pass
    def do_GET(self):
        if self.path != '/': self.send_error(404); return
        self.send_response(200); self.send_header('Content-Type','text/html; charset=utf-8')
        self.end_headers()
        try: self.wfile.write(doc)
        except BrokenPipeError: pass
srv=ThreadingHTTPServer(('127.0.0.1',0),Handler)
Thread(target=srv.serve_forever,daemon=True).start()
rows=[]
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/chromium'),args=['--no-sandbox','--disable-dev-shm-usage'])
    for width in (740,800):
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
        p=c.new_page()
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
        p.evaluate("""async () => {
          await window.__AFPColossusBattleAssetsV36074.ready;
          let seed=317;Math.random=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
          window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;
          try { window.__AFP171Bridge.startGame('duel'); }
          finally { window.__AFPQueueFallbackBypass=false;window.__afVsPass=false; }
          if(!window.__AFPStartColossusBotFallback())throw Error('offline match did not start');
        }""")
        p.wait_for_function("window.__AFP171Bridge.isPlaying()&&window.__AFPOnlineContext?.localBot&&window.__AFPColossusState?.lastElapsed>0.6")
        p.screenshot(path=out/f'{width}.png')
        p.wait_for_function("window.__AFPColossusState.lastElapsed>1.6")
        row=p.evaluate("""() => {
          const o=window.__AFPColossusState,c=window.__AFPOnlineContext,b=window.__AFPColossusBattleAssetsV36074;
          return {mode:c.modeId,bot:c.localBot,unranked:c.unranked,hp:o.hp,maxHp:o.maxHp,score:o.score,owner:o.owner,
            t:o.lastElapsed,portal:[window.__AFP295Debug.snap().allyHP,window.__AFP295Debug.snap().enemyHP],lanes:window.__AFP295Debug.snap().lanes,atlas:[b.images.idle.naturalWidth,b.images.idle.naturalHeight],
            drawn:window.b04Draws.length,frames:[...new Set(window.b04Draws.map(a=>a[0]+':'+a[1]))],coords:window.b04Draws.at(-1)||null};
        }""")
        row.update(width=width,errors=errors)
        rows.append(row)
        print(json.dumps(row),flush=True)
        c.close()
    browser.close()
srv.shutdown()
(out/'result.json').write_text(json.dumps({'sha256':hashlib.sha256(doc).hexdigest(),'rows':rows},indent=2)+'\n')
assert all(r['mode']=='colossus' and r['bot'] and r['unranked'] and r['hp']==r['maxHp']==1000 and r['score']=={'ally':0,'enemy':0} and r['owner'] is None and r['portal']==[39819,39819] and len(r['lanes'])==3 and r['atlas'][0]>0 and not r['errors'] for r in rows), rows
if goal=='visible':
    assert all(r['drawn']>0 and len(r['frames'])>=2 for r in rows), "Kolosus objective never painted a boss atlas frame"
