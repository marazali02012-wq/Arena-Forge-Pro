from pathlib import Path
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright
from base64 import b64decode
import os,sys,json,hashlib
here=Path(__file__).parent
src=Path(sys.argv[1]).read_bytes(); out=Path(sys.argv[2]);out.mkdir(exist_ok=True)

marker=b'})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">'
assert src.count(marker)==1
doc=src.replace(marker,(here/'special-fixture.js').read_bytes()+marker)
anchor=b"   return sprite || (state !== 'idle' ? drawFrame(ctx, type, 'idle', 0,"
assert doc.count(anchor)==1
doc=doc.replace(anchor,b"   u.__qaBulkAtlas=(sprite&&state==='attack')?(candidateAtlas?.frame??null):null;\n"+anchor)
class H(BaseHTTPRequestHandler):
 def log_message(self,*_):pass
 def do_GET(self):
  self.send_response(200);self.send_header('Content-Type','text/html;charset=utf-8');self.end_headers()
  try:self.wfile.write(doc)
  except BrokenPipeError:pass
sv=ThreadingHTTPServer(('127.0.0.1',0),H);Thread(target=sv.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{sv.server_port}/'
res={'sha':hashlib.sha256(src).hexdigest(),'rows':{}}
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROMIUM'],args=['--no-sandbox','--disable-dev-shm-usage'])
 for w in ((740,) if os.getenv('QA_QUICK') else (740,800)):
  cx=b.new_context(viewport={'width':w,'height':360},has_touch=True,is_mobile=True)
  cx.route('**/*',lambda r:r.continue_() if r.request.url.startswith(url) else r.abort())
  cx.add_init_script("localStorage.setItem('afpFtueOffV1','1')")
  p=cx.new_page(); errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  p.goto(url,wait_until='load',timeout=90000)
  p.wait_for_function('window.afp309BootReady===true&&window.qaBowSpecial')
  guest=p.locator('button[data-act=guest]').first;guest.tap();guest.wait_for(state='hidden')
  p.evaluate('qaBowSpecial.start()');p.wait_for_function('qaBowSpecial.ready()',timeout=35000)
  for team in (('ally',) if os.getenv('QA_QUICK') else ('ally','enemy')):
   for lane in (range(1) if os.getenv('QA_QUICK') else range(3)):
    for uid in ('af37_cuce_savasci','af37_kizil_duellocu','af37_golge_suikastci'):
     for scenario in (('normal','special','cut','stealth') if uid=='af37_golge_suikastci' else ('special',)):
      key=f'{w}-{team}-{lane}-{uid}-{scenario}'
      p.evaluate('a=>qaBowSpecial.setup(...a)',[uid,team,lane,'normal' if scenario=='normal' else 'special'])
      rows,pics=p.evaluate('''cut=>{const rows=[],pic={};let marked=false;for(let j=0;j<136;j++){
        const r=qaBowSpecial.step(cut);rows.push(r);
        if(!pic.wind&&r.phase===1&&r.atlas!==null)pic.wind=qaBowSpecial.shot();
        if(!pic.tunnel&&r.tunnel)pic.tunnel=qaBowSpecial.shot();
        if(!pic.recover&&r.phase===3)pic.recover=qaBowSpecial.shot();
        if(!pic.late&&r.phase===3&&rows.filter(q=>q.phase===3).length===4)pic.late=qaBowSpecial.shot();
        }return [rows,pic];}''',scenario)
      for n,pic in pics.items():(out/f'{key}-{n}.webp').write_bytes(b64decode(pic.split(',')[1]))
      res['rows'][key]=rows
      assert not errors and not any(x['err'] for x in rows),(key,errors,[r['err'] for r in rows if r['err']][:6])
  cx.close()
 b.close()
(out/'trace.json').write_text(json.dumps(res,separators=(',',':')))

fails=[]
for k,rows in res['rows'].items():
 if k.endswith('golge_suikastci-special'):
  hit=next((r['q'] for r in rows if r['hp'][1]<3000),None)
  assert hit,k
  new=[r for r in rows if r['atlas'] is not None and 31<=r['atlas']<=39]
  assert all(r['q']>=hit and r['phase']==3 and not r['stealth'] for r in new),k
  if not new:fails.append(k)
 elif k.endswith('-stealth'):
  assert all(r['stealth'] and r['atlas'] is None for r in rows),k
 elif k.endswith('-cut'):
  assert all(r['phase']!=3 and r['hp'][1]==3000 for r in rows),k
 elif k.endswith('-normal'):
  assert any(r['hp'][1]<3000 for r in rows) and any(r['atlas'] is not None for r in rows),k
print('missing real recovery',fails)
assert not fails,fails
