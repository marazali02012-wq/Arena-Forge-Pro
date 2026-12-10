#!/usr/bin/env python3
"""Isolated Chromium run through existing engine and offline initializer, not an online match."""
import json, os, sys, hashlib
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright, TimeoutError as PageTimeout
def visual(p,path):
    try: p.screenshot(path=path,timeout=3000)
    except PageTimeout: print("Optional screenshot timeout",str(path),flush=True)

src, out, goal = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
doc=src.read_bytes()
assert hashlib.sha256(doc).hexdigest()=='19865bae4dbfaa2938ab7c476e9dae027c40a937164dc224d4afb28c1f81db29'
out.mkdir(parents=True,exist_ok=True)
class Handler(BaseHTTPRequestHandler):
    def log_message(self,*_): pass
    def do_GET(self):
        if self.path != '/': self.send_error(404); return
        self.send_response(200); self.send_header('Content-Type','text/html; charset=utf-8');self.send_header('Content-Security-Policy',"connect-src 'self'")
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
        portals={}
        ws=[];p.on('websocket',lambda e:ws.append(e.url))
        snap="""()=>{const p=window.__AFP171Bridge.getProfile();return {credits:p.credits,cups:p.trophies,opened:p.packsOpened||0,history:(p.af328?.history||[]).length,playing:window.__AFP171Bridge.isPlaying()}}"""
        before=p.evaluate(snap)
        for tab in ('raid','lhs'):
            p.evaluate("(tab)=>window.AFPCommunityEventCenterV36026.open(tab)",tab)
            pane=p.locator('#afpce')
            pane.wait_for(state='visible',timeout=7500)
            p.wait_for_timeout(900)
            state=p.evaluate("window.AFPCommunityEventCenterV36026.getStatus()")
            text=pane.inner_text()
            print(tab,text,flush=True)
            assert state['activeTab']==tab and not state['guildId']
            assert not p.evaluate("window.__AFPGuildRaidBattleContext?.active || window.__AFP171Bridge.isPlaying()")
            assert 'giriş' in text.lower() or 'bağlantı' in text.lower(),text
            portals[tab]={'state':state,'text':text}
            p.evaluate("window.AFPCommunityEventCenterV36026.close()")
        after=p.evaluate(snap)
        assert before==after and not errors and not ws,(before,after,errors,ws)
        rows.append({'width':width,'before':before,'after':after,'panels':portals,'errors':errors,'opened_sockets':ws})
        c.close()
    browser.close()
srv.shutdown()
(out/'result.json').write_text(json.dumps({'sha256':hashlib.sha256(doc).hexdigest(),'rows':rows},ensure_ascii=False,indent=2)+'\n')
