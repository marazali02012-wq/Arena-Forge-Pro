#!/usr/bin/env python3
"""One desktop Chromium session, three real menu/battle/menu cycles without reload."""
import hashlib,json,os,re,sys,time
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
 options=['--no-sandbox','--disable-dev-shm-usage']
 if os.getenv('AFP_QA_CANVAS_SOFTWARE')=='1':options+=['--disable-accelerated-2d-canvas']
 b=pw.chromium.launch(executable_path=os.environ['CHROMIUM'],args=options)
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
  group={}; rollup={}; globals_count={}; shared_maps={}
  if collect:
   for expr in ('window','document','document.body'):
    ob=cd.send('Runtime.evaluate',{'expression':expr,'objectGroup':'afp-qa-mem'})['result']
    if 'objectId' in ob:
     got=cd.send('DOMDebugger.getEventListeners',{'objectId':ob['objectId']})['listeners']
     globals_count[expr]=len(got)
   cd.send('Runtime.releaseObjectGroup',{'objectGroup':'afp-qa-mem'})
  for proc in procs:
   n=proc['type'];m=rss(proc['id'])
   if m is not None:group[n]=group.get(n,0)+m
   if collect and n in ('renderer','GPU'):
    try:
     path=Path('/proc')/str(proc['id'])/'smaps_rollup'
     wanted=('Pss','Pss_Anon','Pss_File','Pss_Shmem','Private_Dirty','Private_Clean','Shared_Dirty','Anonymous')
     totals=rollup.setdefault(n,{})
     for line in path.read_text().splitlines():
      name,_,val=line.partition(':')
      if name in wanted:totals[name]=totals.get(name,0)+int(val.strip().split()[0])
    except OSError:pass
   if tag in ('before-pressure','after-pressure','menu-1-after-gc','menu-3-after-gc') and n=='renderer':
    label=None
    try:
     with (Path('/proc')/str(proc['id'])/'smaps').open() as stream:
      for line in stream:
       if re.match(r'^[0-9a-f]+-[0-9a-f]+ ',line):
        parts=line.split(maxsplit=5); label=parts[5].strip() if len(parts)>5 else '[anonymous]'
        label=re.sub(r'(?i)[0-9a-z]{6,}(?= \(deleted\)$)','<id>',label)
        if label.startswith('/dev/shm/'):label=re.sub(r'^/dev/shm/\.org\.chromium\.[^ ]+','/dev/shm/.org.chromium.<id>',label)
        if label.startswith('/memfd:'):label=label.split(' (deleted)')[0].split(':',1)[1];label='memfd:'+label
       elif label and line.startswith(('Rss:','Pss:','Shared_Dirty:','Private_Dirty:')):
        key,value=line.split(':',1);grouped=shared_maps.setdefault(label,{})
        grouped[key]=grouped.get(key,0)+int(value.split()[0])
    except OSError as e:
     raise RuntimeError('renderer mapping diagnostics unavailable') from e
  rows.append({'name':tag,'collect_garbage':collect,'heap':heap,'dom':dom,'browser_processes_rss_kib':group,'process_rollup_kib':rollup,'renderer_mappings':{k:v for k,v in shared_maps.items() if v.get('Pss',0)>0},'global_listener_counts':globals_count,'playing':p.evaluate('window.__AF39?.playing?.()??false')})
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
 p.wait_for_timeout(8000);snapshot('before-pressure',True)
 bc.send('Memory.simulatePressureNotification',{'level':'critical'})
 p.wait_for_timeout(8000);snapshot('after-pressure',True)
 assert not err,err
 b.close()
srv.shutdown()
(out/'result.json').write_text(json.dumps({'sha256':hashlib.sha256(data).hexdigest(),'width':width,'rows':rows,'page_errors':err,'canvas_software_only':os.getenv('AFP_QA_CANVAS_SOFTWARE')=='1'},indent=2)+'\n')
