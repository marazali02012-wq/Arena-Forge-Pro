#!/usr/bin/env python3
"""Isolated Chromium run through existing engine and offline initializer, not an online match."""
import json, os, sys, time, hashlib
from pathlib import Path
from checkpoint import record as atomic
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright, TimeoutError as PageTimeout
def visual(p,path):
    try: p.screenshot(path=path,timeout=3000)
    except PageTimeout: print("Optional screenshot timeout",str(path),flush=True)

src, out, goal = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
doc=src.read_bytes()
assert hashlib.sha256(doc).hexdigest()=='79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73'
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
          const ids=Object.keys(window.HERO_INFO).filter(t=>window.__AFP171Bridge.isActiveMinion(t));if(ids.length!==59)throw Error('Unexpected minion count');
          for(const t of ids){window.profile.unlocked[t]=true;window.profile.heroLevels[t]=20;}
        }""")
        p.wait_for_function('window.AFPHomeV207.state().visible')
        p.evaluate("window.AFXHub.openModeScreen('secret')")
        secret=p.locator('#afxModeScreen[data-mode=secret]')
        start=secret.locator('[data-afx-ms=start]')
        locked=p.evaluate('AFPSecret.status()')
        assert 'KİLİTLİ' in start.inner_text() and not locked['unlocked'] and not locked['ready']
        start.click()
        assert not p.evaluate('__AFP171Bridge.isPlaying()')
        p.evaluate("()=>{profile.trophies=400;profile.bestFloor=10;profile.wins=5;profile.af35Secret={...(profile.af35Secret||{}),darkWins:3};}")
        p.evaluate("window.AFXHub.openModeScreen('dark')")
        p.locator('#afxModeScreen[data-mode=dark] [data-afx-ms=unlock]:visible').first.click(timeout=10000)
        p.wait_for_function('AFPDarkPass.status().unlocked')
        p.evaluate("window.AFXHub.openModeScreen('secret')")
        ready=p.evaluate('AFPSecret.status()')
        atomic(out/'gate.json',{'sha256':hashlib.sha256(doc).hexdigest(),'locked':locked,'after_test_profile_prerequisites':ready,'disclosed_seed':['400 trophies','tower floor 10','five historical wins','three historical Dark wins through correct af35Secret field']})
        assert ready['ready'] and not ready['unlocked'],ready
        assert {x['key']:x['cur'] for x in ready['reqs']}=={'darkPass':1,'darkWins':3,'bestFloor':10},ready
        secret.locator('[data-afx-ms=unlock]:visible').first.click(timeout=10000)
        p.wait_for_function('AFPSecret.status().unlocked')
        unlocked=p.evaluate('AFPSecret.status()');atomic(out/'gate.json',{'sha256':hashlib.sha256(doc).hexdigest(),'locked':locked,'before_unlock':ready,'after_unlock':unlocked})
        start.click(timeout=10000)
        p.wait_for_function("window.__AFP171Bridge.isPlaying() && window.__AF39.mode()==='duel' && document.getElementById('battleProMode')?.textContent.includes('GİZLİ BÖLGE')",timeout=20000)
        snapshot="""() => {
          const p=window.__AFP171Bridge.getProfile(),l=window.__AFPModeRewardSystemV37858.status('secret');
          return {raid:{level:(p.af35Secret?.stage||0)+1,darkWins:p.af35Secret?.darkWins||0},coins:p.credits,cups:p.trophies,chests:(p.battleChests||[]).filter(Boolean).length,ledger:l};
        }"""
        before=p.evaluate(snapshot)
        progress={'sha256':hashlib.sha256(doc).hexdigest(),'width':width,'mode':'secret','scope':'real UI / no timer or terminal injection','before':before,'phase':'battle-start'}
        def save_phase(phase,**payload):
            progress.update(phase=phase,**payload)
            atomic(out/'progress.json',progress)
        save_phase('battle-start')
        play_count=0
        spawn_seen=False
        previous_damage=False
        started=time.monotonic(); next_checkpoint=started
        while time.monotonic()-started<205:
            state=p.evaluate("""() => ({d:window.__AFP295Debug.snap(),result:window.soloResult,atlas:window.__AFPColossusLastDrawV360286?.kind})""")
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
                p.mouse.move(x,y);p.mouse.down();p.mouse.move(width*.39,state['d']['lanes'][1],steps=9);p.mouse.up()
                play_count+=1
            p.wait_for_timeout(680)
        if state['result']:
            p.locator('#end').wait_for(state='visible',timeout=12000)
            p.wait_for_timeout(3200)
            visual(p,out/f'{width}-result.png')
        results=p.evaluate("window.soloResult")
        snapshots=[p.evaluate(snapshot)];save_phase('result-visible',after=snapshots[0],errors=errors)
        for i in (1,2):
            p.close()
            p=c.new_page();p.on('pageerror',lambda e:errors.append(str(e)))
            p.goto(f'http://127.0.0.1:{srv.server_port}/',wait_until='load',timeout=90000)
            p.wait_for_function("window.afp309BootReady===true",timeout=17000)
            guest=p.locator('button[data-act=guest]').first
            if guest.is_visible():
                guest.click();guest.wait_for(state='hidden')
            p.wait_for_timeout(1400)
            snapshots.append(p.evaluate(snapshot));save_phase('reopened',reopened=snapshots[1:],errors=errors)
            visual(p,out/f'{width}-reopen-{i}.png')
        row={'width':width,'before':before,'after':snapshots[0],'reopen':snapshots[1:],'results':results,'errors':errors,'drags':play_count,'spawn_seen':spawn_seen,'attack_visible':previous_damage}
        rows.append(row);print(json.dumps(row),flush=True)
        c.close()
    browser.close()
srv.shutdown()
(out/'result.json').write_text(json.dumps({'sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'rows':rows},indent=2)+'\n')
for r in rows:
    assert len(r['results'])==1 and r['results'][0]['kind']=='secret' and not r['errors'],r
    end=r['results'][0]
    assert end['v'] in ('win','loss') and end['mode']=='duel',r
    win=end['v']=='win'
    assert r['after']['raid']['level']==(2 if win else 1) and r['after']['ledger']['tokens']-r['before']['ledger']['tokens']==int(win),r
    assert r['after']['raid']['darkWins']==r['before']['raid']['darkWins']==3,r
    assert r['after']['coins']-r['before']['coins']==end['gain']['credits'] and r['reopen']==[r['after'],r['after']],r

final=json.loads((out/'result.json').read_text());final['status']='PASS';atomic(out/'result.json',final)
