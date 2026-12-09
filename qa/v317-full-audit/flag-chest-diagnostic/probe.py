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
        chest_probe="""() => {
          const p=window.__AFP171Bridge.getProfile();
          const ch=x=>(Array.isArray(x?.battleChests)?x.battleChests:[]).filter(Boolean).map(c=>({id:c.id,type:c.type}));
          let disk=null;try{disk=JSON.parse(localStorage.getItem('arenaForgeProProfileV19'));}catch(_){}
          return {battleCount:+p.battles||0,guide:{started:!!p.afpGuide?.started,step:+p.afpGuide?.step||0,given:!!p.afpGuide?.snap?.given},
            live:ch(p),disk:ch(disk),onResult:!!document.querySelector('#end:not(.hide) [data-afqv-act="go"]')};
        }"""
        control=[p.evaluate(chest_probe)]
        p.reload(wait_until='load',timeout=90000)
        p.wait_for_function("window.afp309BootReady===true",timeout=17000)
        guest=p.locator('button[data-act=guest]').first
        if guest.is_visible():
            guest.click();guest.wait_for(state='hidden')
        p.wait_for_timeout(1400)
        control.append(p.evaluate(chest_probe))
        p.evaluate("""() => {
          let seed=317;Math.random=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
          const prev=window.__AF39OnEnd;
          window.soloResult=[];
          window.__AF39OnEnd=function(...args){window.soloResult.push(args[0]);return prev?.apply(this,args);};
          window.__afVsPass=true;try{const r=window.AFP36.start('flag');if(!r?.ok)throw Error(JSON.stringify(r));}finally{window.__afVsPass=false;}
        }""")
        p.wait_for_function("window.__AFP171Bridge.isPlaying() && window.__AF39.mode()==='flag'",timeout=20000)
        snapshot="""() => {
          const p=window.__AFP171Bridge.getProfile(),l=window.__AFPModeRewardSystemV37858.status('flag');
          return {raid:p.af36Flag,coins:p.credits,cups:p.trophies,chests:(p.battleChests||[]).filter(Boolean).length,ledger:l};
        }"""
        before=p.evaluate(snapshot)
        play_count=0
        spawn_seen=False
        previous_damage=False
        for i in range(440):
            state=p.evaluate("""() => ({d:window.__AFP295Debug.snap(),result:window.soloResult,atlas:window.__AFPColossusLastDrawV360286?.kind})""")
            if state['result']: break
            card=p.locator('#battleRoster .battlePick.energy-ready').first
            if card.count() and (rect:=card.bounding_box(timeout=2000)):
                x,y=rect['x']+rect['width']/2,rect['y']+rect['height']/2
                p.mouse.move(x,y);p.mouse.down();p.mouse.move(width*.39,state['d']['lanes'][[0,2,1][play_count%3]],steps=9);p.mouse.up()
                play_count+=1
            p.wait_for_timeout(680)
        if state['result']: p.screenshot(path=out/f'{width}-result.png')
        p.wait_for_timeout(1200)
        results=p.evaluate("window.soloResult")
        on_results=p.evaluate(chest_probe)
        p.wait_for_timeout(3800)
        still_results=p.evaluate(chest_probe)
        (out/'phase.json').write_text(json.dumps(dict(control=control,result=on_results,resultLater=still_results),indent=2)+'\n')
        go=p.locator('#end [data-afqv-act="go"]:visible')
        go.click(timeout=10000)
        p.wait_for_timeout(1800)
        home=p.evaluate(chest_probe)
        p.screenshot(path=out/f'{width}-home-guide.png')
        snapshots=[p.evaluate(snapshot)]
        probes=[]
        for i in (1,2):
            p.close()
            p=c.new_page();p.on('pageerror',lambda e:errors.append(str(e)))
            p.goto(f'http://127.0.0.1:{srv.server_port}/',wait_until='load',timeout=90000)
            p.wait_for_function("window.afp309BootReady===true",timeout=17000)
            guest=p.locator('button[data-act=guest]').first
            if guest.is_visible():
                guest.click();guest.wait_for(state='hidden')
            p.wait_for_timeout(1400)
            snapshots.append(p.evaluate(snapshot));probes.append(p.evaluate(chest_probe))
            p.screenshot(path=out/f'{width}-reopen-{i}.png')
        row={'width':width,'before':before,'after':snapshots[0],'reopen':snapshots[1:],'results':results,'errors':errors,'drags':play_count,'chestProbe':dict(control=control,result=on_results,resultLater=still_results,home=home,reopen=probes),'spawn_seen':spawn_seen,'attack_visible':previous_damage}
        rows.append(row);print(json.dumps(row),flush=True)
        c.close()
    browser.close()
srv.shutdown()
(out/'result.json').write_text(json.dumps({'sha256':hashlib.sha256(doc).hexdigest(),'rows':rows},indent=2)+'\n')
for r in rows:
    assert len(r['results'])==1 and r['results'][0]['v']=='win' and not r['errors'],r
    assert r['after']['raid']['wins']==1 and r['after']['ledger']['tokens']-r['before']['ledger']['tokens']==2,r
    assert r['after']['coins']-r['before']['coins']==260 and r['reopen']==[r['after'],r['after']],r

    p=r['chestProbe']
    assert all(x['battleCount']==0 and not x['live'] and not x['disk'] for x in p['control']),p
    assert all(x['onResult'] and x['battleCount']>=1 and not x['live'] and not x['disk'] for x in (p['result'],p['resultLater'])),p
    assert p['home']['guide']=={'started':True,'step':1,'given':True},p
    assert len(p['home']['live'])==1 and p['home']['live'][0]['id'].startswith('afguide-'),p
    assert p['home']['live']==p['home']['disk'] and all(x['live']==p['home']['live'] and x['disk']==p['home']['disk'] for x in p['reopen']),p
