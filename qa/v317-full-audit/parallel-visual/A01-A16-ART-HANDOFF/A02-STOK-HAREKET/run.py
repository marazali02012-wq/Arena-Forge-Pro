from pathlib import Path
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright
from base64 import b64decode
import os,sys,json,hashlib
root=Path(__file__).parent;sha='585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777'
src=Path(sys.argv[1]).read_bytes(); actual=hashlib.sha256(src).hexdigest();assert actual in (sha,'062050b4000508e7c4c70ec2810befee77bd2f858d78136fafa43d203092700a');sha=actual
out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
m=b'})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">'
assert src.count(m)==1
doc=src.replace(m,(root/'fixture.js').read_bytes()+m)
hook=b"   const [top, feet, front, muzzleY] = meta[state][frame];"
drawhook=b"   const size = meta.cell * scale, direction = facing || (team === 'ally' ? 1 : -1);"
assert doc.count(hook)==doc.count(drawhook)==1
doc=doc.replace(drawhook,drawhook+b"if(type==='afn_kok_titani')window.qaRootFrame?.(state,frame,direction,team,!!candidateAtlas,x,y,px,feet,scale,meta,extraPose);")
class S(BaseHTTPRequestHandler):
 def log_message(self,*a):pass
 def do_GET(self):
  self.send_response(200);self.send_header('Content-Type','text/html;charset=utf-8');self.end_headers()
  try:self.wfile.write(doc)
  except BrokenPipeError:pass
srv=ThreadingHTTPServer(('127.0.0.1',0),S);Thread(target=srv.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{srv.server_port}/'
result={'sha':sha,'card':'afn_kok_titani','tickMs':16,'runs':[]}
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROMIUM'],args=['--no-sandbox','--disable-dev-shm-usage'])
 for w in (740,800):
  cx=b.new_context(viewport={'width':w,'height':360},has_touch=True,is_mobile=True)
  cx.route('**/*',lambda r:r.continue_() if r.request.url.startswith(url) else r.abort());cx.add_init_script("localStorage.setItem('afpFtueOffV1','1')")
  p=cx.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.goto(url,wait_until='load',timeout=90000);p.wait_for_function('afp309BootReady===true')
  guest=p.locator('button[data-act=guest]').first;guest.tap();guest.wait_for(state='hidden');p.evaluate('qaRoot.start()');p.wait_for_function('qaRoot.ready()',timeout=35000);p.wait_for_timeout(1200)
  for team in ('ally','enemy'):
   for lane in (0,1,2):
    for scen,target in [('walk','walk'),('normal','attack'),('hurt','hurt')]:
     key=f'{w}-{team}-L{lane}-{scen}';p.evaluate('a=>qaRoot.setup(...a)',[team,lane,scen]); dims=p.evaluate('qaRoot.dims()');seen=set();trace=[]
     for i in range(190 if scen=="walk" else 100):
      r=p.evaluate('a=>qaRoot.step(a)',scen)
      assert not r['err'],(key,r['err'])
      trace.append(r)
      frames=[x for x in r['frames'] if x['state']==target and x['frame'] not in seen]
      if frames:
       raw=p.evaluate('qaRoot.jpg()');im=b64decode(raw.split(',',1)[1])
       for f in frames:
        seen.add(f['frame']);(out/f'{key}-F{f["frame"]}.webp').write_bytes(im)
     result['runs'].append({'key':key,'dims':dims,'team':team,'lane':lane,'scenario':scen,'recorded':sorted(seen),'steps':trace})
     print(key,sorted(seen),trace[-1]['attacks'],trace[-1]['hp'],flush=True)
     (out/'trace.json').write_text(json.dumps(result,ensure_ascii=False,separators=(',',':')))
  assert not errors,errors;cx.close()
 b.close()

