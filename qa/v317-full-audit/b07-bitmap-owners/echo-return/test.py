#!/usr/bin/env python3
"""Isolated Chromium run through existing engine and offline initializer, not an online match."""
import json, os, sys, hashlib
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright

src, out, goal = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
raw=src.read_bytes()
marker=b'})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">'
assert raw.count(marker)==1
doc=raw.replace(marker,Path(__file__).with_name('trace.js').read_bytes()+marker)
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
        if goal=='level20':
            p.evaluate('echoAuditPrep()')
        p.evaluate("""() => {
          let seed=317;Math.random=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
          const prev=window.__AF39OnEnd;
          window.soloResult=[];
          window.__AF39OnEnd=function(...args){window.soloResult.push(args[0]);return prev?.apply(this,args);};
          window.AFPEchoEvent.open();
        }""")
        p.locator('[data-echo="start"]').click()
        p.wait_for_function("window.__AFP171Bridge.isPlaying() && window.__AF39.mode()==='echo'",timeout=20000)
        before=p.evaluate("() => window.__AFP171Bridge.echoStatus()")
        ledger_before=p.evaluate("() => window.__AFPModeRewardSystemV37858.status('echo')")
        play_count=0
        trace=[]
        wave_transitions=[]; last_wave=None
        spawn_seen=False
        previous_damage=False
        for i in range(530):
            state=p.evaluate("""() => ({d:window.__AFP295Debug.snap(),result:window.soloResult,atlas:window.__AFPColossusLastDrawV360286?.kind})""")
            samples=p.evaluate('echoBossSamples.slice(-1)')
            if samples and not spawn_seen:
                spawn_seen=True
                p.screenshot(path=out/f'{width}-boss-spawn.png')
                print('boss-spawn',samples[0],flush=True)
            if samples and not previous_damage and samples[0]['n']>=2:
                previous_damage=True
                p.screenshot(path=out/f'{width}-boss-crowd.png')
                print('boss-crowd',samples[0],flush=True)
            trace.append({k:state['d'][k] for k in ('playing','enemyHP','allyHP','lanes')})
            next_wave=p.locator('[data-echo-next]')
            if next_wave.is_visible():
                label=p.locator('#af203WaveTitle').inner_text()
                if label!=last_wave:
                    last_wave=label
                    record={'label':label,'hp_before':state['d']['allyHP'],'units_before':len(state['d']['units'])}
                    p.screenshot(path=out/f'{width}-wave-{len(wave_transitions)+1}.png')
                    next_wave.click()
                    dp=p.evaluate('window.__AFP295Debug.snap()')
                    record['hp_after']=dp['allyHP'];record['units_after']=len(dp['units'])
                    wave_transitions.append(record)
            if state['result']: break
            card=p.locator('#battleRoster .battlePick.energy-ready').first
            if card.count() and (rect:=card.bounding_box(timeout=2000)):
                pressure=[sum(u['team']=='enemy' and u['lane']==lane and u['hp']>0 for u in state['d']['units']) for lane in range(3)]
                lane=max(range(3),key=lambda j:(pressure[j],j==1)) if any(pressure) else [1,0,2][play_count%3]
                x,y=rect['x']+rect['width']/2,rect['y']+rect['height']/2
                p.mouse.move(x,y);p.mouse.down();p.mouse.move(width*.39,state['d']['lanes'][lane],steps=9);p.mouse.up()
                play_count+=1
            p.wait_for_timeout(680)
        p.wait_for_timeout(1700)
        if state['result']: p.screenshot(path=out/f'{width}-result.png')
        row={'width':width,'before':before,'after':p.evaluate("() => window.__AFP171Bridge.echoStatus()"),'results':p.evaluate("window.soloResult"),'errors':errors,'drags':play_count,
             'waves':wave_transitions,'trace':trace,'ledger_before':ledger_before,'ledger_after':p.evaluate("() => window.__AFPModeRewardSystemV37858.status('echo')")}
        row['bitmap_before']=p.evaluate('__b07Owners()')
        go=p.locator('[data-afqv-act="go"]:visible').first;go.click(timeout=15000)
        p.wait_for_function("!window.__AF39.playing()&&document.querySelector('#end').classList.contains('hide')",timeout=12000)
        p.wait_for_timeout(300)
        row['bitmap_after']=p.evaluate('__b07Owners()')
        row['return_menu']=p.evaluate("()=>({visible:!!document.querySelector('#afxModeScreen:not([hidden])'),text:(document.querySelector('#afxModeScreen')?.innerText||'').slice(0,140)})")
        p.screenshot(path=out/f'{width}-returned.png')
        row['boss']=p.evaluate('echoBossSamples');row['profile_fixture']=goal;rows.append(row);print(json.dumps({k:v for k,v in row.items() if k not in ('trace','boss')}),flush=True)
        c.close()
    browser.close()
srv.shutdown()
(out/'result.json').write_text(json.dumps({'sha256':hashlib.sha256(raw).hexdigest(),'rows':rows},indent=2)+'\n')
for r in rows:
    assert not r['errors'] and len(r['results'])==1 and r['results'][0]['mode']=='echo', r
    assert all(w['hp_before']==w['hp_after'] for w in r['waves']), r
    if r['results'][0]['v']=='win':
        assert len(r['waves'])==3 and r['after']['stage']==r['before']['stage']+1, r
    else:
        assert r['results'][0]['v']=='loss' and r['after']['stage']==r['before']['stage'] and r['after']['dust']==r['before']['dust'], r

for r in rows:
 assert r['return_menu']['visible'] and 'YANKI' in r['return_menu']['text'],r['return_menu']
 assert r['results'][0]['v']=='win'
 assert 'attack-blob' in r['bitmap_before'] and 'hd-image' in r['bitmap_before']
 for k,b in r['bitmap_after'].items():
  assert b['bytesCreated']==b['bytesExplicitlyClosed'] and b['pending']==0,(k,b)
