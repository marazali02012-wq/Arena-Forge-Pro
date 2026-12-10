import os,secrets,hashlib,sys,re,json
from pathlib import Path
from base64 import b64decode
from playwright.sync_api import sync_playwright
from threading import Thread
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
root=Path(__file__).parent
src,out,expected=Path(sys.argv[1]),Path(sys.argv[2]),sys.argv[3]
data=src.read_bytes()
assert hashlib.sha256(data).hexdigest()==expected,'pinned host hash mismatch'
out.mkdir(exist_ok=False)
marker=re.compile(rb'\}\)\(\);\n{2,6}</script>\n<script id="v246HeroicHomeLayout">')
assert len(marker.findall(data))==1
needle=b"   const size = meta.cell * scale, direction = facing || (team === 'ally' ? 1 : -1);"
assert data.count(needle)==1
doc=data.replace(needle,needle+b"if(type==='afn_gece_yirticisi')window.qaPawsLayout?.(state,frame,direction,team,x,y,px,feet,scale,img.naturalWidth,img.naturalHeight);")
doc=marker.sub(lambda m:(root/'walk-fixture.js').read_bytes()+m[0],doc)
token=secrets.token_hex(12)
class S(BaseHTTPRequestHandler):
 def log_message(self,*a):pass
 def do_GET(self):
  if self.path!='/'+token:
   self.send_error(404);return
  self.send_response(200);self.send_header('Content-Type','text/html;charset=utf-8');self.end_headers()
  try:self.wfile.write(doc)
  except BrokenPipeError:pass
sv=ThreadingHTTPServer(('127.0.0.1',0),S)
Thread(target=sv.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{sv.server_port}/{token}'
result={'sha':expected,'timing_ms':16,'runs':[]}
quick=os.getenv('QA_QUICK')
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROMIUM'],args=['--no-sandbox','--disable-dev-shm-usage'])
 for w in ((740,) if quick else (740,800)):
  cx=b.new_context(viewport={'width':w,'height':360},has_touch=True,is_mobile=True)
  cx.route('**/*',lambda r:r.continue_() if r.request.url==url else r.abort())
  cx.add_init_script("localStorage.setItem('afpFtueOffV1','1')")
  pg=cx.new_page();errors=[];pg.on('pageerror',lambda e:errors.append(str(e)))
  pg.goto(url,timeout=90000,wait_until='load')
  pg.wait_for_function('window.afp309BootReady===true&&window.qaPaws')
  guest=pg.locator('button[data-act=guest]').first;guest.tap();guest.wait_for(state='hidden')
  pg.evaluate('qaPaws.start()');pg.wait_for_function('qaPaws.ready()',timeout=35000)
  dims=pg.evaluate('qaPawsApi.status()')
  assert dims[:2]==[w,360] and dims[4]=='2d',dims
  for team in (('ally',) if quick else ('ally','enemy')):
   for lane in (range(1) if quick else range(3)):
    key=f'{w}-{team}-L{lane}'
    pg.evaluate('a=>qaPaws.setup(...a)',[team,lane])
    shot=[4,13,20,29,38,47,64,73] if lane==1 or quick else []
    batch=pg.evaluate('a=>qaPaws.batch(...a)',[144,shot])
    assert not errors and not any(r['error'] for r in batch['rows']),(key,errors)
    for j,s in batch['images'].items():
     (out/f'{key}-t{int(j):03d}.webp').write_bytes(b64decode(s.split(',',1)[1]))
    result['runs'].append({'key':key,'dims':dims,'team':team,'lane':lane,'steps':batch['rows']})
  asset=pg.evaluate('qaPaws.asset()')
  assert asset.startswith('data:image/webp;base64,')
  assetsha=hashlib.sha256(b64decode(asset.split(',',1)[1])).hexdigest()
  if 'atlas_sha' in result:assert result['atlas_sha']==assetsha
  result['atlas_sha']=assetsha
  cx.close()
 b.close()
(out/'trace.json').write_text(json.dumps(result,separators=(',',':')))
print(result['sha'],result['atlas_sha'],len(result['runs']),sum(len(x['steps']) for x in result['runs']))
