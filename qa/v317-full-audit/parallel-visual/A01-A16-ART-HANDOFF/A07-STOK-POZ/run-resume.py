from pathlib import Path
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright
from base64 import b64decode
import os,sys,json,hashlib
root=Path(__file__).parent;sha=sys.argv[2];src=Path(sys.argv[1]).read_bytes();assert hashlib.sha256(src).hexdigest()==sha
out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
m=b'})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">'
assert src.count(m)==1
doc=src.replace(m,(root/'fixture.js').read_bytes()+m)
drawhook=b"  af285PoseEnv(u,env);const M=AF321.pose(poseK,st,env);"
grave=b'    af311DrawGrave(f,x,y,alpha);'
assert doc.count(drawhook)==doc.count(grave)==1
doc=doc.replace(drawhook,drawhook+b"if(u.heroType==='af37_buz_elementali')window.qaSkeletonMesh?.(K,M,env,x,y);")
doc=doc.replace(grave,grave+b"window.qaWolfGrave?.(f,x,y+(f.graveYOffset||0),alpha);")
bk=b'    ctx.drawImage(img,(frame%4)*w,Math.floor(frame/4)*h,w,h,left,top,w,h);'
assert doc.count(bk)==1
doc=doc.replace(bk,bk+b"if(id==='af37_buz_elementali')window.qaIceBaked?.(frame,img.width||img.naturalWidth);")
sk=b"&&AF321.skin2D(ctx,K,M,V,afGhostAlpha,flash,outline,u,[st.P.cx,st.P.cy])){}"
assert doc.count(sk)==1
doc=doc.replace(sk,sk[:-1]+b"if(u.heroType==='af37_buz_elementali')window.qaIceBaked?.(-1,0);}")
class S(BaseHTTPRequestHandler):
 def log_message(self,*a):pass
 def do_GET(self):
  self.send_response(200);self.send_header('Content-Type','text/html;charset=utf-8');self.end_headers()
  try:self.wfile.write(doc)
  except BrokenPipeError:pass
srv=ThreadingHTTPServer(('127.0.0.1',0),S);Thread(target=srv.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{srv.server_port}/'
result={'sha':sha,'card':'af37_buz_elementali','tickMs':16,'runs':[]}
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROMIUM'],args=['--no-sandbox','--disable-dev-shm-usage'])
 for w in (740,800):
  cx=b.new_context(viewport={'width':w,'height':360},has_touch=True,is_mobile=True)
  cx.route('**/*',lambda r:r.continue_() if r.request.url.startswith(url) else r.abort());cx.add_init_script("localStorage.setItem('afpFtueOffV1','1')")
  p=cx.new_page();errs=[];p.on('pageerror',lambda e:errs.append(str(e)));p.goto(url,wait_until='load',timeout=90000);p.wait_for_function('afp309BootReady===true')
  guest=p.locator('button[data-act=guest]').first;guest.tap();guest.wait_for(state='hidden');p.evaluate('qaWolf.start()');p.wait_for_function('qaWolf.ready()',timeout=35000);p.wait_for_timeout(1500)
  for team in ('ally','enemy'):
   for lane in (0,1,2):
    for scen,n in [('walk',80),('advance',225),('hurt',60),('grave',80)]:
     if w==740 and (lane!=1 or scen!='advance'):continue
     key=f'{w}-{team}-L{lane}-{scen}';p.evaluate('a=>qaWolf.setup(...a)',[team,lane,scen]);dims=p.evaluate('qaWolf.dims()')
     # Save coverage in all lanes; save a dense clip only in the centre. Whole scene used for measurements, proof crops only.
     freq=1 if lane==1 and scen=='advance' else (3 if lane==1 else 16)
     batch=p.evaluate('a=>qaWolf.batch(...a)',[scen,n,freq,[int(w*.29),max(0,17+lane*47),int(w*.46),162]])
     r=batch['rows']; assert len(r)==n and not any(s['err'] for s in r),(key,[s['err'] for s in r if s['err']])
     for i,raw in batch['shots']:(out/f'{key}-t{i:03}.webp').write_bytes(b64decode(raw.split(',',1)[1]))
     result['runs'].append({'key':key,'width':w,'dims':dims,'team':team,'lane':lane,'scenario':scen,'steps':r})
     print(key,sorted(set((f['rig'],f['mode']) for s in r for f in s['frames'])),r[-1]['attacks'],r[-1]['hp'],sum(bool(s['stones']) for s in r),flush=True)
     tmp=out/'trace.next.json';tmp.write_text(json.dumps(result,ensure_ascii=False,separators=(',',':')));tmp.replace(out/'trace.json')
  assert not errs,errs;cx.close()
 b.close()
