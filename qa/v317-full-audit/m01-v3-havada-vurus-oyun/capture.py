import json,sys,os,hashlib
from pathlib import Path
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright
file,out,variant=Path(sys.argv[1]),Path(sys.argv[2]),sys.argv[3]
out.mkdir(parents=True,exist_ok=True)
doc=file.read_bytes().replace(b'\r\n',b'\n')
marker=b'})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">'
assert doc.count(marker)==1
fix=Path('fixture.js').read_text()
fix=fix.replace("atlas:subject.__qaAtlas||null,","atlas:subject.__qaAtlas||null,")
# A read-only trace around the atlas draw; nothing is injected into tick or damage logic.
needle=b"   const sprite = drawFrame(ctx, type, useSpecial ? 'skill' : state, frame, x, y, px, u.team, alpha, u._afBattleGhostInvalid, u.facingDir);"
assert doc.count(needle)==1
doc=doc.replace(needle,b"   if(type==='af37_kilicli_asker')u.__qaAtlas={state,frame,facing};\n"+needle).replace(marker,fix.encode()+marker)
class S(BaseHTTPRequestHandler):
 def log_message(self,*args):pass
 def do_GET(self):
  self.send_response(200);self.send_header('Content-Type','text/html; charset=UTF-8');self.end_headers()
  try:self.wfile.write(doc)
  except BrokenPipeError:pass
srv=ThreadingHTTPServer(('127.0.0.1',0),S);Thread(target=srv.serve_forever,daemon=True).start()
rows=[];err=[]
try:
 with sync_playwright() as w:
  b=w.chromium.launch(executable_path=os.environ['CHROME'],args=['--no-sandbox','--disable-dev-shm-usage'])
  for width in (800,):
   c=b.new_context(viewport={'width':width,'height':360}, device_scale_factor=1)
   c.add_init_script("localStorage.setItem('afpFtueOffV1','1');window.__AF_M01_V3_CANDIDATE=true;window.__AF_M01_AIR_CANDIDATE=true")
   c.route('**/*',lambda r:r.continue_() if r.request.url.startswith('http://127.0.0.1:') else r.abort())
   p=c.new_page();p.on('pageerror',lambda e:err.append(str(e)))
   p.goto(f'http://127.0.0.1:{srv.server_port}',wait_until='load',timeout=90000)
   p.wait_for_function("window.afp309BootReady===true&&!!window.qaBodyPreview",timeout=80000)
   bt=p.locator('button[data-act=guest]').first;bt.click();bt.wait_for(state='hidden')
   assert p.evaluate("AFNewMinions.has('af37_kilicli_asker')")
   p.evaluate('qaBodyPreview.begin()')
   p.wait_for_function("qaBodyPreview.ready()",timeout=35000)
   p.evaluate("AFNewMinions.preload('af37_kilicli_asker',true)");p.wait_for_timeout(500)
   for team,lane in [('ally',1),('enemy',2)]:
    p.evaluate("([t,l])=>qaBodyPreview.subjectStart(t,l)",[team,lane])
    tr=[]
    for i in range(150):
     a=p.evaluate('qaBodyPreview.step()');tr.append(a)
     p.screenshot(path=out/f'{team}-{i:03}.jpg',type='jpeg',quality=91,timeout=15000)
    assert tr[-1]['hits']>=3 and tr[-1]['enemyHp']<tr[0]['enemyHp'] and all(not x['err'] and x['atlas'] for x in tr)
    assert len({x['atlas']['frame'] for x in tr if x['atlas']['state']=='attack'})>=5
    rows.append({'team':team,'lane':lane,'trace':tr})
    print(team,lane,tr[-1]['hits'],tr[-1]['enemyHp'],flush=True)
   c.close()
  b.close()
finally:
 (out/'result.json').write_text(json.dumps({'file_sha':hashlib.sha256(file.read_bytes()).hexdigest(),'cases':rows,'errors':err},indent=1))
 srv.shutdown()
assert len(rows)==2 and not err,err
