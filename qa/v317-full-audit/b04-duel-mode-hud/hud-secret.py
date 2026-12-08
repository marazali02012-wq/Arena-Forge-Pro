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
        p.evaluate("""() => {
          let seed=317;Math.random=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
          const prev=window.__AF39OnEnd;
          window.soloResult=[];
          window.__AF39OnEnd=function(...args){window.soloResult.push(args[0]);return prev?.apply(this,args);};
          window.__afVsPass=true;
          try{
          const access=window.AFPSecret; const denied=access.status();
          const guard=denied.unlocked?null:access.start();
          if(guard?.ok)throw Error('locked start succeeded');
          // Isolated guest gate fixture; no live account or progression claim.
          window.profile.trophies=400;window.profile.bestFloor=10;window.profile.wins=5;
          const dark=window.AFPDarkPass.unlock();if(!dark.ok)throw Error(JSON.stringify(dark));
          
          window.profile.af35Secret={...(window.profile.af35Secret||{}),darkWins:3};const opened=access.unlock();if(!opened.ok)throw Error(JSON.stringify(opened));
          window.b04Access={denied,guard,opened};
          const started=access.start();if(!started.ok)throw Error(JSON.stringify(started));
          }finally{window.__afVsPass=false;}
        }""")
        p.wait_for_function("window.__AFP171Bridge.isPlaying() && window.__AF39.mode()==='duel'",timeout=20000)
        p.wait_for_timeout(2500)
        row=p.evaluate("""() => {
            const el=document.querySelector('#enemyDifficultyLabel');
            const r=el.getBoundingClientRect(),wrap=el.closest('.duelSub').getBoundingClientRect();
            return {label:el.textContent, strip:document.querySelector('#battleProMode')?.textContent,
              width:r.width,x:r.x,right:r.right,viewport:innerWidth,wrapRight:wrap.right};
        }""")
        row.update(width_case=width,errors=errors,access=p.evaluate('window.b04Access'))
        rows.append(row);print(json.dumps(row),flush=True)
        p.screenshot(path=out/f'{width}.png')
        c.close()
    browser.close()
srv.shutdown()
(out/'result.json').write_text(json.dumps({'sha256':hashlib.sha256(doc).hexdigest(),'rows':rows},indent=2)+'\n')
assert all(not r['errors'] and r['label']==sys.argv[4] and 0<=r['x']<r['right']<=r['viewport'] for r in rows), rows
