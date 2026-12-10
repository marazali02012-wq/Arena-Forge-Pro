import hashlib,os,sys,json
from pathlib import Path
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright
raw=Path(sys.argv[1]).read_bytes();sha=hashlib.sha256(raw).hexdigest()
dest=Path(sys.argv[2]);dest.mkdir(exist_ok=True,parents=True)
width=int(sys.argv[3])
full_matrix=sys.argv[4:]==['--all-lanes']
mark=b'})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">'
assert raw.count(mark)==1
doc=raw.replace(mark,Path(__file__).with_name('fixture.js').read_bytes()+mark)
class H(BaseHTTPRequestHandler):
 def do_GET(self):
  if self.path!='/':return self.send_error(404)
  self.send_response(200);self.send_header('Content-Type','text/html; charset=utf-8');self.end_headers()
  try:self.wfile.write(doc)
  except BrokenPipeError:pass
 def log_message(self,*a):pass
sv=ThreadingHTTPServer(('127.0.0.1',0),H);Thread(target=sv.serve_forever,daemon=True).start()
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME'],args=['--no-sandbox','--disable-dev-shm-usage'])
 c=b.new_context(viewport={'width':width,'height':360})
 base=f'http://127.0.0.1:{sv.server_port}/'
 c.route('**/*',lambda r:r.continue_() if r.request.url.startswith(base) else r.abort())
 c.add_init_script("localStorage.setItem('afpFtueOffV1','1');document.documentElement;")
 p=c.new_page();err=[];p.on('pageerror',lambda e:err.append(str(e)))
 p.goto(base,wait_until='load',timeout=90000);p.wait_for_function('window.afp309BootReady&&window.__QH')
 g=p.locator('button[data-act=guest]').first;g.click();g.wait_for(state='hidden');assert p.evaluate('__QH.begin()')
 p.wait_for_function('__QH.ready()',timeout=30000)
 rows=[]
 preview_team='ally' if width==740 else 'enemy'
 for team in ('ally','enemy') if full_matrix else (preview_team,):
  for lane in range(3) if full_matrix else (1,):
   for card in ('af37_tas_devi','afn_zincir_kiran'):
    for kind in ('dodge','immune','absorb','prior','partial','direct'):
     row=p.evaluate('args=>__QH.hit(...args)',[card,kind,team,lane])
     rows.append(row)
     if card=='af37_tas_devi' and kind in ('absorb','direct'):
      name=f'{team}-{lane}-{kind}.png' if full_matrix else f'{kind}.png'
      p.screenshot(path=dest/name)
 b.close()
sv.shutdown()
(dest/'result.json').write_text(json.dumps({'sha256':sha,'width':width,'rows':rows,'errors':err},indent=2)+'\n')
assert not err and all(not r['errors'] for r in rows),[err,rows]
for r in rows:
 k=r['kind']; dmg=r['hpBefore']-r['hpAfter']
 assert (dmg==0) == (k in ('dodge','immune','absorb','prior')),r
 if k=='prior':assert r['fx']==.061,r
 elif dmg:assert r['fx']==.13,r
 else:assert r['fx']==0,('no HP damage may not trigger a hurt flash',r)
