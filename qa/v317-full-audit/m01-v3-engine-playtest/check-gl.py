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
fix=Path('fixture.js').read_text().replace("window.__AF321_FORCE_2D=true;af321Mode='2d';","window.__AF321_FORCE_2D=false;if(!AF321.hasGL())throw Error('No WebGL renderer');af321Mode='gl';").replace("hitAt:subject._afHitAt??null,","hitAt:subject._afHitAt??null,renderer:af321Mode,webgl:AF321.hasGL(),")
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
  b=w.chromium.launch(executable_path=os.environ['CHROME'],args=['--no-sandbox','--disable-dev-shm-usage','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
  for width in (740,):
   c=b.new_context(viewport={'width':width,'height':360})
   c.add_init_script("localStorage.setItem('afpFtueOffV1','1');window.__AF_M01_V3_CANDIDATE="+('true' if variant=='candidate' else 'false'))
   c.route('**/*',lambda r:r.continue_() if r.request.url.startswith('http://127.0.0.1:') else r.abort())
   p=c.new_page();p.on('pageerror',lambda e:err.append(str(e)))
   p.goto(f'http://127.0.0.1:{srv.server_port}',wait_until='load',timeout=90000)
   p.wait_for_function("window.afp309BootReady===true&&!!window.qaBodyPreview",timeout=80000)
   bt=p.locator('button[data-act=guest]').first;bt.click();bt.wait_for(state='hidden')
   assert p.evaluate("AFNewMinions.has('af37_kilicli_asker')")==(variant=='candidate')
   p.evaluate('qaBodyPreview.begin()')
   p.wait_for_function("qaBodyPreview.ready()",timeout=35000)
   if variant=='candidate':
    p.evaluate("AFNewMinions.preload('af37_kilicli_asker',true)");p.wait_for_timeout(350)
   for team in ('ally','enemy'):
    for lane in [1]:
     p.evaluate("([t,l])=>qaBodyPreview.subjectStart(t,l)",[team,lane])
     tr=[];seen=set()
     for i in range(130):
      a=p.evaluate('qaBodyPreview.step()');tr.append(a)
      at=a['atlas']
      if (i==6 and not at) or (at and at['state'] in ('attack','walk') and (at['state'],at['frame']) not in seen):
       if (i==6 or at['frame'] in (1,3,5)) and width==740:
        p.screenshot(path=out/f'{width}-{team}-{lane}-{at["state"] if at else "legacy"}-{at["frame"] if at else i}.png')
      if at:seen.add((at['state'],at['frame']))
     r={'width':width,'team':team,'lane':lane,'trace':tr}
     rows.append(r);print(width,team,lane,len(tr),tr[-1]['hits'],min(x['enemyHp'] for x in tr),sorted(seen),flush=True)
     assert tr[-1]['hits']>0 and min(x['enemyHp'] for x in tr)<10000 and all(not x['err'] for x in tr)
     if variant=='candidate': assert len([x for x in seen if x[0]=='attack'])>=3 and len([x for x in seen if x[0]=='walk'])>=3
   c.close()
  b.close()
finally:
 (out/'result.json').write_text(json.dumps({'file_sha':hashlib.sha256(file.read_bytes()).hexdigest(),'cases':rows,'errors':err},indent=1))
 srv.shutdown()
assert len(rows)==2 and not err and all(x['renderer']=='gl' and x['webgl'] for r in rows for x in r['trace'])
