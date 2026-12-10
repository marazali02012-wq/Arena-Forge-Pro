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
expected=sys.argv[5]
doc=src.read_bytes()
assert hashlib.sha256(doc).hexdigest()==expected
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
        p.evaluate("""() => {
          let seed=317;Math.random=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
          const prev=window.__AF39OnEnd;
          window.soloResult=[];
          window.__AF39OnEnd=function(...args){window.soloResult.push(args[0]);return prev?.apply(this,args);};
          window.__afVsPass=true;try{const ids=Object.keys(window.HERO_INFO).filter(t=>window.__AFP171Bridge.isActiveMinion(t));if(ids.length!==59)throw Error('Unexpected minion count');for(const t of ids){window.profile.unlocked[t]=true;window.profile.heroLevels[t]=20;}window.profile.trophies=400;window.profile.bestFloor=10;window.profile.wins=5;window.AFPDarkPass.unlock();window.profile.af35Secret={...(window.profile.af35Secret||{}),darkWins:3};if(!window.AFPSecret.unlock().ok||!window.AFPSecret.start().ok)throw Error('secret gate');}finally{window.__afVsPass=false;}
        }""")
        p.wait_for_function("window.__AFP171Bridge.isPlaying() && window.__AF39.mode()==='duel'",timeout=20000)
        snapshot="""() => {
          const p=window.__AFP171Bridge.getProfile(),l=window.__AFPModeRewardSystemV37858.status('secret');
          return {guide:p.afpGuide?{step:p.afpGuide.step,done:p.afpGuide.done,skip:p.afpGuide.skip,ok:p.afpGuide.ok,bonus:p.afpGuide.bonus}:null,raid:{level:(p.af35Secret?.stage||0)+1,darkWins:p.af35Secret?.darkWins||0},coins:p.credits,cups:p.trophies,chests:(p.battleChests||[]).filter(Boolean).length,ledger:l};
        }"""
        before=p.evaluate(snapshot)
        startup=p.evaluate("() => ({installed:!!document.getElementById('afpQ08ResultGuideCss'),hiddenGate:document.documentElement.classList.contains('afpQ08-result-visible')})")
        assert startup=={'installed':True,'hiddenGate':False},startup
        # Real mode / ordinary card input; never set a result or inject DOM.
        # Allow the actual opponent to finish the match for a stable result-dialog setup.
        p.wait_for_function("window.soloResult?.length===1",timeout=120000)
        b=p.evaluate("""() => ({values:window.soloResult})""")
        assert len(b['values'])==1 and b['values'][0]['kind']=='secret' 
        p.locator('#end.af39-res').wait_for(state='visible',timeout=10000)
        p.wait_for_timeout(3200)
        result_button=p.locator('#end .afqv-go').first
        result_button.wait_for(state='visible',timeout=10000)
        read="""() => {
          const guide=document.querySelector('#afpGuide');
          const btn=document.querySelector('#end .afqv-go');
          if(!guide||!btn) throw Error('guide or result action missing');
          const g=guide.getBoundingClientRect(),b=btn.getBoundingClientRect();
          const overlap=Math.max(0,Math.min(g.right,b.right)-Math.max(g.left,b.left))*Math.max(0,Math.min(g.bottom,b.bottom)-Math.max(g.top,b.top));
          const e=document.elementFromPoint(b.x+b.width/2,b.y+b.height/2);
          return {guide_display:getComputedStyle(guide).display,guide_text:guide.innerText||guide.textContent,overlap,center_hits_button:btn.contains(e),btn:[b.x,b.y,b.width,b.height],guide:[g.x,g.y,g.width,g.height]};
        }"""
        p.wait_for_function("document.documentElement.classList.contains('afpQ08-result-visible')",timeout=4000)
        state=p.evaluate(read)
        visual(p,out/f'{width}-result.png')
        settled=p.evaluate(snapshot)
        result_button.click()
        p.locator('#end.af39-res').wait_for(state='hidden',timeout=12000)
        p.wait_for_timeout(600)
        # Mode's exit can open its panel; close that panel by its real close action if present.
        mode_back=p.locator('#afxModeScreen [data-afx-ms="back"]').first
        if mode_back.is_visible():
            mode_back.click()
            p.wait_for_timeout(650)
        hub_back=p.locator('[data-afx-back]').first
        if hub_back.is_visible() and not p.locator('#afpGuide').is_visible():
            hub_back.click()
            p.wait_for_timeout(650)
        guide=p.locator('#afpGuide')
        guide.wait_for(state='visible',timeout=6500)
        restored={'visible':guide.is_visible(),'text':guide.text_content() if guide.count() else None,
            'gate':p.evaluate("document.documentElement.classList.contains('afpQ08-result-visible')")}
        visual(p,out/f'{width}-returned.png')
        after=p.evaluate(snapshot)
        p.close();p=c.new_page();p.on('pageerror',lambda e:errors.append(str(e)))
        p.goto(f'http://127.0.0.1:{srv.server_port}/',wait_until='load',timeout=90000)
        p.wait_for_function("window.afp309BootReady===true",timeout=20000)
        guest=p.locator('button[data-act=guest]').first
        if guest.is_visible():guest.click();guest.wait_for(state='hidden')
        readback=p.evaluate(snapshot)
        assert readback==after,{'readback':readback,'after':after}
        row={'boot':startup,'readback':readback,'native_result':b['values'][0],'width':width,'goal':goal,'before':before,'settled':settled,'after':after,'state':state,'restored':restored,'errors':errors}
        rows.append(row);print(json.dumps(row),flush=True)
        c.close()
    browser.close()
srv.shutdown()
(out/'result.json').write_text(json.dumps({'sha256':expected,'rows':rows},indent=2)+'\n')
for r in rows:
    assert not r['errors'] and r['settled']==r['after']==r['readback'],r
    v=r['native_result'];assert v['v']=='loss' and v['kind']=='secret'
    a,b=r['after'],r['before']
    assert a['coins']-b['coins']==v['gain']['credits'] and a['cups']-b['cups']==v['gain']['cups']
    assert a['ledger']['losses']-b['ledger']['losses']==1 and a['ledger']['wins']==b['ledger']['wins']
    assert r['state']['guide_display']=='none' and r['state']['overlap']==0 and r['restored']['visible']
    assert a['guide']['step']==1 and not a['guide']['done']
    msg=r['restored']['text']
    assert ('ilk zaferin' in msg) if r['goal']=='stock' else ('ilk zaferin' not in msg and "Sandığını açmak için SANDIKLAR'a gir." in msg),msg
