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
fix=Path('fixture.js').read_text().replace("window.__AF321_FORCE_2D=true;af321Mode='2d';","window.__AF321_FORCE_2D=false;if(!AF321.hasGL())throw Error('No WebGL renderer');af321Mode='gl';").replace("hitAt:subject._afHitAt??null,","hitAt:subject._afHitAt??null,renderer:af321Mode,webgl:AF321.hasGL(),calls:AF321.diag.drawCalls||0,rendererKind:AF321.diag.rendererKind,glError:AF321.diag.glError||null,")
fix=fix.replace("atlas:subject.__qaAtlas||null,","atlas:subject.__qaAtlas||null,")
# A read-only trace around the atlas draw; nothing is injected into tick or damage logic.
needle=b"   const sprite = drawFrame(ctx, type, useSpecial ? 'skill' : state, frame, x, y, px, u.team, alpha, u._afBattleGhostInvalid, u.facingDir);"
assert doc.count(needle)==1
doc=doc.replace(needle,b"   if(type==='af37_kilicli_asker')u.__qaAtlas={state,frame,facing};\n"+needle).replace(marker,fix.encode()+marker)
# Test harness only: V316 intentionally excludes software rasterizers by default.
gate=b"    if(software){diag.gl=false;diag.glError='software-webgl-canvas';"
assert doc.count(gate)==1
if variant=='test-gl': doc=doc.replace(gate,gate.replace(b'if(software)',b'if(software&&!window.__qaAllowSoftwareGL)'))
class S(BaseHTTPRequestHandler):
 def log_message(self,*args):pass
 def do_GET(self):
  self.send_response(200);self.send_header('Content-Type','text/html; charset=UTF-8');self.end_headers()
  try:self.wfile.write(doc)
  except BrokenPipeError:pass
srv=ThreadingHTTPServer(('127.0.0.1',0),S);Thread(target=srv.serve_forever,daemon=True).start()
rows=[];err=[]; caps=[]
try:
 with sync_playwright() as w:
  b=w.chromium.launch(executable_path=os.environ['CHROME'],args=['--no-sandbox','--disable-dev-shm-usage','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
  for width in (800,):
   c=b.new_context(viewport={'width':width,'height':360})
   c.add_init_script("localStorage.setItem('afpFtueOffV1','1');window.__AF_M01_V3_CANDIDATE=true;window.__AF_M01_AIR_CANDIDATE=true;window.__qaAllowSoftwareGL=true")
   c.route('**/*',lambda r:r.continue_() if r.request.url.startswith('http://127.0.0.1:') else r.abort())
   p=c.new_page();p.on('pageerror',lambda e:err.append(str(e)))
   p.goto(f'http://127.0.0.1:{srv.server_port}',wait_until='load',timeout=90000)
   p.wait_for_function("window.afp309BootReady===true&&!!window.qaBodyPreview",timeout=80000)
   bt=p.locator('button[data-act=guest]').first;bt.click();bt.wait_for(state='hidden')
   assert p.evaluate("AFNewMinions.has('af37_kilicli_asker')") is True
   p.evaluate('qaBodyPreview.begin()')
   p.wait_for_function("qaBodyPreview.ready()",timeout=35000)
   if True:
    p.evaluate("AFNewMinions.preload('af37_kilicli_asker',true)");p.wait_for_timeout(350)
   caps.append(p.evaluate("() => ({generic:!!document.createElement('canvas').getContext('webgl'),engine:AF321.hasGL(),diag:AF321.diag})"))
   print(caps,flush=True)
   if variant=='guard':
    assert caps[0]['generic'] and not caps[0]['engine'] and caps[0]['diag']['glError']=='software-webgl-canvas'
    continue
   for team in ('ally','enemy'):
    for lane in [0,1,2]:
     p.evaluate("([t,l])=>qaBodyPreview.subjectStart(t,l)",[team,lane])
     tr=[];seen=set()
     for i in range(150):
      a=p.evaluate('qaBodyPreview.step()');tr.append(a)
      at=a['atlas']
      if (i==6 and not at) or (at and at['state'] in ('attack','walk','aerial') and (at['state'],at['frame']) not in seen):
       if (i==6 or at['frame'] in (1,3,5)) and width==800:
        p.screenshot(path=out/f'{width}-{team}-{lane}-{at["state"] if at else "legacy"}-{at["frame"] if at else i}.png')
      if at:seen.add((at['state'],at['frame']))
     r={'width':width,'team':team,'lane':lane,'trace':tr}
     rows.append(r);print(width,team,lane,len(tr),tr[-1]['hits'],min(x['enemyHp'] for x in tr),sorted(seen),flush=True)
     assert tr[-1]['hits']>0 and min(x['enemyHp'] for x in tr)<10000 and all(not x['err'] for x in tr)
     if True: assert len([x for x in seen if x[0]=='attack'])>=3 and len([x for x in seen if x[0]=='walk'])>=3
   c.close()
  b.close()
finally:
 (out/'result.json').write_text(json.dumps({'file_sha':hashlib.sha256(file.read_bytes()).hexdigest(),'cases':rows,'errors':err,'caps':caps},indent=1))
 srv.shutdown()
if variant=='test-gl':
 assert len(rows)==6 and not err and all(x['renderer']=='gl' and x['webgl'] for r in rows for x in r['trace'])
 for r in rows:
  z=r['trace'];h=[x for i,x in enumerate(z) if i and x['hits']>z[i-1]['hits']]
  assert len(h)==5 and [x['atlas']['state'] for x in h]==['aerial','attack','attack','attack','attack']
  assert all(x['atlas']['frame']==3 and x['calls']>0 for x in h),h
  assert len({x['atlas']['frame'] for x in z if x['atlas']['state']=='aerial'})==8

