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
 c.add_init_script("localStorage.setItem('afpFtueOffV1','1');"+Path(__file__).with_name('images-init.js').read_text())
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
 p.mouse.click(width*.094,146)
 p.wait_for_timeout(950)
 p.screenshot(path=out/'roster.png')
 q=p.evaluate('''async()=>{const list=[...document.querySelectorAll('#heroGrid .heroCard')].map(c=>[c.dataset.hero,c.querySelector('img.heroPortrait')?.getAttribute('src')||'']);const enc=new TextEncoder().encode(JSON.stringify(list));const h=await crypto.subtle.digest('SHA-256',enc);return {count:list.length,portraits:list.filter(i=>i[1]).length,hash:[...new Uint8Array(h)].map(x=>x.toString(16).padStart(2,'0')).join(''),screen:document.querySelector('#af4Screen')?.dataset.screen||''};}''')
 assert q['count']==66 and q['portraits']==59 and q['screen']=='minions',q
 (out/'roster.json').write_text(json.dumps(q,ensure_ascii=False)+'\n')
 print(q,flush=True)
 assert not err,err
 (out/'image-audit-raw.json').write_text(json.dumps(p.evaluate('window.afpImageAudit'),separators=(',',':'))+'\n')
 b.close()
srv.shutdown()
(out/'result.json').write_text(json.dumps({'sha256':hashlib.sha256(data).hexdigest(),'width':width,'rows':rows,'page_errors':err},indent=2)+'\n')
