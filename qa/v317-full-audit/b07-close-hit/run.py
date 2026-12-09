import os,sys,hashlib,json
from pathlib import Path
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright
src=Path(sys.argv[1]).read_bytes()
sha=hashlib.sha256(src).hexdigest()
assert sha=='5b3ae6869b031b1f0b64160ebf2d97fa6185887d4b25575463679cae5258d14f'
mark=b'})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">'
assert src.count(mark)==1
src=src.replace(mark,Path(__file__).with_name('fixture.js').read_bytes()+mark)
d=Path(sys.argv[2]);d.mkdir(exist_ok=True,parents=True)
class Handler(BaseHTTPRequestHandler):
 def do_GET(self):
  if self.path!='/':return self.send_error(404)
  self.send_response(200);self.send_header('Content-Type','text/html; charset=utf-8');self.end_headers()
  try:self.wfile.write(src)
  except BrokenPipeError:pass
 def log_message(self,*_):pass
sv=ThreadingHTTPServer(('127.0.0.1',0),Handler);Thread(target=sv.serve_forever,daemon=True).start()
rows=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME'],args=['--no-sandbox','--disable-dev-shm-usage'])
 for width,team in [(740,'ally'),(800,'enemy')]:
  for inject in [0,160]:
   c=b.new_context(viewport={'width':width,'height':360})
   url=f'http://127.0.0.1:{sv.server_port}/'
   c.route('**/*',lambda r:r.continue_() if r.request.url.startswith(url) else r.abort())
   c.add_init_script(f"""localStorage.setItem('afpFtueOffV1','1');window.__delayAttack=0;
    const f=window.createImageBitmap;window.createImageBitmap=async function(...a){{
     if(window.__delayAttack>0&&a[0] instanceof Blob&&a[0].type==='image/webp')await new Promise(r=>setTimeout(r,window.__delayAttack));
     return f.apply(this,a);
    }};""")
   page=c.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
   page.goto(url,wait_until='load',timeout=90000)
   page.wait_for_function('window.afp309BootReady&&window.__B07Close')
   g=page.locator('button[data-act=guest]').first;g.click();g.wait_for(state='hidden')
   assert page.evaluate('__B07Close.start()')
   page.wait_for_function('__B07Close.ready()',timeout=30000)
   page.evaluate('v=>window.__delayAttack=v',inject)
   start=page.evaluate('team=>__B07Close.setup(team)',team)
   series=[];hit=None;first=None
   for i in range(60):
    r=page.evaluate('__B07Close.tick()');series.append(r)
    if not first and r['events']:
     first=r['events'][0]
     page.screenshot(path=d/f'{width}-{inject}-windup.png')
    if hit is None and r['hits']:
     hit=r
     page.screenshot(path=d/f'{width}-{inject}-hit.png')
    if hit and r['events'] and any(x['baked'] for x in r['events']):break
    page.wait_for_timeout(16)
   row={'width':width,'team':team,'injected_ms':inject,'start':start,'first':first,'hit':hit,'last':series[-1],'errors':errors}
   rows.append(row)
   print(width,inject,start,first,hit and [hit['hp'],hit['hitAt']],errors,flush=True)
   (d/'result.json').write_text(json.dumps({'sha256':sha,'rows':rows},indent=2)+'\n')
   c.close()
 b.close()
sv.shutdown()
for r in rows:
 assert not r['errors'] and r['last']['mode']=='2d' and not r['last']['err'],r
 assert r['start']['pool']['bytes']==0 and r['first'] and r['hit']['hp']<r['start']['hp'],r
 assert r['first']['baked'] or r['first']['rig'],r
 assert r['last']['vis'] and any(x['baked'] for x in r['last']['events']),r
