#!/usr/bin/env python3
"""Isolated Chromium run through existing engine and offline initializer, not an online match."""
import json, os, sys, hashlib, math
from collections import defaultdict
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright

src, out, goal = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
width=int(sys.argv[4]) if len(sys.argv)>4 else 800
count=int(os.environ.get('AFP_REPLAY_COUNT','4'))
assert 2<=count<=10
raw=src.read_bytes()
sha=hashlib.sha256(raw).hexdigest()
assert sha=='e09696b8f13dd21fc988f95f2b78128d2203014111552c652ff2c88c51eb1513'
doc=raw
mark=b'})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">'
assert doc.count(mark)==1
doc=doc.replace(mark,Path(__file__).with_name('trace.js').read_bytes()+mark)
out.mkdir(parents=True,exist_ok=True)
def rss(pid):
    try:
        s=Path(f'/proc/{pid}/status').read_text()
        return next(int(l.split()[1]) for l in s.splitlines() if l.startswith('VmRSS:'))
    except (OSError,StopIteration):return None
def q(a,k):
    return round(sorted(a)[min(len(a)-1,math.ceil(k*len(a))-1)],1) if a else None
rows=[]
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
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.environ['CHROME'],args=['--no-sandbox','--disable-dev-shm-usage'])
    bc=browser.new_browser_cdp_session()
    c=browser.new_context(viewport={'width':width,'height':360})
    c.route('**/*',lambda r:r.continue_() if r.request.url.startswith('http://127.0.0.1:') else r.abort())
    c.add_init_script("localStorage.setItem('afpFtueOffV1','1')")
    c.add_init_script(path=Path(__file__).with_name('owners.js'))
    p=c.new_page()
    errs=[]
    p.on('pageerror',lambda e:errs.append(str(e)))
    cd=c.new_cdp_session(p)
    def snap():
        heap=cd.send('Runtime.getHeapUsage')
        dom=cd.send('Memory.getDOMCounters')
        groups=defaultdict(int)
        pid_by_type=defaultdict(list)
        pss=defaultdict(lambda:defaultdict(int))
        keys={'Pss','Pss_Anon','Pss_File','Pss_Shmem'}

        for proc in bc.send('SystemInfo.getProcessInfo')['processInfo']:
            m=rss(proc['id'])
            if m is not None:
                groups[proc['type']]+=m
                pid_by_type[proc['type']].append(proc['id'])
                if proc['type'] in ('renderer','GPU'):
                    try:
                        lines=Path(f"/proc/{proc['id']}/smaps_rollup").read_text().splitlines()
                        fields={i.split(':',1)[0]:int(i.split(':',1)[1].split()[0]) for i in lines if ':' in i and i.split(':',1)[0] in keys}
                        for k,v in fields.items():pss[proc['type']][k]+=v
                    except OSError:pass

        return {'heap_bytes':heap['usedSize'],'embedder_bytes':heap.get('embedderHeapUsedSize'),'array_buffer_bytes':heap.get('backingStorageSize'),
                'dom':dom,'pss_kib':{k:dict(v) for k,v in pss.items()},'rss_kib':dict(groups),'pids':dict(pid_by_type),'atlas':p.evaluate('__b07ReplayPool()'),'bitmap_owners':p.evaluate('__b07Owners()')}
    def write():
        (out/'partial.json').write_text(json.dumps({'sha256':sha,'width':width,'warm_home':home,'rows':rows,'errors':errs},indent=2)+'\n')
    print('booting',sha,width,flush=True)
    p.goto(f'http://127.0.0.1:{srv.server_port}/',wait_until='load',timeout=90000)
    p.wait_for_function('window.afp309BootReady&&window.__b07ReplayPool')
    g=p.locator('button[data-act=guest]').first
    g.click();g.wait_for(state='hidden')
    p.wait_for_timeout(1200)
    home=snap()
    write()
    p.evaluate("""() => {
      let seed=317;Math.random=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
      const prev=window.__AF39OnEnd;
      window.soloResult=[];
      window.__AF39OnEnd=function(...args){window.soloResult.push(args[0]);return prev?.apply(this,args);};
      window.__afVsPass=true;
      try{window.__AFP171Bridge.startGame('tower');}finally{window.__afVsPass=false;}
    }""")
    for n in range(1,count+1):
        p.wait_for_function("window.__AF39.playing()&&window.__AF39.mode()==='tower'",timeout=18000)
        info=p.evaluate("()=>{const p=__AFP171Bridge.getProfile();return {floor:p.towerFloor,cups:p.trophies,credits:p.credits};}")
        begin=snap()
        p.evaluate('__b07BeginFrames()')
        drags=0;peak=0;mid=None
        for i in range(260):
            state=p.evaluate("()=>({d:__AFP295Debug.snap(),n:soloResult.length})")
            if state['n']>=n:break
            peak=max(peak,len(state['d']['units']))
            if i==32:mid=snap()
            card=p.locator('#battleRoster .battlePick.energy-ready').first
            if card.count() and (r:=card.bounding_box(timeout=1500)):
                x,y=r['x']+r['width']/2,r['y']+r['height']/2
                p.mouse.move(x,y);p.mouse.down();p.mouse.move(width*.39,state['d']['lanes'][1],steps=7);p.mouse.up()
                drags+=1
            p.wait_for_timeout(470)
        assert state['n']==n and drags>0,(n,state)
        frames=p.evaluate('__b07FrameTimes')
        perf={'n':len(frames),'p50_ms':q(frames,.5),'p95_ms':q(frames,.95),
            'p99_ms':q(frames,.99),'over_50ms':sum(x>50 for x in frames),'over_250ms':sum(x>250 for x in frames),
            'over_1000ms':sum(x>1000 for x in frames)}
        p.wait_for_timeout(1100)
        end=snap()
        r={'match':n,'before':info,'begin':begin,'mid':mid,'end':end,'frames':perf,'drags':drags,'peak_units':peak,
           'result':p.evaluate('soloResult.at(-1)'),'after':p.evaluate("()=>{const p=__AFP171Bridge.getProfile();return {floor:p.towerFloor,cups:p.trophies,credits:p.credits};}")}
        assert r['result']['mode']=='tower'
        if n in (1,5,10):p.screenshot(path=out/f'match-{n}-result.png')
        if n<count:
            r['replay_index']=p.evaluate('__b07ReplayCapture.length')
            p.locator('[data-afqv-act="again"]:visible').first.click(timeout=16000)
            p.wait_for_function("window.__AF39.playing()&&window.__AF39.mode()==='tower'&&document.querySelector('#end').classList.contains('hide')",timeout=22000)
            r['replay']=p.evaluate('(i)=>__b07ReplayCapture.slice(i)',r['replay_index'])
            assert len(r['replay'])==2 and r['replay'][1]['called'],r
            r['owners_after_replay']=p.evaluate('__b07Owners()')
        rows.append(r);write()
        print(n,r['result']['v'],r['before']['floor'],r['after']['floor'],end['rss_kib'],end['atlas']['bytes'],perf,flush=True)
    p.locator('[data-afqv-act="go"]:visible').first.click(timeout=16000)
    p.wait_for_function("!window.__AF39.playing()&&document.querySelector('#end').classList.contains('hide')",timeout=10000)
    p.wait_for_timeout(180)
    menu=snap()
    (out/'menu.json').write_text(json.dumps({'sha256':sha,'rows':rows,'menu':menu,'errors':errs},indent=2)+'\n')
    before=rows[-1]['end']['bitmap_owners']['hd-image']
    after=menu['bitmap_owners']['hd-image']
    assert before['bytesCreated']>before['bytesExplicitlyClosed'] and not errs
    print("HD before",before,"HD after",after,flush=True)
    assert after['bytesCreated']==after['bytesExplicitlyClosed'] and after['pending']==0,'HD bitmaps kept on result to mode'
    p.screenshot(path=out/'mode-after-results.png')
    start=p.locator('[data-afx-ms="start"]:visible').first
    start.click(timeout=10000)
    p.wait_for_function("window.__AF39.playing()&&window.__AF39.mode()==='tower'",timeout=30000)
    for turn in range(105):
        if p.evaluate("k=>(__b07Owners()['hd-image']?.ready??0)>k",after['ready']):break
        st=p.evaluate('__AFP295Debug.snap()')
        known=p.locator('#battleRoster .battlePick.energy-ready[data-hero-type^="afn_"]').first
        card=known if known.count() else p.locator('#battleRoster .battlePick.energy-ready').first
        if card.count() and (r:=card.bounding_box(timeout=1300)):
            x,y=r['x']+r['width']/2,r['y']+r['height']/2
            p.mouse.move(x,y);p.mouse.down();p.mouse.move(width*.42,st['lanes'][[1,0,2][turn%3]],steps=7);p.mouse.up()
        p.wait_for_timeout(420)
    third=snap()
    (out/'third-observed.json').write_text(json.dumps({'sha256':sha,'state':p.evaluate('__AFP295Debug.snap()'),'third':third,'errors':errs},indent=2)+'\n')
    assert third['bitmap_owners']['hd-image']['ready']>after['ready'],'no rebuilt HD strip on actual mode reentry'
    p.screenshot(path=out/'third-live.png')
    p.locator('#exitBattle').click(timeout=10000);p.locator('#af274ExitYes').click(timeout=10000)
    p.wait_for_function("!window.__AF39.playing()&&document.querySelector('#end').classList.contains('hide')",timeout=12000)
    p.wait_for_timeout(250)
    quit=snap()
    (out/'extra.json').write_text(json.dumps({'sha256':sha,'third':third,'quit':quit,'errors':errs},indent=2)+'\n')
    closed=quit['bitmap_owners']['hd-image'];assert closed['bytesCreated']==closed['bytesExplicitlyClosed'] and closed['pending']==0,'HD bitmaps kept on confirmed exit'
    p.wait_for_timeout(8000)
    idle=snap()
    cd.send('HeapProfiler.collectGarbage')
    after_gc=snap()
    bc.send('Memory.simulatePressureNotification',{'level':'critical'})
    p.wait_for_timeout(8000)
    after_pressure=snap()
    assert not errs,errs
    browser.close()
srv.shutdown()
(out/'result.json').write_text(json.dumps({'sha256':sha,'width':width,'warm_home':home,'rows':rows,'errors':errs,
 'idle_before_gc':idle,'after_final_gc':after_gc,'after_artificial_pressure':after_pressure},indent=2)+'\n')
