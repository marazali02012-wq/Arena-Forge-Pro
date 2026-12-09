"""Actual game in Chromium, isolated offline, wall-clock test."""
import hashlib,json,os,sys,time
from pathlib import Path
from threading import Thread
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from playwright.sync_api import sync_playwright
raw=Path(sys.argv[1]).read_bytes();out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
sha=hashlib.sha256(raw).hexdigest();assert sha=='3bc51464a399fbfdd24e6fe38eb677377c6c93ef6938c40f0e5a07ac1c43c71f'
class Handler(BaseHTTPRequestHandler):
 def log_message(self,*args):pass
 def do_GET(self):
  if self.path!='/':self.send_error(404);return
  self.send_response(200);self.send_header('Content-Type','text/html; charset=utf-8');self.end_headers()
  try:self.wfile.write(raw)
  except BrokenPipeError:pass
srv=ThreadingHTTPServer(('127.0.0.1',0),Handler);Thread(target=srv.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{srv.server_port}/'
rows=[]
try:
 with sync_playwright() as pw:
  executable=os.environ.get('CHROME','/usr/bin/chromium')
  b=pw.chromium.launch(executable_path=executable if Path(executable).is_file() else None,args=['--no-sandbox','--disable-dev-shm-usage','--proxy-server=127.0.0.1:9','--proxy-bypass-list=127.0.0.1'])
  cases=[]
  for width,mode in [(740,'arena'),(800,'flag')]:
   c=b.new_context(viewport=dict(width=width,height=360));c.route('**/*',lambda r:r.continue_() if r.request.url.startswith(url) or r.request.url.startswith('data:') else r.abort());c.add_init_script("localStorage.setItem('afpFtueOffV1','1')")
   p=c.new_page();errors=[];p.on('pageerror',lambda e,errors=errors:errors.append(str(e)))
   p.goto(url,wait_until='load',timeout=90000);p.wait_for_function('window.afp309BootReady===true');g=p.locator('button[data-act=guest]').first;g.click();g.wait_for(state='hidden');p.wait_for_function('window.AFPHomeV207.state().visible');cases.append((p,width,mode,errors))
  for p,width,mode,errors in cases:
   start=time.monotonic();assert p.evaluate('m=>AFPModeQueueV2.startModeQueue(m,m)',mode)
   init=p.evaluate('__AFPModeQueueStatus()');rows.append(dict(width=width,mode=mode,initial=init,started=start,first_fallback=None,notices=[],errors=errors));p.screenshot(path=out/f'{width}-queue.png')
  print('initial',[(r['width'],r['initial']['remainingSeconds']) for r in rows],flush=True)
  deadline=time.monotonic()+78
  while time.monotonic()<deadline:
   for (p,width,mode,errors),r in zip(cases,rows):
    if 'battle' in r:continue
    state=p.evaluate('''()=>({queue:__AFPModeQueueStatus(),playing:__AFP171Bridge.isPlaying(),mode:__AF39.mode(),enemy:document.querySelector('#enemyPlayerName')?.textContent,overlay:document.querySelector('#afpModeOnlineQueueOverlay')?.innerText||''})''')
    sec=round(time.monotonic()-r['started'],2)
    if state['queue']['stage'] in ['matched','ready'] and r['first_fallback'] is None:
     r['first_fallback']=sec;p.screenshot(path=out/f'{width}-fallback.png');print(width,'fallback',sec,state['overlay'][:250],flush=True)
    if state['queue']['stage'] in ['matched','ready'] and state['overlay'] not in r['notices']:r['notices'].append(state['overlay'])
    if state['playing']:
     r['battle']={**state,'seconds':sec};p.screenshot(path=out/f'{width}-battle.png');print(width,'battle',sec,state['mode'],state['enemy'],flush=True)
   if all('battle'in r for r in rows):break
   time.sleep(.25)
  b.close()
finally:srv.shutdown()
for r in rows:
 r.pop('started',None)
 r['checks']={'search_60s':r['initial']['remainingSeconds']>=59 and r['first_fallback'] is not None and r['first_fallback']>=59,'truthful_fallback':bool(r['notices']) and all('BOT' in t.upper() and 'RAKİP BULUNDU' not in t.upper() for t in r['notices']),'real_engine_local_bot':bool(r.get('battle',{}).get('playing')) and r.get('battle',{}).get('queue',{}).get('realPvP') is False and r.get('battle',{}).get('queue',{}).get('localOpponent') is True,'no_js_errors':not r['errors']}
(out/'result.json').write_text(json.dumps({'sha256':sha,'rows':rows},ensure_ascii=False,indent=2));print(json.dumps([(r['width'],r['checks']) for r in rows],ensure_ascii=False));sys.exit(0 if all(all(r['checks'].values()) for r in rows) else 1)
