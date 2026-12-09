from pathlib import Path
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright
import os,sys,json,hashlib
D=Path(__file__).parent
source=Path(sys.argv[1]).read_bytes()
out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
marker=b'})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">'
assert source.count(marker)==1
doc=source.replace(marker,(D/'fixture.js').read_bytes()+marker)
def replace(a,b):
 global doc
 assert doc.count(a)==1,a
 doc=doc.replace(a,b)
if b'const afBulkFx4Draws' in doc:
 a=b'try{render();}finally{ctx.restore();}'
 replace(a,b'try{const out=render();if(out?.length&&window.__qaFxRows)window.__qaFxRows.push([render.name,out.length]);}catch(e){(window.__qaFxExceptions??=[]).push([render.name,e.message]);}finally{ctx.restore();}')
 a=b'if(f.card===afM49Kind&&afM49Travel(f,p))return;'
 replace(a,b"if(f.card===afM49Kind&&afM49Travel(f,p)){window.__qaFxRows?.push(['afM49Travel',1]);return;}")
class S(BaseHTTPRequestHandler):
 def log_message(self,*a):pass
 def do_GET(self):
  self.send_response(200);self.send_header('Content-Type','text/html;charset=utf-8');self.end_headers()
  try:self.wfile.write(doc)
  except BrokenPipeError:pass
srv=ThreadingHTTPServer(('127.0.0.1',0),S);Thread(target=srv.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{srv.server_port}/'
b0={'sha':hashlib.sha256(source).hexdigest(),'runs':[]}
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROMIUM'],args=['--no-sandbox','--disable-dev-shm-usage'])
 for w,team in [(740,'ally'),(800,'enemy')]:
  c=b.new_context(viewport={'width':w,'height':360},has_touch=True,is_mobile=True)
  c.route('**/*',lambda r:r.continue_() if r.request.url.startswith(url) else r.abort())
  c.add_init_script("localStorage.setItem('afpFtueOffV1','1')")
  page=c.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
  page.goto(url,wait_until='load',timeout=90000)
  page.wait_for_function('window.afp309BootReady===true&&window.qaBulk')
  guest=page.locator('button[data-act=guest]').first;guest.tap();guest.wait_for(state='hidden')
  page.evaluate('qaBulk.start()')
  page.wait_for_function('qaBulk.ready()',timeout=35000)
  ids=page.evaluate('qaBulk.roster()');assert len(ids)==len(set(ids))==59
  page.evaluate('ids=>qaBulk.warm(ids)',ids)
  page.wait_for_timeout(1300)
  from base64 import b64decode
  ids=['afn_firtina_baglayici','afn_buz_zurnacisi','afn_kar_fenercisi','afn_kapi_ustasi','afn_kiragi_dokuyucusu','afn_kirik_kuklaci','afn_kirik_saat_efendisi','afn_gece_yirticisi','afn_zincir_kiran']
  page.evaluate('window.__qaCaptureFx=true;window.__qaFxExceptions=[]')
  real={}
  for uid in ids:
   ret=page.evaluate('([id,t])=>qaBulk.real(id,t)',[uid,team])
   for i,v in ret['cams']:(out/f'{w}-{uid}-{i}.webp').write_bytes(b64decode(v.split(',')[1]))
   real[uid]=ret['rows']
  b0['runs'].append(dict(w=w,team=team,real=real,errors=errors,fx_errors=page.evaluate('window.__qaFxExceptions')))
  (out/'checks.json').write_text(json.dumps(b0,ensure_ascii=False))
  assert not errors and not b0['runs'][-1]['fx_errors'], (errors,b0['runs'][-1]['fx_errors'][:12])
  assert not any(r['error'] for a in real.values() for r in a)
  actual={i:sum(bool(r['paint']) for r in a) for i,a in real.items()}
  print(w,actual,flush=True)
  enabled=os.environ.get('EXPECT_FX','1')!='0'
  if enabled: assert all(n>0 for n in actual.values()),actual
  else: assert not any(actual.values()),actual
  c.close()
 b.close()
