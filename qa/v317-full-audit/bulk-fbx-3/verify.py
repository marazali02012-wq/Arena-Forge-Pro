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
if b'function afBulkDrawProps' in doc:
 a=b'    afBulkDrawProps(u);'
 replace(a,b'    u.__qaPackProp=afBulkDrawProps(u);')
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
  ids=['afn_mantar_davulcusu','afn_sedef_pervane']
  modes=['special','cast','idle','stunned','dead','ghost','captured','lane']
  rows={}; real={}
  for uid in ids:
   cases=[(m,f) for m in modes for f in ([.25,.52,.83] if m in modes[:2] else [.55])]
   row=[page.evaluate('([id,t,m,f])=>qaBulk.drawCase(id,t,m,f)',[uid,team,m,f]) for m,f in cases]
   rows[uid]=row
   for m,f in cases[:6]:
    page.evaluate('([id,t,m,f])=>qaBulk.drawCase(id,t,m,f)',[uid,team,m,f])
    page.screenshot(path=out/f'{w}-{uid}-{m}-{f}.png')
   real[uid]=page.evaluate('([id,t])=>qaBulk.real(id,t)',[uid,team])
  b0['runs'].append(dict(w=w,team=team,visual=rows,real=real,errors=errors))
  (out/'checks.json').write_text(json.dumps(b0,ensure_ascii=False))
  assert not errors,errors
  assert not any(r['error'] for d in [*rows.values(),*real.values()] for r in d)
  for uid,rr in real.items():
   assert {1,2,3} <= {r['phase'] for r in rr}
   assert any((r['tempo'] or [0])[0]==.73 or r['fan'][0]>0 for r in rr)
  print(w,{i:sum(bool(r['paint']) for r in a) for i,a in rows.items()},flush=True)
  enabled=os.environ.get('EXPECT_PROPS','1')!='0'
  if enabled:
   assert all(all(r['paint'] for r in a[:6]) and not any(r['paint'] for r in a[6:]) for a in rows.values()),'Archived equipment did not draw exclusively in real prep / cast states'
   assert all(sum(bool(r['paint']) for r in d)>3 for d in real.values()),'Missing during real game ticks'
  else: assert not any(r['paint'] for d in [*rows.values(),*real.values()] for r in d)
  c.close()
 b.close()
