#!/usr/bin/env python3
"""Isolated Chromium run through existing engine and offline initializer, not an online match."""
import json, os, sys, hashlib, base64, io
from collections import deque
from PIL import Image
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
    browser=pw.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/chromium'),args=['--no-sandbox','--disable-dev-shm-usage','--proxy-server=127.0.0.1:9','--proxy-bypass-list=127.0.0.1'])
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


        p.get_by_role('button',name='ARENA',exact=True).first.click()
        print(width,'arena selected',flush=True)
        p.wait_for_timeout(350)
        p.get_by_role('button',name='SAVAŞ',exact=True).first.click()
        print(width,'savaş selected',flush=True)
        p.wait_for_timeout(350)
        start=p.locator('#hmdStartBattle')
        start.wait_for(state='visible')
        print(width,"deste hazır",flush=True)
        frames=deque(maxlen=290)
        p.evaluate("""()=>{window.__entryQA={};const observer=new MutationObserver(()=>{
         const q=document.querySelector('#afpModeOnlineQueueOverlay');
         const hw=document.querySelector('#hud.battle-live:not(.hide)');
         if(q&&!__entryQA.queueShown)__entryQA.queueShown=Date.now();
         if(!q&&__entryQA.queueShown&&!__entryQA.queueGone)__entryQA.queueGone=Date.now();
         if(hw&&!__entryQA.battle)__entryQA.battle=Date.now();
         });observer.observe(document.body,{subtree:true,childList:true,attributes:true,attributeFilter:['class','hidden']});
         }""")
        rect=start.bounding_box()
        assert rect and start.is_enabled()
        p.mouse.click(rect['x']+rect['width']/2,rect['y']+rect['height']/2)
        print(width,'clicked',flush=True)
        import time
        begin=time.time()
        while time.time()-begin<37:
            if time.time()-begin<8:
                p.wait_for_timeout(250);continue
            ts=time.time()
            data=p.screenshot(type='jpeg',quality=75,timeout=6000)
            frames.append((ts,base64.b64encode(data)))
            if p.evaluate('window.__entryQA.queueGone && Date.now()-__entryQA.queueGone>650'):break
            p.wait_for_timeout(55)
        p.locator('#hud.battle-live:not(.hide)').wait_for(state='visible',timeout=2000)
        clocks=p.evaluate("""()=>({...__entryQA,art:__AFPBattleSceneArtReady,ready:__AFPBattleSceneFrameReady,timer:document.querySelector('#matchTime').textContent})""")
        assert clocks.get('queueShown') and clocks.get('queueGone') and clocks.get('battle'),clocks
        p.screenshot(path=out/f'{width}-battle.png')

        band=[]
        for ts,data in frames:
            rel=round(ts*1000-clocks['queueGone'])
            if not -1200<=rel<=650:continue
            im=Image.open(io.BytesIO(base64.b64decode(data))).convert('RGB')
            dark=sum(max(rgb)<=28 for rgb in im.resize((110,55)).getdata())/6050
            band.append((rel,round(dark,4)))
            im.save(out/f'{width}-transition-{len(band):02}.webp',quality=80)
        assert len(band)>=5,band
        assert clocks['ready'] and clocks['art'] and not errors,(clocks,errors)
        row={'width':width,'events':clocks,'frames':band,'fully_dark_sample_count':sum(r>=.95 for _,r in band),'errors':errors}
        rows.append(row)
        print(row,flush=True)
        c.close()
    browser.close()
srv.shutdown()
(out/'result.json').write_text(json.dumps({'sha256':hashlib.sha256(doc).hexdigest(),'rows':rows},indent=2)+'\n')
