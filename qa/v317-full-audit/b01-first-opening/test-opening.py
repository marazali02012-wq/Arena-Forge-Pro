import base64,hashlib,io,json,os,sys
from PIL import Image
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from pathlib import Path
from threading import Thread
from playwright.sync_api import sync_playwright
data=Path(sys.argv[1]).read_bytes(); out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True); rows=[]
class Handler(BaseHTTPRequestHandler):
 def log_message(self,*_):pass
 def do_GET(self):
  if self.path!='/':return self.send_error(404)
  self.send_response(200);self.send_header('Content-Type','text/html; charset=utf-8')
  self.end_headers();self.wfile.write(data)
srv=ThreadingHTTPServer(('127.0.0.1',0),Handler);Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROMIUM'],args=['--no-sandbox','--disable-dev-shm-usage'])
 for w in (740,800):
  c=b.new_context(viewport={'width':w,'height':360});c.route('**/*',lambda r:r.continue_() if r.request.url.startswith('http://127.0.0.1:') else r.abort())
  c.add_init_script("localStorage.setItem('afpFtueOffV1','1')")
  p=c.new_page();p.goto(f'http://127.0.0.1:{srv.server_port}/',wait_until='load',timeout=90000)
  p.wait_for_function("window.afp309BootReady===true",timeout=30000)
  g=p.locator('button[data-act=guest]').first;g.click();g.wait_for(state='hidden')
  p.wait_for_timeout(1000);p.mouse.click(w*.149,269)
  go=p.locator('button[data-echo=start]').first;go.wait_for(state='visible',timeout=15000)
  cd=c.new_cdp_session(p);frames=[]
  def frame(m):
   frames.append((m['metadata'].get('timestamp'),m['data']))
   cd.send('Page.screencastFrameAck',{'sessionId':m['sessionId']})
  cd.on('Page.screencastFrame',frame)
  cd.send('Page.startScreencast',{'format':'jpeg','quality':80,'everyNthFrame':1})
  p.wait_for_timeout(150);go.click()
  p.wait_for_function("window.__AF39.mode()==='echo'&&window.__AFP171Bridge.isPlaying()",timeout=20000)
  p.wait_for_timeout(2200);cd.send('Page.stopScreencast')
  assert len(frames)>10
  stats=[]
  for i,(t,enc) in enumerate(frames):
   raw=base64.b64decode(enc)
   im=Image.open(io.BytesIO(raw)).convert('RGB')
   q=im.resize((80,40))
   black=sum(max(rgb)<16 for rgb in q.getdata())/(80*40)
   stats.append({'i':i,'ms':round((t-frames[0][0])*1000,2),'black_fraction':round(black,4)})
   if i in (0,2,5,10,len(frames)-1) or black>.9:(out/f'{w}-{i:03}.jpg').write_bytes(raw)
  assert stats[-1]['black_fraction']<.90
  rows.append({'width':w,'mode':'echo','frames':stats});print(w,len(stats),max(v['black_fraction'] for v in stats),flush=True)
  c.close()
 b.close()
srv.shutdown()

(out/'result.json').write_text(json.dumps({'sha256':hashlib.sha256(data).hexdigest(),'rows':rows},indent=2)+'\n')
