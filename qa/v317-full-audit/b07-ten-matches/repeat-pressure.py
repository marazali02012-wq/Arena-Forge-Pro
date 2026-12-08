#!/usr/bin/env python3
"""One desktop Chromium session, three real menu/battle/menu cycles without reload."""
import hashlib,json,os,sys,time
from pathlib import Path
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright
src=Path(sys.argv[1]);data=src.read_bytes()
out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
width=int(sys.argv[3]) if len(sys.argv)>3 else 740
class Handler(BaseHTTPRequestHandler):
 def log_message(self,*_):pass
 def do_GET(self):
  if self.path!='/':return self.send_error(404)
  self.send_response(200);self.send_header('Content-Type','text/html; charset=utf-8')
  self.end_headers();self.wfile.write(data)
srv=ThreadingHTTPServer(('127.0.0.1',0),Handler);Thread(target=srv.serve_forever,daemon=True).start()
rows=[]
def rss(pid):
 try:
  s=Path(f'/proc/{pid}/status').read_text()
  return next(int(l.split()[1]) for l in s.splitlines() if l.startswith('VmRSS:'))
 except (OSError,StopIteration):return None
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROMIUM'],args=['--no-sandbox','--disable-dev-shm-usage'])
 bc=b.new_browser_cdp_session()
 c=b.new_context(viewport={'width':width,'height':360})
 c.route('**/*',lambda r:r.continue_() if r.request.url.startswith('http://127.0.0.1:') else r.abort())
 c.add_init_script("localStorage.setItem('afpFtueOffV1','1')")
 p=c.new_page();err=[];p.on('pageerror',lambda e:err.append(str(e)));cd=c.new_cdp_session(p)
 def snapshot(tag,collect=False):
  if collect:cd.send('HeapProfiler.collectGarbage')
  heap=cd.send('Runtime.getHeapUsage')
  dom=cd.send('Memory.getDOMCounters')
  procs=bc.send('SystemInfo.getProcessInfo')['processInfo']
  group={}
  for proc in procs:
   n=proc['type'];m=rss(proc['id'])
   if m is not None:group[n]=group.get(n,0)+m
  rows.append({'name':tag,'collect_garbage':collect,'heap':heap,'dom':dom,'browser_processes_rss_kib':group,'playing':p.evaluate('window.__AF39?.playing?.()??false')})
  (out/'partial.json').write_text(json.dumps(rows,indent=2)+'\n')
  print(tag,round(heap['usedSize']/2**20,2),dom,group.get('renderer'),flush=True)
 p.goto(f'http://127.0.0.1:{srv.server_port}/',wait_until='load',timeout=90000)
 p.wait_for_function("window.afp309BootReady===true",timeout=30000)
 g=p.locator('button[data-act=guest]').first;g.click();g.wait_for(state='hidden')
 p.wait_for_timeout(1300);snapshot('menu-cold',True)
 durations=tuple(map(int,os.getenv("AFP_MATCH_SECONDS","32,16,16").split(",")))
 for n,seconds in enumerate(durations,1):
  p.mouse.click(width*.149,269)
  p.locator('[data-echo="start"]').click(timeout=15000)
  p.wait_for_function("window.__AF39.mode()==='echo' && window.__AF39.playing() && window.__AFPBattleSceneArtReady",timeout=20000)
  t=time.monotonic();plays=0;peak=0;mid=False;waves=0
  while time.monotonic()-t<seconds:
   nxt=p.locator('[data-echo-next]').first
   if nxt.is_visible():nxt.click(timeout=5000);waves+=1
   st=p.evaluate('window.__AFP295Debug.snap()');peak=max(peak,len(st['units']))
   card=p.locator('#battleRoster .battlePick.energy-ready').first
   if card.count() and (rect:=card.bounding_box(timeout=1200)):
    x,y=rect['x']+rect['width']/2,rect['y']+rect['height']/2
    p.mouse.move(x,y);p.mouse.down();p.mouse.move(width*.39,st['lanes'][[1,0,2][plays%3]],steps=7);p.mouse.up();plays+=1
   if not mid and time.monotonic()-t>=seconds/2:snapshot(f'match-{n}-mid');mid=True
   p.wait_for_timeout(340)
  snapshot(f'match-{n}-end');rows[-1].update(drags=plays,peak_units=peak,seconds=round(time.monotonic()-t,2),wave_transitions=waves)
  assert plays and peak and rows[-1]['playing']
  if n==1:p.screenshot(path=out/'match.png')
  nxt=p.locator('[data-echo-next]').first
  if nxt.is_visible():nxt.click(timeout=5000)
  p.locator('#exitBattle').click(timeout=8000)
  p.locator('#af274ExitYes').click(timeout=8000)
  p.wait_for_function("!window.__AF39.playing()&&document.documentElement.classList.contains('afx-hub')",timeout=10000)
  p.wait_for_timeout(1100);snapshot(f'menu-{n}-natural')
  snapshot(f'menu-{n}-after-gc',True)
  if n==len(durations):p.screenshot(path=out/'returned.png')
 p.wait_for_timeout(8000);snapshot('final-idle-8s',True)
 try:
  bc.send('Memory.simulatePressureNotification',{'level':'critical'})
 except Exception as e:
  (out/'pressure-error.txt').write_text(str(e)+'\n')
  raise
 p.wait_for_timeout(800);snapshot('after-pressure-800ms',True)
 p.wait_for_timeout(3200);snapshot('after-pressure-4s',True)
 p.wait_for_timeout(4000);snapshot('after-pressure-8s',True)
 p.screenshot(path=out/'after-pressure.png')
 assert not err,err
 b.close()
srv.shutdown()
(out/'result.json').write_text(json.dumps({'sha256':hashlib.sha256(data).hexdigest(),'width':width,'rows':rows,'page_errors':err},indent=2)+'\n')
