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
          try{window.__AFPQueueFallbackBypass=true;window.__AFP171Bridge.startGame('arena');}finally{window.__afVsPass=false;}
        }""")
        p.wait_for_function("window.__AFP171Bridge.isPlaying() && ['arena','duel'].includes(window.__AF39.mode())",timeout=20000)
        timer=p.locator('#matchTime')
        t0=timer.text_content().strip()
        frames=[]
        for idx in range(3):
            f=out/f'{width}-entry-{idx}.png'
            p.screenshot(path=f)
            p.wait_for_timeout(350)
            frames.append(f.name)
        checks=p.evaluate('''() => Object.fromEntries(['#duelHeader','.duelTimerRow','#matchTime','.afMeta','#homeTowerScore','#enemyTowerScore','#gold','#battleRoster','#skill','#skill2'].map(sel=>{
            const e=document.querySelector(sel),s=getComputedStyle(e),r=e.getBoundingClientRect();
            return [sel,{text:e.textContent.trim().slice(0,90),display:s.display,visibility:s.visibility,x:r.x,y:r.y,w:r.width,h:r.height}];
        }))''')
        p.wait_for_function('t=>document.querySelector("#matchTime").textContent.trim()!==t',arg=t0,timeout=4000)
        t1=timer.text_content().strip()
        assert t0!=t1
        geom=p.evaluate('''() => Object.fromEntries(['#duelHeader','.duelProfile.home','.duelProfile.enemy','.duelProfile.home .duelInfo','.duelProfile.enemy .duelInfo','.duelProfile.home .af327CmdHud','.duelProfile.enemy .af327CmdHud','.duelProfile.home .af327CmdName','.duelProfile.enemy .af327CmdName','.duelProfile.home .duelMeta','.duelProfile.enemy .duelMeta'].map(sel=>{
            const e=document.querySelector(sel);if(!e)return [sel,null];const s=getComputedStyle(e),r=e.getBoundingClientRect();
            const q=document.createRange();q.selectNodeContents(e);const b=q.getBoundingClientRect();
            return [sel,{text:e.textContent.trim().slice(0,90),height:s.height,overflow:s.overflow,display:s.display,f:s.fontSize,clip:s.clipPath,x:r.x,y:r.y,w:r.width,h:r.height,inkTop:b.top,inkBottom:b.bottom}];
        }))''')
        rows.append({'width':width,'frames':frames,'controls':checks,'header':geom,'errors':errors,'ticks':[t0,t1]})
        assert not errors,errors
        c.close()
    browser.close()
srv.shutdown()
(out/'entry.json').write_text(json.dumps({'sha256':hashlib.sha256(doc).hexdigest(),'rows':rows},indent=2)+'\n')
