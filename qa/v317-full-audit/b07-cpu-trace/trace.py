#!/usr/bin/env python3
"""Desktop Chromium battle draw and main-thread timing; not physical Android FPS."""
import base64,hashlib,json,os,sys,time
from pathlib import Path
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright
source=Path(sys.argv[1]).read_bytes()
out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
needle=b'function draw(dt=1/60){const af321T0=performance.now();'
assert source.count(needle)==1
data=source.replace(needle,needle+b'if(window.__perfQA&&playing)window.__perfQA.draw.push(af321T0);',1)
class Handler(BaseHTTPRequestHandler):
 def log_message(self,*_):pass
 def do_GET(self):
  if self.path!='/':return self.send_error(404)
  self.send_response(200);self.send_header('Content-Type','text/html; charset=utf-8')
  self.end_headers();self.wfile.write(data)
srv=ThreadingHTTPServer(('127.0.0.1',0),Handler);Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROMIUM'],args=['--no-sandbox','--disable-dev-shm-usage'])
 for w in (list(map(int,sys.argv[3:])) or [740,800]):
  c=b.new_context(viewport={'width':w,'height':360})
  c.route('**/*',lambda r:r.continue_() if r.request.url.startswith('http://127.0.0.1:') else r.abort())
  c.add_init_script("""localStorage.setItem('afpFtueOffV1','1');
     const s=window.__perfQA={draw:[],raf:[],long:[],click:null,art:null};
     new PerformanceObserver(l=>l.getEntries().forEach(e=>s.long.push([e.startTime,e.duration]))).observe({type:'longtask',buffered:true});
     addEventListener('click',e=>{if(e.target.closest?.('[data-echo="start"]'))s.click=performance.now();},true);
     function watch(t){s.raf.push(t);if(s.click!==null&&s.art===null&&window.__AFPBattleSceneArtReady===true)s.art=performance.now();requestAnimationFrame(watch);}
     requestAnimationFrame(watch);""")
  p=c.new_page();err=[];p.on('pageerror',lambda e:err.append(str(e)))
  p.goto(f'http://127.0.0.1:{srv.server_port}/',wait_until='load',timeout=90000)
  p.wait_for_function("window.afp309BootReady===true",timeout=30000)
  g=p.locator('button[data-act=guest]').first;g.click();g.wait_for(state='hidden')
  p.wait_for_timeout(1000);p.mouse.click(w*.149,269)
  p.locator('[data-echo="start"]').click(timeout=15000)
  p.wait_for_function("window.__AFP171Bridge.isPlaying()&&window.__AF39.mode()==='echo'&&window.__perfQA.art!==null",timeout=20000)
  cd=c.new_cdp_session(p)
  cd.send('Emulation.setCPUThrottlingRate',{'rate':float(os.getenv('AFP_CPU_RATE','1'))})
  stream=[]
  cd.on('Tracing.tracingComplete',lambda m:stream.append(m['stream']))
  cd.send('Tracing.start',{'transferMode':'ReturnAsStream','categories':'devtools.timeline,disabled-by-default-devtools.timeline,blink.user_timing,v8'})
  p.evaluate("performance.mark('afp-qa-clock-anchor');window.__perfQA.anchor=performance.getEntriesByName('afp-qa-clock-anchor')[0].startTime")
  p.wait_for_timeout(2000)
  p.evaluate('window.__perfQA.steadyStart=performance.now()')
  played=0; peak=0
  t=time.monotonic()
  while time.monotonic()-t<20:
   state=p.evaluate('window.__AFP295Debug.snap()');peak=max(peak,len(state['units']))
   card=p.locator('#battleRoster .battlePick.energy-ready').first
   if card.count() and (rect:=card.bounding_box(timeout=1200)):
    x,y=rect['x']+rect['width']/2,rect['y']+rect['height']/2
    p.mouse.move(x,y);p.mouse.down();p.mouse.move(w*.39,state['lanes'][[1,0,2][played%3]],steps=7);p.mouse.up();played+=1
   p.wait_for_timeout(390)
  cd.send('Tracing.end')
  for _ in range(50):
   if stream:break
   p.wait_for_timeout(100)
  assert len(stream)==1
  with (out/f'{w}.trace.json').open('wb') as f:
   while True:
    r=cd.send('IO.read',{'handle':stream[0],'size':200000})
    payload=r.get('data','')
    f.write(base64.b64decode(payload) if r.get('base64Encoded') else payload.encode())
    if r.get('eof'):break
  cd.send('IO.close',{'handle':stream[0]})
  q=p.evaluate("""()=>({...window.__perfQA,end:performance.now(),links:performance.getEntriesByType('navigation').map(n=>({dom:n.domContentLoadedEventEnd,load:n.loadEventEnd})),render:window.__afLastDrawError||null})""")
  assert not err and not q['render'] and q['draw'] and q['art']>=q['click'] and played and peak,(err,q['render'],played,peak)
  q.update(width=w,drags=played,peak_units=peak)
  (out/f'{w}.json').write_text(json.dumps(q,separators=(',',':')))
  p.screenshot(path=out/f'{w}.png')
  print(w,played,peak,len(q['draw']),round(q['art']-q['click']),flush=True)
  c.close()
 b.close()
srv.shutdown()
(out/'source.json').write_text(json.dumps({'sha256':hashlib.sha256(source).hexdigest(),'test_draw_instrumentation_only':True})+'\n')
