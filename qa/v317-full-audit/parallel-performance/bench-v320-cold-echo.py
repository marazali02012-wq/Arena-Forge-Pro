#!/usr/bin/env python3
"""V320 stock first Echo entry and warm re-entry CPU, Chromium mobile QA.
No private profile, external network, app packaging, accelerated game or FPS claim.
"""
from pathlib import Path
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright
import hashlib,json,os,sys,time,psutil
src,out=map(Path,sys.argv[1:3])
data=src.read_bytes();sha=hashlib.sha256(data).hexdigest()
assert sha=='585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777'
out.mkdir(exist_ok=True,parents=True)
class Handler(BaseHTTPRequestHandler):
 def log_message(self,*_):pass
 def do_GET(self):
  if self.path!='/':return self.send_error(404)
  self.send_response(200);self.send_header('Content-Type','text/html; charset=utf-8');self.send_header('Content-Length',str(len(data)))
  self.end_headers();self.wfile.write(data)
srv=ThreadingHTTPServer(('127.0.0.1',0),Handler)
Thread(target=srv.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{srv.server_port}/'
R={'sha256':sha,'rows':[],'complete':False}
WANT=('TaskDuration','ScriptDuration','LayoutDuration','RecalcStyleDuration','JSHeapUsedSize','Nodes')
def utc():return time.perf_counter_ns()/1e6
def cpu():
 found={}
 for p in psutil.Process().children(recursive=True):
  try:
   argv=p.cmdline()
   typ=next((v.split('=',1)[1] for v in argv if v.startswith('--type=')),None)
   if typ not in ('renderer','gpu-process'):continue
   ts=p.cpu_times()
   found[p.pid]={'kind':typ,'cpu_ms':1000*(ts.user+ts.system),'rss_kib':p.memory_info().rss//1024}
  except (psutil.NoSuchProcess,psutil.AccessDenied):pass
 return found
def diff(a,b):
 os={}
 for tid,p in b['process'].items():
  if tid in a['process']:
   k=p['kind'];z=os.setdefault(k,{'cpu_ms':0,'rss_end_kib':0,'pid_count':0})
   z['cpu_ms']+=round(p['cpu_ms']-a['process'][tid]['cpu_ms'],3);z['rss_end_kib']+=p['rss_kib'];z['pid_count']+=1
 return {'wall_ms':round(b['wall']-a['wall'],2),'cdp':{k:round((1000 if k.endswith('Duration') else 1)*(b['cdp'][k]-a['cdp'][k]),3) for k in WANT if k in a['cdp'] and k in b['cdp']},'os':os}
def save():
 tmp=out/'results.tmp'
 tmp.write_text(json.dumps(R,indent=2)+'\n')
 tmp.replace(out/'results.json')
with sync_playwright() as pw:
 for width in (740,800):
  b=pw.chromium.launch(executable_path=os.environ['CHROMIUM'],args=['--no-sandbox','--disable-dev-shm-usage'])
  R['browser']=b.version
  c=b.new_context(viewport={'width':width,'height':360},device_scale_factor=1,is_mobile=True,has_touch=True)
  c.route('**/*',lambda route:route.continue_() if route.request.url.startswith(url) else route.abort())
  c.add_init_script("localStorage.setItem('afpFtueOffV1','1')")
  p=c.new_page();errs=[];p.on('pageerror',lambda e:errs.append(str(e)))
  cd=c.new_cdp_session(p);cd.send('Performance.enable',{'timeDomain':'threadTicks'})
  def mark():
   now=utc();m={x['name']:x['value'] for x in cd.send('Performance.getMetrics')['metrics']}
   return {'wall':now,'cdp':m,'process':cpu()}
  n0=mark();p.goto(url,wait_until='load',timeout=90000)
  p.wait_for_function('window.afp309BootReady===true',timeout=30000);n1=mark()
  g=p.locator('button[data-act=guest]').first;g.tap();g.wait_for(state='hidden');n2=mark()
  print(width,'menu ready',flush=True)
  for label in ('cold','warm'):
   p.evaluate("""()=>{let seed=317;Math.random=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
   window.AFPEchoEvent.open();}""")
   start=p.locator('[data-echo="start"]');start.wait_for(state='visible',timeout=15000)
   start.scroll_into_view_if_needed()
   xy=start.bounding_box(); assert xy and xy['width']>0 and xy['height']>0
   a=mark()
   p.touchscreen.tap(xy['x']+xy['width']/2,xy['y']+xy['height']/2)
   p.wait_for_function("window.__AF39.mode()==='echo'&&window.__AF39.playing()&&window.__AFPBattleSceneArtReady===true&&window.__AFPBattleSceneFrameReady===true",timeout=36000)
   ready=mark()
   p.wait_for_function("window.__AFP295Debug.snap().units.some(u=>u.team==='enemy')",timeout=12000)
   active=mark()
   row={'width':width,'label':label,'openToArtAndFrameReady':diff(a,ready),'readyToNaturalEnemy':diff(ready,active),
        'stage':p.evaluate("""()=>({mode:window.__AF39.mode(),playing:window.__AF39.playing(),
        artReady:window.__AFPBattleSceneArtReady,frameReady:window.__AFPBattleSceneFrameReady,
        viewport:[innerWidth,innerHeight], units:window.__AFP295Debug.snap().units.length,render:window.__af321Diag?.()})"""),
        'local_page_errors':list(errs)}
   if label=='cold':row.update(navigationToBoot=diff(n0,n1),guestToHide=diff(n1,n2))
   assert row['stage']['mode']=='echo' and row['stage']['units']>0 and row['stage']['viewport']==[width,360] and not errs
   pic=out/f'{width}-{label}.png';p.screenshot(path=pic,timeout=9000)
   row['frame_sha256']=hashlib.sha256(pic.read_bytes()).hexdigest();R['rows'].append(row);save()
   print(width,label,row['openToArtAndFrameReady'],row['readyToNaturalEnemy'],flush=True)
   p.locator('#exitBattle').tap(timeout=8000);p.locator('#af274ExitYes').tap(timeout=8000)
   p.wait_for_function("!window.__AF39.playing()&&document.documentElement.classList.contains('afx-hub')",timeout=15000)
   p.wait_for_timeout(1000)
  b.close()
srv.shutdown();R['complete']=True;save()
