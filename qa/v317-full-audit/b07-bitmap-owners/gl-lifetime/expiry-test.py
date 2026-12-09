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
assert sha=='7f5df7255ff7042a404fe3d3081e886e9acee9221605281116e1fd574cb6baac'
doc=raw
mark=b'})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">'
assert doc.count(mark)==1
doc=doc.replace(mark,Path(__file__).with_name('trace.js').read_bytes()+mark)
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
gate=b"if(software){diag.gl=false;diag.glError='software-webgl-canvas';gl=null;glCanvas=null;return false;}"
assert doc.count(gate)==1
doc=doc.replace(gate,gate.replace(b'if(software)',b'if(software&&!window.__qaOnlySoftwareGL)'))
srv=ThreadingHTTPServer(('127.0.0.1',0),Handler)
Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.environ['CHROME'],args=['--no-sandbox','--disable-dev-shm-usage','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    bc=browser.new_browser_cdp_session()
    c=browser.new_context(viewport={'width':width,'height':360})
    c.route('**/*',lambda r:r.continue_() if r.request.url.startswith('http://127.0.0.1:') else r.abort())
    c.add_init_script("localStorage.setItem('afpFtueOffV1','1');window.__qaOnlySoftwareGL=true;")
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
                'dom':dom,'pss_kib':{k:dict(v) for k,v in pss.items()},'rss_kib':dict(groups),'pids':dict(pid_by_type),'atlas':p.evaluate('__b07ReplayPool()'),'gl_kinds':p.evaluate('__b07GLKinds()'),'gl_calls':p.evaluate('__b07GLCalls()'),'canvas_owners':p.evaluate('__b07CanvasOwners()')}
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

    exercise=[]
    def live(n):
        p.wait_for_function("window.__AF39.playing()&&window.__AF39.mode()==='tower'",timeout=30000)
        until=__import__('time').monotonic()+45
        drags=0
        while __import__('time').monotonic()<until:
            st=p.evaluate('__AFP295Debug.snap()')
            cards=p.locator('#battleRoster .battlePick.energy-ready')
            card=cards.first
            if card.count() and (r:=card.bounding_box(timeout=1500)):
                x,y=r['x']+r['width']/2,r['y']+r['height']/2
                p.mouse.move(x,y);p.mouse.down();p.mouse.move(width*.42,st['lanes'][[1,0,2][drags%3]],steps=7);p.mouse.up();drags+=1
            p.wait_for_timeout(450)
            if drags>=3 and p.evaluate("()=>{const s=__b07GLKinds();return s.ctx&&s.drawCalls>12&&s.kinds.length>=2;}"):break
        record=snap()
        assert drags>=3 and record['gl_kinds']['ctx'] and len(record['gl_kinds']['kinds'])>=2,(drags,record)
        p.screenshot(path=out/f'software-match-{n}.png')
        p.locator('#exitBattle').click(timeout=10000)
        p.locator('#af274ExitYes').click(timeout=10000)
        p.wait_for_function("!window.__AF39.playing()&&document.querySelector('#end').classList.contains('hide')",timeout=15000)
        p.wait_for_timeout(500);menu=snap()
        exercise.append({"match":n,"drags":drags,"live":record,"menu":menu})
        (out/'software-partial.json').write_text(json.dumps({"rows":exercise,"sha256":sha,"errors":errs},indent=2)+'\n')
        print(n,record['gl_kinds'],menu['gl_kinds'],flush=True)
    live(1)
    p.evaluate("window.AFXHub.openModeScreen('tower')")
    p.locator('[data-afx-ms="start"]:visible').first.click(timeout=12000)
    live(2)
    p.wait_for_timeout(13000);idle=snap()
    (out/'software-result.json').write_text(json.dumps({"rows":exercise,"sha256":sha,"errors":errs,"idle":idle},indent=2)+'\n')
    assert len(exercise[0]['menu']['gl_kinds']['kinds'])>0,'rapid reentry should keep warm rig resources'
    assert idle['gl_kinds']['ctx'] and not idle['gl_kinds']['kinds'] and idle['gl_kinds']['bufferBytes']==0,'idle menu still retains WebGL rig resources'
    after=idle['gl_calls']; assert after.get('webgl.deleteTexture',{}).get('calls',0)>0
    p.evaluate("window.AFXHub.openModeScreen('tower')")
    p.locator('[data-afx-ms="start"]:visible').first.click(timeout=12000)
    live(3)
    last=exercise[-1]['live']['gl_kinds']
    assert last['ctx'] and last['drawCalls']>12 and last['kinds'],'gl not rebuilt on return'
    (out/'software-result.json').write_text(json.dumps({"rows":exercise,"sha256":sha,"errors":errs,"idle":idle},indent=2)+'\n')

    assert not errs,errs
    browser.close()
srv.shutdown()
