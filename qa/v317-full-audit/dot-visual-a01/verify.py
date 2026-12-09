from pathlib import Path
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright
from hashlib import sha256
from base64 import b64decode
import os,sys,json,re

folder=Path(__file__).resolve().parent
source=Path(sys.argv[1]).read_bytes()
out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
actual=sha256(source).hexdigest()
if len(sys.argv)>3:assert actual==sys.argv[3],actual
marker=b'})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">'
doc_source=source.replace(b'\r\n',b'\n')
if doc_source.count(marker)!=1:
 marker=marker.replace(b'\n\n\n\n',b'\n\n\n')
assert doc_source.count(marker)==1
doc=doc_source.replace(marker,(folder/'fixture.js').read_bytes()+marker)
class Handler(BaseHTTPRequestHandler):
 def do_GET(self):
  self.send_response(200)
  self.send_header('Content-Type','text/html;charset=utf-8')
  self.send_header('Content-Length',str(len(doc)))
  self.end_headers()
  try:self.wfile.write(doc)
  except (BrokenPipeError,ConnectionResetError):pass
 def log_message(self,*a):pass
server=ThreadingHTTPServer(('127.0.0.1',0),Handler)
Thread(target=server.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{server.server_port}/'
atlas={}
for match in re.finditer(rb'"afn_gece_yirticisi/(\w+)":"data:image/(\w+);base64,([^"]+)"',source):
 name,format,serial=match.groups()
 data=b64decode(serial,validate=True)
 k=name.decode()
 atlas.setdefault(k,[]).append(dict(format=format.decode(),bytes=len(data),sha=sha256(data).hexdigest()))
 (out/f'atlas-{k}-{len(atlas[k])}.{format.decode()}').write_bytes(data)
result={'sha256':actual,'atlas':atlas,'runs':[]}
def save():
 (out/'checks.json').write_text(json.dumps(result,ensure_ascii=False,indent=1))
save()
with sync_playwright() as p:
 browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM') or None,args=['--no-sandbox','--disable-dev-shm-usage'])
 for width in (740,800):
  c=browser.new_context(viewport={'width':width,'height':360},has_touch=True,is_mobile=True)
  c.route('**/*',lambda r:r.continue_() if r.request.url.startswith(url) or r.request.url.startswith('data:') else r.abort())
  c.add_init_script("localStorage.setItem('afpFtueOffV1','1')")
  page=c.new_page();errors=[]
  page.on('pageerror',lambda e:errors.append(str(e)))
  try:
   page.goto(url,wait_until='load',timeout=90000)
   page.wait_for_function('window.afp309BootReady===true&&window.dotA01',timeout=50000)
   guest=page.locator('button[data-act=guest]').first;guest.tap();guest.wait_for(state='hidden')
   page.evaluate('dotA01.start()')
   page.wait_for_function('dotA01.ready()',timeout=35000)
   page.wait_for_timeout(1300)
   for team in ('ally','enemy'):
    for lane in (0,1,2):
     case=page.evaluate('([team,lane])=>dotA01.exercise(team,lane)',[team,lane])
     for name,i,v in case.pop('frames'):
      (out/f'{width}-{team}-lane{lane}-{i:03}-{name}.webp').write_bytes(b64decode(v.split(',')[1]))
     result['runs'].append(dict(width=width,team=team,lane=lane,errors=errors.copy(),**case))
     save()
     assert not errors,errors
     assert not any(r['e'] for r in case['rows']), (width,team,lane)
     assert all(r['p']==[39819,39819] for r in case['rows']), (width,team,lane)
     assert case['rows'][0]['unit'][0]!=case['rows'][-1]['unit'][0], (width,team,lane,'no movement')
     assert case['firstHit'], (width,team,lane,'no real attack')
     print(width,team,lane,case['firstHit'],case['firstHurt'],case['special'],flush=True)
  except Exception:
   page.screenshot(path=str(out/f'{width}-failure.png'),timeout=5000)
   raise
  finally:c.close()
 browser.close()
assert len(result['runs'])==12
