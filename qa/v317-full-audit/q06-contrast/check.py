import sys,json,os,hashlib
from pathlib import Path
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright
home=Path(__file__).parent
mark=b'})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">'
gate=b"if(software){diag.gl=false;diag.glError='software-webgl-canvas';gl=null;glCanvas=null;return false;}"
size=int(sys.argv[1]); browserpath=os.environ['CHROME']; rows={}
for tag,fn in [('base',sys.argv[2]),('test',sys.argv[3])]:
 data=Path(fn).read_bytes()
 assert data.count(mark)==data.count(gate)==1
 doc=data.replace(mark,(home/'fixture.js').read_bytes()+mark).replace(gate,gate.replace(b'if(software)',b'if(software&&!window.__qaOnlySoftwareGL)'))
 class Handler(BaseHTTPRequestHandler):
  def do_GET(self):
   self.send_response(200);self.send_header('Content-Type','text/html');self.end_headers();self.wfile.write(doc)
  def log_message(self,*_):pass
 server=ThreadingHTTPServer(('127.0.0.1',0),Handler);Thread(target=server.serve_forever,daemon=True).start()
 errs=[];out={}
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path=browserpath,args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
  cx=b.new_context(viewport={'width':size,'height':360});url=f'http://127.0.0.1:{server.server_port}/'
  cx.route('**/*',lambda r:r.continue_() if r.request.url.startswith(url) else r.abort())
  cx.add_init_script("window.__qaOnlySoftwareGL=true;localStorage.setItem('afpFtueOffV1','1');let seed=719;Math.random=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);")
  page=cx.new_page();page.on('pageerror',lambda e:errs.append(str(e)))
  page.goto(url,wait_until='load',timeout=90000)
  page.wait_for_function('window.afp309BootReady&&window.qaBodyPreview')
  guest=page.locator('button[data-act=guest]').first;guest.click();guest.wait_for(state='hidden')
  page.evaluate('qaBodyPreview.begin()');page.wait_for_function('qaBodyPreview.ready()',timeout=60000)
  for scenario,step,kind in [('near',7,'back'),('far',0,'back'),('front',7,'front')]:
   page.evaluate("k=>qaBodyPreview.testSetup('gl',k)",kind)
   page.wait_for_timeout(300)
   r=page.evaluate('(step)=>qaBodyPreview.testFrame(0,false,step)',step)
   assert r['mode']=='gl' and not r['err'] and r['lit']==(tag=='test' and scenario=='near'),(tag,scenario,r)
   out[scenario]=r;page.screenshot(path=home/f'{size}-{tag}-{scenario}.png')
  assert not errs,errs
  b.close()
 server.shutdown()
 rows[tag]=out
for k in rows['base']:
 a,b=rows['base'][k],rows['test'][k]
 assert a['positions']==b['positions'] and a['renderOrder']==b['renderOrder'],(a,b)
(home/f'{size}.json').write_text(json.dumps(rows,indent=2))
print(size,'PASS')
