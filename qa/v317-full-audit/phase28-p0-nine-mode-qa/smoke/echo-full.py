#!/usr/bin/env python3
"""Isolated Chromium run through existing engine and offline initializer, not an online match."""
import json, os, sys, time, hashlib, re
from pathlib import Path
from checkpoint import record as atomic
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright, TimeoutError as PageTimeout
def visual(p,path):
    try: p.screenshot(path=path,timeout=2500)
    except PageTimeout: print('Optional screenshot timeout',str(path),flush=True)

src, out, goal = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
doc=src.read_bytes()
assert hashlib.sha256(doc).hexdigest()=='79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73'
active_ids=json.loads(re.search(rb"const AF59_SELECTED_IDS=Object.freeze\((\[.*?\])\);",doc).group(1))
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
        p.evaluate("""(ids) => {
          let seed=317;Math.random=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
          const prev=window.__AF39OnEnd;
          window.soloResult=[];
          window.__AF39OnEnd=function(...args){window.soloResult.push(args[0]);return prev?.apply(this,args);};
          // Advanced synthetic local account, prepared before running the match.
          const b=window.__AFP171Bridge, {unlocked,heroLevels}=b.getProfile();
          const active=ids.filter(t=>b.isActiveMinion(t));
          if(active.length!==59)throw Error('Unexpected active minion count: '+active.length);
          for(const t of active){unlocked[t]=true;heroLevels[t]=20;}
          window.AFPEchoEvent.open();
        }""", active_ids)
        p.locator('[data-echo="start"]').click()
        p.wait_for_function("window.__AFP171Bridge.isPlaying() && window.__AF39.mode()==='echo'",timeout=20000)
        snapshot="""() => {
          const p=window.__AFP171Bridge.getProfile(),e=window.__AFP171Bridge.echoStatus();
          return {e,coins:p.credits,settled:!!p.afpEchoV1?.lastRunId,cups:p.trophies,chests:(p.battleChests||[]).filter(Boolean).length};
        }"""
        wallet_before=p.evaluate(snapshot)
        progress={'sha256':hashlib.sha256(doc).hexdigest(),'width':width,'mode':'echo-full','scope':'real UI / no timer or terminal injection','before':wallet_before,'phase':'battle-start'}
        def save_phase(phase,**payload):
            progress.update(phase=phase,**payload)
            atomic(out/'progress.json',progress)
        save_phase('battle-start')
        before=p.evaluate("() => window.__AFP171Bridge.echoStatus()")
        ledger_before=p.evaluate("() => window.__AFPModeRewardSystemV37858.status('echo')")
        play_count=0
        trace=[]
        wave_transitions=[]; last_wave=None
        spawn_seen=False
        previous_damage=False
        started=time.monotonic(); next_checkpoint=started
        while time.monotonic()-started<285:
            state=p.evaluate("""() => ({d:window.__AFP295Debug.snap(),result:window.soloResult,atlas:window.__AFPColossusLastDrawV360286?.kind})""")
            trace.append({k:state['d'][k] for k in ('playing','enemyHP','allyHP','lanes')})
            next_wave=p.locator('[data-echo-next]')
            if next_wave.is_visible():
                label=p.locator('#af203WaveTitle').inner_text()
                if label!=last_wave:
                    last_wave=label
                    record={'label':label,'hp_before':state['d']['allyHP'],'units_before':len(state['d']['units'])}
                    visual(p,out/f'{width}-wave-{len(wave_transitions)+1}.png')
                    next_wave.click()
                    dp=p.evaluate('window.__AFP295Debug.snap()')
                    record['hp_after']=dp['allyHP'];record['units_after']=len(dp['units'])
                    wave_transitions.append(record);save_phase('wave-continued',waves=wave_transitions);print(width,record,flush=True)
            if state['result']:
                save_phase('engine-terminal',outcomes=state['result'],real_drags=play_count,wall_seconds=round(time.monotonic()-started,2))
                break
            if time.monotonic()>=next_checkpoint:
                next_checkpoint=time.monotonic()+12
                save_phase('battle-in-progress',real_drags=play_count,wall_seconds=round(time.monotonic()-started,2),
                           hp=[state['d']['allyHP'],state['d']['enemyHP']],units=len(state['d']['units']))
            card=p.locator('#battleRoster .battlePick.energy-ready').first
            if card.count() and (rect:=card.bounding_box(timeout=2000)):
                x,y=rect['x']+rect['width']/2,rect['y']+rect['height']/2
                pressure=[sum(1 for u in state['d']['units'] if u['team']=='enemy' and u['lane']==lane and u['hp']>0) for lane in range(3)]
                lane=max(range(3),key=lambda j:(pressure[j],j==1)) if any(pressure) else [1,0,2][play_count%3]
                p.mouse.move(x,y);p.mouse.down();p.mouse.move(width*.39,state['d']['lanes'][lane],steps=9);p.mouse.up()
                play_count+=1
            p.wait_for_timeout(680)
        p.wait_for_timeout(1700)
        if state['result']: visual(p,out/f'{width}-result.png')
        wallet_after=p.evaluate(snapshot)
        save_phase('result-visible',after=wallet_after,waves=wave_transitions,errors=errors)
        terminals=p.evaluate('window.soloResult')
        reopens=[]
        for i in (1,2):
            p.close();p=c.new_page();p.on('pageerror',lambda e:errors.append(str(e)))
            p.goto(f'http://127.0.0.1:{srv.server_port}/',wait_until='load',timeout=90000)
            p.wait_for_function("window.afp309BootReady===true",timeout=17000)
            guest=p.locator('button[data-act=guest]').first
            if guest.is_visible():guest.click();guest.wait_for(state='hidden')
            p.wait_for_timeout(1400)
            reopens.append(p.evaluate(snapshot));save_phase('reopened',reopened=reopens,errors=errors)
            p.evaluate('window.AFPEchoEvent.open()')
            visual(p,out/f'{width}-reopen-{i}.png')
        row={'width':width,'before':wallet_before,'after':wallet_after,'reopen':reopens,'results':terminals,'errors':errors,'drags':play_count,'waves':wave_transitions,'last_battle':trace[-1]}
        rows.append(row);print(json.dumps(row),flush=True)
        c.close()
    browser.close()
srv.shutdown()
(out/'result.json').write_text(json.dumps({'sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'fixture_card_level':20,'rows':rows},indent=2)+'\n')
for r in rows:
    assert not r['errors'] and len(r['results'])==1 and r['results'][0]['mode']=='echo' and r['results'][0]['v']=='win',r
    assert len(r['waves'])==3 and all(w['hp_before']==w['hp_after'] for w in r['waves']),r
    assert not r['before']['settled'] and r['after']['settled'] and r['after']['e']['wins']==1 and r['before']['cups']==r['after']['cups'] and r['after']['e']['stage']==2 and r['after']['e']['dust']==2 and r['after']['coins']-r['before']['coins']==38 and r['reopen']==[r['after'],r['after']],r

final=json.loads((out/'result.json').read_text());final['status']='PASS';atomic(out/'result.json',final)
