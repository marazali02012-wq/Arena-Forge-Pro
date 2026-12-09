#!/usr/bin/env python3
"""Two offline matches; inventory referenced and drawn ability sheets across menu."""
import json, os, sys, hashlib, math
from collections import defaultdict
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright

src, out, goal = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
width=int(sys.argv[4]) if len(sys.argv)>4 else 800
count=2
raw=src.read_bytes()
sha=hashlib.sha256(raw).hexdigest()
assert sha==goal, (sha,goal)
doc=raw
mark=b'})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">'
assert doc.count(mark)==1
doc=doc.replace(mark,Path(__file__).with_name('trace.js').read_bytes()+ b'\nconst b07FxDraws=new Uint32Array(AFP298_SHEETS.length);let b07FxDrawTotal=0;\nconst b07FxDrawImage=ctx.drawImage;\nctx.drawImage=function(im,...a){\n  if(a.length===8){const j=AFP298_IMG.indexOf(im);if(j>=0){b07FxDraws[j]++;b07FxDrawTotal++;}}\n  return b07FxDrawImage.call(this,im,...a);\n};\nconst b07ObservedFX=new WeakSet(),b07FxFirst=[];\nconst b07RenderAbility=AF285_VFX.sheetfx;\nAF285_VFX.sheetfx=function(f,p){\n  const first=!b07ObservedFX.has(f), n=b07FxDrawTotal;\n  const r=b07RenderAbility.apply(this,arguments);\n  if(first){b07ObservedFX.add(f);b07FxFirst.push({index:f.a,frame_drawn:b07FxDrawTotal>n,card:f.card});}\n  return r;\n};\nwindow.__b07FxFirst=()=>b07FxFirst.slice();\nwindow.__b07FxSnapshot=()=>Array.from(AFP298_IMG,(im,index)=>im?{\n index,ready:im.complete&&!!im.naturalWidth,w:im.naturalWidth,h:im.naturalHeight,draws:b07FxDraws[index]\n}:null).filter(Boolean);\n' + mark)
gl_marker=b'const DPR_STEPS=[2.5,2.25,2,1.75,1.5];let dprLevel=0;'
assert doc.count(gl_marker)==1
doc=doc.replace(gl_marker,b"""window.__b07GLKinds=()=>{
 const uploaded=Object.values(kinds).filter(k=>k.glGen===glGen&&k.tex);
 return {generation:glGen,ctx:!!gl,glError:diag.glError,drawCalls:diag.drawCalls,mode:window.__af321Diag?.().mode,
         kinds:uploaded.map(k=>k.name).sort(),bufferBytes:uploaded.reduce((n,k)=>n+k.mesh.data.byteLength+k.mesh.index.byteLength,0)};
};
"""+gl_marker)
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
    c.add_init_script(path=Path(__file__).with_name('gl-init.js'))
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
                'dom':dom,'pss_kib':{k:dict(v) for k,v in pss.items()},'rss_kib':dict(groups),'pids':dict(pid_by_type),'atlas':p.evaluate('__b07ReplayPool()'),'gl_kinds':p.evaluate('__b07GLKinds()'),'gl_calls':p.evaluate('__b07GLCalls()'),'canvas_owners':p.evaluate('__b07CanvasOwners()'),'ability_sheets':p.evaluate('__b07FxSnapshot()')}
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
            r['gl_after_replay']=p.evaluate('__b07GLKinds()')
        rows.append(r);write()
        print(n,r['result']['v'],r['before']['floor'],r['after']['floor'],end['rss_kib'],end['atlas']['bytes'],perf,flush=True)
    p.locator('[data-afqv-act="go"]:visible').first.click(timeout=16000)
    p.wait_for_function("!window.__AF39.playing()&&document.querySelector('#end').classList.contains('hide')",timeout=10000)
    p.wait_for_timeout(180)
    menu=snap()
    (out/'menu.json').write_text(json.dumps({'sha256':sha,'rows':rows,'menu':menu,'errors':errs},indent=2)+'\n')
    early=snap()
    afp_warm_first=p.evaluate('__b07FxFirst()')
    p.wait_for_timeout(13200);settled=snap()
    idle=settled
    (out/'observed-fx.json').write_text(json.dumps({'before':early['ability_sheets'],'after':idle['ability_sheets'],'warm_first':afp_warm_first},indent=2)+'\n')
    assert len(early['ability_sheets'])>=2 and not idle['ability_sheets'],(early['ability_sheets'],idle['ability_sheets'])
    assert {v['index'] for v in rows[0]['end']['ability_sheets']} <= {v['index'] for v in rows[1]['begin']['ability_sheets']}
    assert afp_warm_first and all(v['frame_drawn'] for v in afp_warm_first),afp_warm_first
    p.evaluate("""() => {window.__afVsPass=true;try{__AFP171Bridge.startGame('tower');}finally{window.__afVsPass=false;}}""")
    p.wait_for_function("window.__AF39.playing()&&window.__AF39.mode()==='tower'",timeout=18000)
    cold=[]
    for j in range(100):
        state=p.evaluate("()=>({d:__AFP295Debug.snap(),fx:__b07FxFirst()})")
        cold=state['fx'][len(afp_warm_first):]
        if len(cold)>=3:break
        card=p.locator('#battleRoster .battlePick.energy-ready').first
        if card.count() and (r:=card.bounding_box(timeout=1500)):
            x,y=r['x']+r['width']/2,r['y']+r['height']/2
            p.mouse.move(x,y);p.mouse.down();p.mouse.move(width*.39,state['d']['lanes'][1],steps=7);p.mouse.up()
        p.wait_for_timeout(420)
    report={'source':sha,'width':width,'initial_menu':home['ability_sheets'],'rapid_repeat_warm':rows[1]['begin']['ability_sheets'],'before':early['ability_sheets'],'after_13s':idle['ability_sheets'],'warm_first':afp_warm_first,'cold_first':cold,'reloaded':p.evaluate('__b07FxSnapshot()'),'errors':errs}
    (out/'fx-result.json').write_text(json.dumps(report,indent=2)+'\n')
    p.screenshot(path=out/'cold-battle.png')
    assert len(cold)>=3 and all(v['frame_drawn'] for v in cold) and not errs,report
    (out/'observed.json').write_text(json.dumps({'sha256':sha,'width':width,'warm_home':home,'rows':rows,'menu_early':early,'menu_after_15s':settled,'menu_after_60s':idle,'errors':errs},indent=2)+'\n')
    c=__import__('collections').Counter(pid for r in rows for pid in r['end']['pids'].get('renderer',[]))
    assert len(c)==1 and list(c.values())==[count] and count==2,(c,count)
    assert all(r['result']['v'] in ('win','loss') and r['after']['floor']==r['before']['floor']+(r['result']['v']=='win') for r in rows)
    assert all(rows[i]['after']['floor']==rows[i+1]['before']['floor'] for i in range(len(rows)-1))
    assert all(r.get('replay',[{},{"pool":{"bytes":0}}])[1]['pool']['bytes']==0 for r in rows[:-1])
    (out/'result-final.json').write_text(json.dumps({'sha256':sha,'width':width,'warm_home':home,'rows':rows,'menu_early':early,'menu_after_15s':settled,'menu_after_60s':idle,'errors':errs},indent=2)+'\n')
    print("ability sheets initial/after natural menu",home["ability_sheets"],idle["ability_sheets"],flush=True)
    assert not errs,errs
    browser.close()
srv.shutdown()
