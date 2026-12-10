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
assert hashlib.sha256(doc).hexdigest()=='11a5f25f1a96384e813a81fbe46281ae457ce90c9e7fa6f3dfdaef1253968e62'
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
        p.evaluate("""() => {
          let seed=317;Math.random=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
          const prev=window.__AF39OnEnd;
          window.soloResult=[];
          window.__AF39OnEnd=function(...args){window.soloResult.push(args[0]);return prev?.apply(this,args);};
          const ids=Object.keys(window.HERO_INFO).filter(t=>window.__AFP171Bridge.isActiveMinion(t));if(ids.length!==59)throw Error('Unexpected minion count');for(const t of ids){window.profile.unlocked[t]=true;window.profile.heroLevels[t]=20;}
          if(!window.AFPModeQueueV2.startModeQueue('arena','arena'))throw Error('queue failed');
          if(window.__AFPOnlineContext?.active)throw Error('Unexpected online context');
        }""")
        p.wait_for_function("window.__AFP171Bridge.isPlaying() && window.__AF39.mode()==='duel'",timeout=20000)
        assert p.evaluate("window.__AFPModeQueueStatus().localOpponent && !window.__AFPModeQueueStatus().realPvP")
        snapshot="""() => {
          const p=window.__AFP171Bridge.getProfile(),l=window.__AFPModeRewardSystemV37858.status('arena');
          return {timeline:p.af328?.history||[],stats:{wins:p.af328?.stats?.wins||0,losses:p.af328?.stats?.losses||0},raid:{wins:p.wins},coins:p.credits,cups:p.trophies,chests:(p.battleChests||[]).filter(Boolean).length,ledger:l};
        }"""
        before=p.evaluate(snapshot)
        play_count=0
        spawn_seen=False
        previous_damage=False
        for i in range(180):
            state=p.evaluate("""() => ({d:window.__AFP295Debug.snap(),result:window.soloResult,atlas:window.__AFPColossusLastDrawV360286?.kind})""")
            if state['result']: break
            card=p.locator('#battleRoster .battlePick.energy-ready').first
            if card.count() and (rect:=card.bounding_box(timeout=2000)):
                x,y=rect['x']+rect['width']/2,rect['y']+rect['height']/2
                p.mouse.move(x,y);p.mouse.down();p.mouse.move(width*.39,state['d']['lanes'][1],steps=9);p.mouse.up()
                play_count+=1
            p.wait_for_timeout(680)
        if state['result']:
            p.locator('#end').wait_for(state='visible',timeout=12000)
            p.wait_for_timeout(3200)
            visual(p,out/f'{width}-result.png')
        results=p.evaluate("window.soloResult")
        snapshots=[p.evaluate(snapshot)]
        for i in (1,2):
            p.close()
            p=c.new_page();p.on('pageerror',lambda e:errors.append(str(e)))
            p.goto(f'http://127.0.0.1:{srv.server_port}/',wait_until='load',timeout=90000)
            p.wait_for_function("window.afp309BootReady===true",timeout=17000)
            guest=p.locator('button[data-act=guest]').first
            if guest.is_visible():
                guest.click();guest.wait_for(state='hidden')
            p.wait_for_timeout(1400)
            snapshots.append(p.evaluate(snapshot))
            visual(p,out/f'{width}-reopen-{i}.png')
        row={'width':width,'before':before,'after':snapshots[0],'reopen':snapshots[1:],'results':results,'errors':errors,'drags':play_count,'spawn_seen':spawn_seen,'attack_visible':previous_damage}
        rows.append(row);print(json.dumps(row),flush=True)
        c.close()
    browser.close()
srv.shutdown()
(out/'result.json').write_text(json.dumps({'sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'rows':rows},indent=2)+'\n')
for r in rows:
    assert len(r['results'])==1 and not r['errors'] and r['reopen']==[r['after'],r['after']]
    b,a=r['before'],r['after']; v=r['results'][0]
    assert v['kind']=='ranked' and v['v'] in ('loss','win')
    assert len(a['timeline'])==len(b['timeline'])+1 and a['timeline'][1:]==b['timeline']
    h=a['timeline'][0]
    assert h['mode'] in ('arena','duel') and h['res']==('W' if v['v']=='win' else 'L')
    assert h['cups']==a['cups']-b['cups']==v['gain']['cups'] and h.get('cupsBefore') is None
    assert a['coins']-b['coins']==v['gain']['credits'] and len(a['ledger']['history'])-len(b['ledger']['history'])==1
