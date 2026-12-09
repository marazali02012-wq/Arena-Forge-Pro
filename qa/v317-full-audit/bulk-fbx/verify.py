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
if b'function afBulkDrawAtlas' in doc:
 a=b"   return sprite || (state !== 'idle' ? drawFrame(ctx, type, 'idle', 0,"
 replace(a,b"   u.__qaBulkAtlas=(sprite&&state==='attack')?(candidateAtlas?.frame??null):null;\n"+a)
 a=b'AF321.bowCanvas(ctx,K,M,V,afGhostAlpha,flash,outline,LOW_POWER_DEVICE)'
 replace(a,b'(AF321.bowCanvas(ctx,K,M,V,afGhostAlpha,flash,outline,LOW_POWER_DEVICE)&&(u.__qaBulkArm=true))')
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
  modes=['normal','release','special','stunned','idle']
  rows={}
  for uid in ids:
   row=page.evaluate('([id,t,ms])=>Object.fromEntries(ms.map(m=>[m,qaBulk.drawCase(id,t,m,.55)]))',[uid,team,modes])
   rows[uid]=row
   if uid in ('afn_sicrayan_kocbasi','af37_alev_muhafizi','af37_cuce_savasci','af37_ates_buyucusu'):
    m='special' if 'buyucu' in uid else 'normal'
    page.evaluate('([id,t,m])=>qaBulk.drawCase(id,t,m,.65)',[uid,team,m])
    page.screenshot(path=out/f'{w}-{uid}.jpg',type='jpeg',quality=83)
  real={}
  for uid in ['afn_sicrayan_kocbasi','af37_cuce_savasci','af37_kizil_duellocu','af37_buz_muhafizi','af37_orman_okcu','af37_mavi_buyucu']:
   real[uid]=page.evaluate('([id,t])=>qaBulk.real(id,t)',[uid,team])
  b0['runs'].append(dict(w=w,team=team,visual=rows,real=real,errors=errors))
  (out/'checks.json').write_text(json.dumps(b0,ensure_ascii=False))
  assert not errors,errors
  assert not any(r['error'] for d in rows.values() for r in d.values())
  assert not any(r['error'] for d in real.values() for r in d)
  live=[id for id,r in rows.items() if any(r[m]['paint'] for m in modes[:3])]
  print(w,'drawn',len(live),live,flush=True)
  if os.environ.get('EXPECT_BULK','1')=='1':
   assert len(live)>=39,('Missing the bulk archive motion',len(live))
   assert all(not any(r[m]['paint'] for m in modes[-2:]) for r in rows.values())
  c.close()
 b.close()
