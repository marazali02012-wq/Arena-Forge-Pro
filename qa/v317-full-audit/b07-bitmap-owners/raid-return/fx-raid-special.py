#!/usr/bin/env python3
"""Isolated Chromium run through existing engine and offline initializer, not an online match."""
import json, os, sys, hashlib
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright

src, out, goal = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()==goal
marker=b'})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">'
assert raw.count(marker)==1
fx=b"""window.__afQAExtra=()=>({playing,menuHidden:$('menu').classList.contains('hide'),raidVisible:!$('afpBossRaidScreen')?.hidden,fx:AFP298_IMG.flatMap((i,k)=>i?[k]:[])});\n"""
doc=raw.replace(marker,Path(__file__).with_name('observe.js').read_bytes()+fx+marker)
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
        """)
        c.route('**/*',lambda r:r.continue_() if r.request.url.startswith('http://127.0.0.1:') else r.abort())
        c.add_init_script(path=Path(__file__).with_name('owners.js'))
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
          window.queenAuditLevel();
          window.__afpBossRaidOpenScreenV34065();
        }""")
        p.locator('#afpBossRaidScreen [data-afbr-action=start]').click()
        p.wait_for_function("window.__AFP171Bridge.isPlaying() && window.__AF39.mode()==='boss'",timeout=20000)
        before=p.evaluate("() => window.__afpBossRaidStateV34067()")
        play_count=0
        spawn_seen=False
        previous_damage=False
        for i in range(290):
            state=p.evaluate("""() => ({d:window.__AFP295Debug.snap(),result:window.soloResult,atlas:window.__AFPColossusLastDrawV360286?.kind})""")
            enemy=next((u for u in state['d']['units'] if u['boss']),None)
            if enemy and p.evaluate('window.queenAuditData.paint.some(o=>o.ok&&o.visualClass==="boss")') and not spawn_seen:
                p.screenshot(path=out/f'{width}-boss.png');spawn_seen=True
            if enemy and spawn_seen and p.evaluate('window.queenAuditData.hits.some(x=>x.from==="queen")') and not previous_damage:
                p.screenshot(path=out/f'{width}-attack.png');previous_damage=True
            if state['result']: break
            card=p.locator('#battleRoster .battlePick.energy-ready').first
            if card.count() and (rect:=card.bounding_box(timeout=2000)):
                x,y=rect['x']+rect['width']/2,rect['y']+rect['height']/2
                p.mouse.move(x,y);p.mouse.down();p.mouse.move(width*.39,state['d']['lanes'][1],steps=9);p.mouse.up()
                play_count+=1
            p.wait_for_timeout(680)
        p.wait_for_timeout(1200)
        if state['result']: p.screenshot(path=out/f'{width}-result.png')
        row={'width':width,'before':before,'after':p.evaluate("() => window.__afpBossRaidStateV34067()"),'results':p.evaluate("window.soloResult"),'errors':errors,'drags':play_count,'spawn_seen':spawn_seen,'attack_visible':previous_damage}
        row['fx_before']=p.evaluate('__afQAExtra()')
        row['bitmap_before']=p.evaluate('__b07Owners()')
        go=p.locator('[data-afqv-act="go"]:visible').first
        go.click(timeout=15000)
        p.wait_for_function("!window.__AF39.playing()&&document.querySelector('#end').classList.contains('hide')",timeout=12000)
        p.locator('#afpBossRaidScreen:visible').wait_for(timeout=10000)
        p.wait_for_timeout(250)
        row['bitmap_after']=p.evaluate('__b07Owners()')
        p.screenshot(path=out/f'{width}-returned.png')
        p.wait_for_timeout(13200)
        row['fx_after_13s']=p.evaluate('__afQAExtra()')
        rows.append(row);print(json.dumps(row),flush=True)
        c.close()
    browser.close()
srv.shutdown()
(out/'result.json').write_text(json.dumps({'sha256':hashlib.sha256(raw).hexdigest(),'rows':rows},indent=2)+'\n')
assert all(r['spawn_seen'] and len(r['results'])==1 and not r['errors'] for r in rows), rows

for r in rows:
 old=r['bitmap_before']['hd-image'];new=r['bitmap_after']['hd-image']
 assert old['bytesCreated']>old['bytesExplicitlyClosed'],'no HD strips in this natural match'
 assert new['bytesCreated']==new['bytesExplicitlyClosed'] and new['pending']==0,'raid result bypass leaves HD strips allocated'
 old_atk=r['bitmap_before']['attack-blob'];new_atk=r['bitmap_after']['attack-blob']
 assert old_atk['bytesCreated']>old_atk['bytesExplicitlyClosed'] and new_atk['bytesCreated']==new_atk['bytesExplicitlyClosed'] and new_atk['pending']==0
 assert r['after']['level']==r['before']['level']+1 and r['after']['wins']==r['before']['wins']+1

