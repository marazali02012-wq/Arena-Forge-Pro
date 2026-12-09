#!/usr/bin/env python3
"""Isolated Chromium run through existing engine and offline initializer, not an online match."""
import json, os, sys, hashlib
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright

src, out, goal = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
doc=src.read_bytes()
sha=hashlib.sha256(doc).hexdigest()
assert sha=='488f27a7c6956699b9785b4e1b90e04a7076f62c101736207859954965336602'
marker=b'})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">'
assert doc.count(marker)==1
body=doc.replace(marker,Path(__file__).with_name('observe.js').read_bytes()+marker)
out.mkdir(parents=True,exist_ok=True)
class Handler(BaseHTTPRequestHandler):
    def log_message(self,*_): pass
    def do_GET(self):
        if self.path != '/': self.send_error(404); return
        self.send_response(200); self.send_header('Content-Type','text/html; charset=utf-8')
        self.end_headers()
        try: self.wfile.write(body)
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
          window.q06StartSky();
          window.__afVsPass=true;
          try{const r=window.AFP36.start('sky');if(!r?.ok)throw Error(JSON.stringify(r));}finally{window.__afVsPass=false;}
        }""")
        p.wait_for_function("window.__AFP171Bridge.isPlaying() && window.__AF39.mode()==='sky'",timeout=20000)
        before=p.evaluate("() => (() => { const v=window.__AFP171Bridge.getProfile();return {floor:v.af36Sky?.level||1,best:v.af36Sky?.highest||0,credits:v.credits,cups:v.trophies};})()")
        play_count=0
        captured=set()
        for i in range(390):
            state=p.evaluate("() => ({d:window.__AFP295Debug.snap(),result:window.soloResult,q:q06Tower.state()})")
            q=state['q']
            stages=[('spawn',q['spawn']),('walk',q['walk']),('normal',q['normalBoss']),('lightning',q['specialBoss']),('contact',q['shift'])]
            for name,condition in stages:
                if condition and name not in captured:
                    captured.add(name)
                    p.screenshot(path=out/f'{width}-{name}.png')
                    print(width,name,q,flush=True)
            if state['result']: break
            card=p.locator('#battleRoster .battlePick.energy-ready').first
            # Honest player strategy: let the boss approach; leave units on the other lanes
            # until it spawns, then use the boss lane. Never alter units, health or the clock.
            if q['t']>7 and card.count() and (rect:=card.bounding_box(timeout=2000)):
                x,y=rect['x']+rect['width']/2,rect['y']+rect['height']/2
                lane=q['lane'] if q['spawn'] else (play_count%3)
                p.mouse.move(x,y);p.mouse.down();p.mouse.move(width*.32,state['d']['lanes'][lane],steps=7);p.mouse.up()
                play_count+=1
            p.wait_for_timeout(360)
        p.wait_for_timeout(1400)
        p.screenshot(path=out/f'{width}-result.png')
        row={'width':width,'before':before,'after':p.evaluate("() => {const v=__AFP171Bridge.getProfile();return {floor:v.af36Sky?.level||1,best:v.af36Sky?.highest||0,credits:v.credits,cups:v.trophies};}"),'results':p.evaluate("window.soloResult"),'errors':errors,'drags':play_count,'observed':p.evaluate("q06Tower.state()"),'trace':p.evaluate("q06Tower.trace")}
        rows.append(row);print(json.dumps({k:v for k,v in row.items() if k!='trace'}),flush=True)
        c.close()
    browser.close()
srv.shutdown()
(out/'result.json').write_text(json.dumps({'sha256':hashlib.sha256(doc).hexdigest(),'rows':rows},indent=2)+'\n')
for r in rows:
    q=r['observed']
    assert not r['errors'] and len(r['results'])==1 and r['results'][0]['mode']=='sky',r
    assert r['before']['floor']==5 and r['before']['cups']==r['after']['cups'],r
    assert q['name']=='Fırtına Ejderi' and q['spawn']==1 and q['walk'] and q['normalBoss'] and q['normalAlly'] and q['specialBoss'], {k:v for k,v in r.items() if k!='trace'}
