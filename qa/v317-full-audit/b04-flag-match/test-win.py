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
    for width in ([int(sys.argv[4])] if len(sys.argv)>4 else (740,800)):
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
          try{const r=window.AFP36.start('flag');if(!r?.ok)throw Error(JSON.stringify(r));}
          finally{window.__afVsPass=false;}
        }""")
        p.wait_for_function("window.__AFP171Bridge.isPlaying() && window.__AF39.mode()==='flag'",timeout=20000)
        before=p.evaluate("() => window.__AFP171Bridge.getProfile().af36Flag??null")
        ledger_before=p.evaluate("() => window.__AFPModeRewardSystemV37858.status('flag')")
        play_count=0
        trace=[]
        mid_captured=False
        spawn_seen=False
        previous_damage=False
        for i in range(240):
            state=p.evaluate("""() => ({d:window.__AFP295Debug.snap(),result:window.soloResult,atlas:window.__AFPColossusLastDrawV360286?.kind})""")
            trace.append({k:state['d'][k] for k in ('playing','enemyHP','allyHP','lanes')})
            if state['d']['playing'] and (state['d']['enemyHP']<=0 or (state['d']['enemyHP']<26000 and not mid_captured)):
                if state['d']['enemyHP']<=0 and not (out/f'{width}-portal-zero.png').exists():
                    p.screenshot(path=out/f'{width}-portal-zero.png')
                elif not mid_captured:
                    p.screenshot(path=out/f'{width}-battle.png');mid_captured=True
            if state['result']: break
            card=p.locator('#battleRoster .battlePick.energy-ready').first
            if card.count() and (rect:=card.bounding_box(timeout=2000)):
                x,y=rect['x']+rect['width']/2,rect['y']+rect['height']/2
                p.mouse.move(x,y);p.mouse.down();p.mouse.move(width*.39,state['d']['lanes'][[0,2,1][play_count%3]],steps=9);p.mouse.up()
                play_count+=1
            p.wait_for_timeout(680)
        p.wait_for_timeout(1700)
        if state['result']: p.screenshot(path=out/f'{width}-result.png')
        row={'width':width,'before':before,'after':p.evaluate("() => window.__AFP171Bridge.getProfile().af36Flag??null"),'results':p.evaluate("window.soloResult"),'errors':errors,'drags':play_count,
             'trace':trace,'ledger_before':ledger_before,'ledger_after':p.evaluate("() => window.__AFPModeRewardSystemV37858.status('flag')")}
        rows.append(row);print(json.dumps(row),flush=True)
        c.close()
    browser.close()
srv.shutdown()
(out/'result.json').write_text(json.dumps({'sha256':hashlib.sha256(doc).hexdigest(),'rows':rows},indent=2)+'\n')
for r in rows:
    assert not r['errors'] and len(r['results'])==1 and r['before']['matches']==0 and r['after']['matches']==1, r
    result=r['results'][0]
    assert result['mode']=='flag' and result['kind']=='flag' and result['v']=='win', r
    assert r['after']['history'][0]['ally']>=90 and r['after']['wins']==1 and result['gain']['cups']==0, r
    assert any(s['enemyHP']==0 and s['playing'] for s in r['trace']), "No surviving tick after the portal fell"
