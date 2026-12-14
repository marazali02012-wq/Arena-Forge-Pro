#!/usr/bin/env python3
"""Exact stock bytes; fresh isolated Chromium guest with explicit tutorial/queue fixture; two cold reopens."""
import argparse, hashlib, json, os, tempfile, time, sys
from pathlib import Path
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from threading import Thread, Event, Lock
from urllib.request import urlopen
PIN='c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743'
def check(x,m):
    if not x: raise ValueError(m)
DIR=Path(__file__).resolve().parent
CHROME='chromium'
def h(b):return hashlib.sha256(b).hexdigest()
def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('source',type=Path);ap.add_argument('output',type=Path);ap.add_argument('width',type=int,choices=(740,800))
    ap.add_argument('--route',choices=('balanced','left-only','hold'),default='balanced');ap.add_argument('--chrome',default=CHROME);ap.add_argument('--check',action='store_true')
    ap.add_argument("--seconds",type=int,default=6,choices=(6,30,60,120))
    ap.add_argument("--loads",nargs="+",type=int,choices=(10,20,30,50),default=[10,20,30,50])
    arg=ap.parse_args();check(sha(arg.source)==PIN,'source hash mismatch')
    import mmap, os
    EXPECTED_WIRE="5402af41f0a1939b6e669600548507c6673fc6d3c68106d9dd41940fd2894233"
    check(arg.source.stat().st_size==121575617,'source exact length mismatch')
    with arg.source.open('rb') as f, mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as src:
      entry=b'function draw(dt=1/60){const af321T0=performance.now();'
      d0=src.find(entry)
      check(d0>=0 and src.find(entry,d0+1)<0,'draw instrumentation anchor')
      d1=src.find(b'/* v3.78.11: render-only safety net.',d0)
      check(d1>d0,'draw instrumentation end')
      body=src[d0:d1]
    for tag,call in [('background','drawBackground()'),('ambient','drawAmbientEffects(dt)'),('shadow','afp295DrawGroundShadows()'),('bodies','drawHero(u)'),('hud_prepare','af320PrepareHudOffsets(af320Order)'),('hud_paint','af320Order.forEach(af320DrawHud)'),('combat_text','drawCombatTexts(dt)'),('particles','drawParticles(dt)')]:
      old=call.encode(); check(body.count(old)==1,'section anchor '+tag)
      body=body.replace(old,('__v328Section('+repr(tag)+',()=>'+call+')').encode())
    mapped_patch=(DIR/'draw-fixture.js').read_bytes()+body
    def wire_chunks():
      with arg.source.open('rb') as f:
        remain=d0
        while remain:
          block=f.read(min(remain,1<<20));check(bool(block),'source truncation in prefix')
          remain-=len(block);yield block
        yield mapped_patch
        f.seek(d1)
        for block in iter(lambda:f.read(1<<20),b''):yield block
    wire_len=arg.source.stat().st_size-(d1-d0)+len(mapped_patch)
    w=hashlib.sha256(); total=0
    for block in wire_chunks():w.update(block);total+=len(block)
    wire_sha=w.hexdigest()
    check(total==wire_len and wire_sha==EXPECTED_WIRE,'wire differs from existing diagnostic, stop')
    if arg.check:
      print(json.dumps(dict(source=PIN,served=wire_sha,wire_bytes=wire_len,prior_wire_match=True,browser=False)))
      return 0

    from playwright.sync_api import sync_playwright
    import psutil
    os.environ.setdefault('DEBUG','pw:browser')
    out=arg.output;out.mkdir(mode=0o700);raw=out/'raw';raw.mkdir()
    phase='initial'; phase_lock=Lock(); stopwatch=Event(); born=time.monotonic()
    path_tmp=Path(tempfile.gettempdir())
    def space(path):
      try:
        z=os.statvfs(path); return z.f_bavail*z.f_frsize
      except OSError:return None
    def cgroup_snapshot():
      candidates=[Path('/sys/fs/cgroup')]
      try:
        rel=next(x.split(':',2)[2].lstrip('/') for x in Path('/proc/self/cgroup').read_text().splitlines() if x.startswith('0::'))
        if rel:candidates.insert(0,Path('/sys/fs/cgroup')/rel)
      except (OSError,StopIteration):pass
      for d in candidates:
        try:
          limits={}
          for name in ('memory.events','memory.current','memory.max','memory.peak'):
            try:limits[name]=(d/name).read_text().strip()
            except OSError:pass
          if limits:return limits
        except OSError:pass
      return None
    def mark(v):
      nonlocal phase
      with phase_lock:phase=v
    def monitor():
      known={}
      with (raw/'external-checkpoints.jsonl').open('x',buffering=1) as stream:
        while True:
          now={}; pids=[]
          try: children=psutil.Process().children(recursive=True)
          except psutil.Error:children=[]
          for p in children:
            try:
              cmd=p.cmdline()
              if not cmd or 'chrome' not in cmd[0].lower():continue
              role=next((v[7:] for v in cmd if v.startswith('--type=')),'browser')
              rss=p.memory_info().rss
              try: pss=getattr(p.memory_full_info(),'pss',None)
              except psutil.Error: pss=None
              pids.append(dict(pid=p.pid,role=role,rss=rss,pss=pss,status=p.status()))
              now[p.pid]=role
            except psutil.Error:pass
          with phase_lock: stamp=phase
          exited=sorted(set(known)-set(now))
          line=dict(wall_s=time.monotonic()-born,phase=stamp,processes=pids,
             process_disappeared=[{'pid':v,'role':known[v]} for v in exited],
             tmpdir_available=space(path_tmp),tmp_available=space('/tmp'),shm_available=space('/dev/shm'),
             parent_rss=psutil.Process().memory_info().rss,cgroup=cgroup_snapshot())
          stream.write(json.dumps(line)+'\n');known=now
          if stopwatch.wait(1.0):
            with phase_lock: stamp=phase
            stream.write(json.dumps(dict(wall_s=time.monotonic()-born,phase=stamp,final=True,
               tmpdir_available=space(path_tmp),tmp_available=space('/tmp'),shm_available=space('/dev/shm'),cgroup=cgroup_snapshot()))+'\n')
            return
    watcher=Thread(target=monitor,daemon=True);watcher.start()
    class Handler(BaseHTTPRequestHandler):
        def log_message(self,*_):pass
        def do_GET(self):
            if self.path!='/':return self.send_error(404)
            self.send_response(200);self.send_header('Cache-Control','no-store')
            self.send_header('X-QA-Source-SHA256',PIN)
            self.send_header('X-QA-Observer-Document-SHA256',wire_sha)
            self.send_header('Content-Length',str(wire_len));self.send_header('Content-Type','text/html; charset=utf-8');self.end_headers()
            try:
              for block in wire_chunks():self.wfile.write(block)
            except (BrokenPipeError,ConnectionResetError):pass
    sv=ThreadingHTTPServer(('127.0.0.1',0),Handler);Thread(target=sv.serve_forever,daemon=True).start()
    url=f'http://127.0.0.1:{sv.server_port}/'
    results=dict(status='initial',source=PIN,width=arg.width,route=arg.route,rounds=[],errors=[],reopens=[],instrumented_sha=wire_sha, scope='isolated copy of real actors; renderer-only, no match acceptance')
    err=results['errors']
    obs=(DIR/'observe.js').read_text()
    def dump(path,obj):path.write_text(json.dumps(obj,indent=2,ensure_ascii=False))
    def ref(path):return dict(path=str(path.relative_to(out)),sha256=sha(path))
    try:
      with tempfile.TemporaryDirectory(prefix='afp-sefer-guest-') as ud,sync_playwright() as pw:
        def new(first_launch=False):
          mark("launch")
          c=pw.chromium.launch_persistent_context(ud,executable_path=arg.chrome,viewport={'width':arg.width,'height':360},service_workers='block',
            args=['--no-sandbox','--disable-gpu','--js-flags=--max-old-space-size=1024','--disk-cache-size=1024','--proxy-server=127.0.0.1:9','--proxy-bypass-list=127.0.0.1'])
          # No storage writes at all on the two cold reopens.
          if first_launch:c.add_init_script("localStorage.setItem('afpFtueOffV1','1');")
          c.route('**/*',lambda r:r.continue_() if r.request.url.startswith(url) or r.request.url.startswith('data:') else r.abort())
          p=c.pages[0] if c.pages else c.new_page();p.on('pageerror',lambda e:err.append(str(e)));p.on('crash',lambda *_:(err.append('renderer crashed'),mark('renderer-crash')));p.on('console',lambda m:print('BROWSER LOG',m.type,m.text,flush=True) if m.type in ('error','warning') and ('tick' in m.text.lower() or 'referenceerror' in m.text.lower() or 'typeerror' in m.text.lower()) else None)
          mark("wire-readback")
          with urlopen(url,timeout=20) as wire:
            wire_hash=hashlib.sha256()
            for chunk in iter(lambda:wire.read(1<<20),b''):wire_hash.update(chunk)
            check(wire.status==200 and wire.headers.get('X-QA-Source-SHA256')==PIN and wire_hash.hexdigest()==wire_sha,'served HTTP bytes mismatch')
          mark('navigate-boot')
          response=p.goto(url,wait_until='domcontentloaded',timeout=85000)
          check(response and response.status==200 and response.url==url and response.headers.get('x-qa-source-sha256')==PIN,'actual browser response provenance mismatch')
          results.setdefault('cold_http_checks',[]).append({'wire':wire_hash.hexdigest(),'browser_header':response.headers['x-qa-source-sha256']})
          p.wait_for_function('window.afp309BootReady===true&&!!window.__AFP171Bridge',timeout=32000)
          mark("boot-ready")
          return c,p
        def guest(p):
          g=p.locator('button[data-act=guest]:visible').first
          if g.is_visible():g.click(timeout=12000)
          p.wait_for_function('window.AFPHomeV207.state().visible',timeout=24000)
        def install(p):p.evaluate('window.__seferProof='+obs)
        c,p=new(first_launch=True)
        guest(p);install(p);mark('guest-ready');print('guest ready',flush=True)
        results['before']=p.evaluate('window.__seferProof.get()')
        p.evaluate("""()=>{window.__seferProof.hook();document.addEventListener('click',e=>{const b=e.target.closest('#afxModeScreen [data-afx-ms=start]');if(b)window.__nativeSeferStart={trusted:e.isTrusted,text:b.textContent.trim()};},true);}""")
        cover=p.locator('button[data-home-action="mode:tower"]:visible').first
        cover.scroll_into_view_if_needed(timeout=10000);cover.click(timeout=10000)
        pass
        p.locator('#afxModeScreen[data-mode=tower]:not([hidden]) [data-afx-ms=start]:visible').first.click(timeout=10000)
        results['start_click']=p.evaluate('window.__nativeSeferStart')
        check(results['start_click']['trusted'],'untrusted native start')
        def shot(name):p.screenshot(path=raw/(name+'.jpg'),type='jpeg',quality=78,timeout=8000)
        # Native story reader entries are advanced by actual visible buttons, never a bypass.
        def play(round_no):
          result=dict(orders=[],accepted_orders=[],story_clicks=0)
          results['rounds'].append(result); print('round',round_no,flush=True)
          for _ in range(45):
            if p.evaluate("window.__AFP171Bridge.isPlaying()"): break
            nxt=p.locator('.afp-story [data-s="next"]:visible').first
            if nxt.is_visible():
              nxt.click(timeout=5000)
              result['story_clicks']+=1
            p.wait_for_timeout(180)
          p.wait_for_function("window.__AFP171Bridge.isPlaying()&&!!window.__AFPBattleSceneArtReady",timeout=32000)
          mark('battle-ready')
          cdp=c.new_cdp_session(p);cdp.send('Performance.enable');
          result['cdpBefore']=cdp.send('Performance.getMetrics')['metrics']
          p.evaluate("()=>{const s={prev:0,frames:[],draws:[],maxActors:0,el:0};window.__v328Perf=s;const f=t=>{if(s.prev)s.frames.push(t-s.prev);s.prev=t;if(window.__AFP171Bridge.isPlaying())requestAnimationFrame(f)};requestAnimationFrame(f);\n          if(typeof draw==='function'){const real=draw;draw=function(...args){const t=performance.now();try{return real.apply(this,args)}finally{s.draws.push(performance.now()-t)}};}\n          }")
          entry=p.evaluate("""()=>{const x=window.__AFP171Bridge.getProfile(),b=window.AFPGuideHost.battle();return {
            stage:x.towerFloor??1,mode:b.mode,online:b.online,deployed:b.deployed,
            credits:x.credits,xp:x.xp,prior:x.battles}}""")
          check(entry['stage']==1 and entry['mode']=='tower' and not entry['online'] and entry['deployed']==0,'not fresh authored expected stage')
          result['entry']=entry;print('native entry',entry,flush=True)
          
          pass
          dump(raw/'interim.json',results)
          t=time.monotonic();last={}
          while time.monotonic()-t<205:
            s=p.evaluate("()=>({snap:window.__AFP295Debug.snap(),terms:window.__seferProof.terminal(),battle:window.AFPGuideHost.battle(),tick:window.__arenaForgeTickErrors??0})")
            result['maxActors']=max(result.get('maxActors',0),len(s['snap']['units']))
            roster=s['snap']['units']
            if len(roster)>=8 and s['battle']['deployed']>=3:
              for n in arg.loads:
                mark(f'render-{n}-active')
                perf_session=c.new_cdp_session(p);perf_session.send('Performance.enable')
                before=perf_session.send('Performance.getMetrics')['metrics']
                p.evaluate("""([n,t])=>{window.__v328End=null;window.__v328Checkpoint=null;window.__v328RenderFixture(n,t).then(r=>{window.__v328End={data:r}},e=>{window.__v328End={error:String(e)}});return true}""",[n,arg.seconds])
                timer=time.monotonic()
                with (raw/f'checkpoint-{n}.jsonl').open('x') as stream:
                  while True:
                    def os_sample():
                      pids=[]
                      for child in psutil.Process().children(recursive=True):
                        try:
                          cmd=child.cmdline()
                          if not cmd or 'chrome' not in cmd[0].lower():continue
                          kind=next((v[7:] for v in cmd if v.startswith('--type=')),'browser')
                          pids.append(dict(role=kind,rss=child.memory_info().rss))
                        except psutil.Error:pass
                      z=os.statvfs('/dev/shm');return dict(processes=pids,shmAvailable=z.f_bavail*z.f_frsize)
                    row=dict(wall=time.monotonic()-timer,**os_sample())
                    try:
                      q=p.evaluate("()=>({checkpoint:window.__v328Checkpoint,done:!!window.__v328End})")
                      row.update(q)
                    except Exception as e:
                      row['error']=str(e);stream.write(json.dumps(row)+'\n');stream.flush();raise
                    stream.write(json.dumps(row)+'\n');stream.flush()
                    if q['done']:
                      done=p.evaluate("()=>window.__v328End")
                      check('data' in done,str(done.get('error','missing output')))
                      stats=done['data'];break
                    check(row['wall']<arg.seconds+45,'watchdog expired')
                    time.sleep(3)

                stats['cdpBefore']=before;stats['cdpAfter']=perf_session.send('Performance.getMetrics')['metrics'];perf_session.detach()
                mark(f'render-{n}-finished')
                dump(raw/f'load-{n}.json',stats);print('matrix',n,len(stats['frame']),flush=True)
                if n==50:shot('fixture-50-return')
              result['stopped_real_match_at']=s['snap'].get('elapsed',None)
              return result
            if len(s['terms'])>=round_no:raise ValueError('no warm actor fixture before terminal')
            check(s['tick']==0 and s['battle']['mode']=='tower' and not s['battle']['online'],'runtime drift/error: '+str({k:v for k,v in s.items() if k!='snap'}))
            cards=p.locator('#battleRoster .battlePick.energy-ready:visible')
            ok=cards.evaluate_all("els=>els.map((e,i)=>[i,e.dataset.heroType]).filter(z=>z[1])")
            if round_no==5:
              bosses=[u for u in s['snap']['units'] if u['boss'] and u['team'] not in ('ally','player',0)]
              result.setdefault('boss_samples',[]).append(dict(t=round(time.monotonic()-t,3),bosses=bosses,ally=s['snap']['allyHP'],enemy=s['snap']['enemyHP']))
              if bosses and not result.get('boss_frame'):
                shot('kat5-guardian')
                result['boss_frame']=True
            if ok:
              i,typ=min(ok,key=lambda z:last.get(z[1],-1))
              lane=1 if round_no<5 or not bosses else bosses[0]["lane"]
              r=cards.nth(i).bounding_box(timeout=1300)
              if r and s['snap']['lanes'][lane] is not None and cards.nth(i).get_attribute('data-hero-type',timeout=1300)==typ:
                p.mouse.move(r['x']+r['width']/2,r['y']+r['height']/2);p.mouse.down();p.mouse.move(arg.width*.4,s['snap']['lanes'][lane],steps=8);p.mouse.up()
                result['orders'].append([typ,lane])
                native=p.evaluate('window.AFPGuideHost.battle().deployed')
                if native==s['battle']['deployed']+1:
                  last[typ]=len(result['orders']);result['accepted_orders'].append([typ,lane])
                else:check(native==s['battle']['deployed'], 'non-atomic deployed counter')
            if round_no==5 and len(result['accepted_orders'])>=6 and not result.get('mid'):
              shot('battle-mid');result['mid']=True
            if len(result['orders']) and len(result['orders'])%2==0:
              result['interim_perf']=p.evaluate("()=>({frames:__v328Perf.frames.slice(-1000),draws:__v328Perf.draws.slice(-1000)})")
              dump(raw/'interim.json',results)
            p.wait_for_timeout(535)
          else:raise ValueError('no terminal before timeout')
          p.wait_for_function("!window.__AFP171Bridge.isPlaying()&&!!document.querySelector('#end:not(.hide) .afqv:not([hidden])')",timeout=8000)
          result['cdpAfter']=cdp.send('Performance.getMetrics')['metrics'];result['raf']=p.evaluate('window.__v328Perf');cdp.detach()
          p.wait_for_timeout(500)
          shot(f'terminal-{round_no}')
          result['terms']=p.evaluate('window.__seferProof.terminal()')
          result['after']=p.evaluate('window.__seferProof.get()')
          result['preview']=p.evaluate("""()=>{const root=document.querySelector('#end .afqv:not([hidden])'),q=s=>root.querySelector('[data-afqv="'+s+'"]');return {
            role:root.getAttribute('aria-label'),mode:q('mode').innerText,cups:q('cups').innerText,tp:q('tp').innerText,
            tiles:Array.from(root.querySelectorAll('.afqv-tile')).map(t=>[t.title,t.querySelector('b').innerText,Number(t.dataset.v)])}}""")
          dump(raw/'interim.json',results);print('terminal',round_no,[(x['result'],x['gain']) for x in result['terms']],flush=True);return result
        x=play(1)
        check(all((raw/f'load-{n}.json').exists() for n in arg.loads) and not err,'runtime errors or incomplete profiles')
        c.close()
      results['status']='observed-awaiting-audit';mark('finished')
    except Exception as e:
      results['status']='unqualified';err.append(str(e));mark('terminated-error')
      raise
    finally:
      dump(raw/'settlement-observations.json',results)
      sv.shutdown();sv.server_close();stopwatch.set();watcher.join(timeout=3)
    print(results['status'])
    return 0
if __name__=='__main__':sys.exit(main())
