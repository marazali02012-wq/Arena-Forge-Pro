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
fx=b"window.__afQAColFx=()=>({playing,menuHidden:$('menu').classList.contains('hide'),effects:AFP298_IMG.flatMap((i,k)=>i?[k]:[])});\n"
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
          if(!window.__AFPSStartColossusBattleV36074())throw Error('Solo Kolosus entry failed');
        }""")
        p.wait_for_function("window.__AFP171Bridge.isPlaying() && window.__AF39.mode()==='boss'",timeout=20000)
        before=p.evaluate("() => window.__AFPColossusRaidReadV36074()")
        play_count=0
        spawn_seen=False
        previous_damage=False
        special_cap=False
        for i in range(160):
            state=p.evaluate("""() => ({d:window.__AFP295Debug.snap(),result:window.soloResult,atlas:window.__AFPColossusLastDrawV360286?.kind})""")
            enemy=next((u for u in state['d']['units'] if u['boss']),None)
            if enemy and state.get('atlas') and not spawn_seen:
                p.screenshot(path=out/f'{width}-boss.png');spawn_seen=True
            if enemy and spawn_seen and state.get('atlas')=='attack' and not previous_damage:
                p.screenshot(path=out/f'{width}-attack.png');previous_damage=True
            if not special_cap and p.evaluate('colBossRecords.special.length>0'):
                p.screenshot(path=out/f'{width}-special.png');special_cap=True
            if state['result']: break
            card=p.locator('#battleRoster .battlePick.energy-ready').first
            if card.count() and (rect:=card.bounding_box(timeout=2000)):
                x,y=rect['x']+rect['width']/2,rect['y']+rect['height']/2
                p.mouse.move(x,y);p.mouse.down();p.mouse.move(width*.39,state['d']['lanes'][1],steps=9);p.mouse.up()
                play_count+=1
            p.wait_for_timeout(680)
        if state['result']: p.screenshot(path=out/f'{width}-result.png')
        p.wait_for_timeout(1200)
        row={'width':width,'before':before,'after':p.evaluate("() => window.__AFPColossusRaidReadV36074()"),'results':p.evaluate("window.soloResult"),'errors':errors,'drags':play_count,'spawn_seen':spawn_seen,'attack_visible':previous_damage}
        row['fx_before']=p.evaluate('__afQAColFx()')
        row['bitmap_before']=p.evaluate('__b07Owners()')
        special=p.locator('#afpColossusReturnV36074:visible').first
        go=p.locator('[data-afqv-act="go"]:visible').first
        row['visible_special_button']=special.is_visible()
        row['return_label']=(special if row['visible_special_button'] else go).inner_text(timeout=12000)
        (special if row['visible_special_button'] else go).click(timeout=15000)
        p.wait_for_function("!window.__AF39.playing()&&document.querySelector('#end').classList.contains('hide')",timeout=12000)
        p.wait_for_timeout(300)
        row['bitmap_after']=p.evaluate('__b07Owners()')
        p.wait_for_timeout(13200)
        row['fx_after_13s']=p.evaluate('__afQAColFx()')
        row['result_menu']=p.evaluate("()=>({open:!!document.querySelector('#afxModeScreen:not([hidden])'),heading:(document.querySelector('#afxModeScreen')?.innerText||'').slice(0,140)})")
        p.screenshot(path=out/f'{width}-returned.png')
        row['boss_obs']=p.evaluate('colBossRecords');rows.append(row);print(json.dumps({k:v for k,v in row.items() if k!='boss_obs'}),flush=True)
        c.close()
    browser.close()
srv.shutdown()
(out/'result.json').write_text(json.dumps({'sha256':hashlib.sha256(raw).hexdigest(),'rows':rows},indent=2)+'\n')
assert all(r['spawn_seen'] and len(r['results'])==1 and not r['errors'] for r in rows), rows

for r in rows:
 assert r['result_menu']['open'] and ('KOLOS' in r['result_menu']['heading']),r['result_menu']
 for v in ('hd-image','attack-blob'):
  if v not in r['bitmap_before']:continue
  bm=r['bitmap_after'][v];assert bm['bytesCreated']==bm['bytesExplicitlyClosed'] and bm['pending']==0,v
