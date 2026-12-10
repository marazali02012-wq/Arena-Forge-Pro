from pathlib import Path
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright
from base64 import b64decode
import os,sys,json,hashlib,re,io
from PIL import Image, ImageDraw
IDS=('afn_gece_yirticisi afn_kok_titani afn_toprak_yarici afn_kehribar_sovalye afn_sicrayan_kocbasi af37_ates_elementali af37_buz_elementali afn_zincir_kiran afn_kirik_kuklaci afn_kirik_saat_efendisi afn_donuk_mizrakci afn_kapi_ustasi af37_iskelet_savasci af37_iskelet_kalkanli af37_tas_devi af37_orman_ruhu').split()
here=Path(__file__).parent
src=Path(sys.argv[1]).read_bytes();out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
marker=b'})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">'
assert src.count(marker)==1
doc=src.replace(marker,(here/'fixture.js').read_bytes()+marker)
class Server(BaseHTTPRequestHandler):
 def log_message(self,*_):pass
 def do_GET(self):
  self.send_response(200);self.send_header('Content-Type','text/html;charset=utf-8');self.end_headers()
  try:self.wfile.write(doc)
  except BrokenPipeError:pass
sv=ThreadingHTTPServer(('127.0.0.1',0),Server);Thread(target=sv.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{sv.server_port}/'
result={'sha':hashlib.sha256(src).hexdigest(),'contract':'reference: controlled idle/battle, no source edits or clip acceptance','shots':{}}
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROMIUM'],args=['--no-sandbox','--disable-dev-shm-usage'])
 for w in (740,800):
  cx=b.new_context(viewport={'width':w,'height':360},has_touch=True,is_mobile=True);cx.route('**/*',lambda r:r.continue_() if r.request.url.startswith(url) else r.abort());cx.add_init_script("localStorage.setItem('afpFtueOffV1','1')")
  pg=cx.new_page();errors=[];pg.on('pageerror',lambda e:errors.append(str(e)))
  pg.goto(url,wait_until='load',timeout=90000);pg.wait_for_function('window.afp309BootReady===true&&window.qaArt')
  guest=pg.locator('button[data-act=guest]').first;guest.tap();guest.wait_for(state='hidden');pg.evaluate('a=>qaArt.start(a)',IDS);pg.wait_for_function('qaArt.ready()',timeout=35000);pg.wait_for_timeout(900)
  for i,key in enumerate(IDS):
   tag=f'{w}-A{i+1:02}';r=pg.evaluate('a=>qaArt.inspect(...a)',[key,bool(os.getenv('PAIR_ONLY'))]);image=b64decode(r.pop('png').split(',',1)[1]);result['shots'][tag]=r;(out/f'{tag}.png').write_bytes(image)
   assert not r['err'] and len(r['alive'])==(2 if os.getenv('PAIR_ONLY') else 6),r
   print(tag,r['name'],r['mode'],r['alive'][0]['px'],flush=True)
  assert not errors,errors
  cx.close()
 b.close()
(out/'ENGINE.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
