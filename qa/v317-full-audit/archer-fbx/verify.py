import json,sys,os,hashlib
from pathlib import Path
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright
src=Path(sys.argv[1]).read_bytes()
fixture=Path(sys.argv[2]).read_text()
out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
sha=hashlib.sha256(src).hexdigest()

src=src.replace(b"\r\n",b"\n")
def add(anchor,js):
 global src
 a=anchor.encode();assert src.count(a)==1
 src=src.replace(a,js.encode()+a,1)
add('})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">',fixture)
if b'af317DrawBowCanvas' in src:
 a="  if(af321Mode==='gl'&&!window.__AF321_FORCE_2D&&AF321.hasGL())AF321.push(K,M,V,afGhostAlpha,flash,[st.P.cx,st.P.cy],outline);"
 add(a,"  if(u.uid===701)u.__qaBowDraw=false;\n")
 a=b'af317DrawBowCanvas(ctx,K,M,V,afGhostAlpha,flash,outline,LOW_POWER_DEVICE)'
 src=src.replace(a,b'(af317DrawBowCanvas(ctx,K,M,V,afGhostAlpha,flash,outline,LOW_POWER_DEVICE)&&(u.__qaBowDraw=true))',1)
class S(BaseHTTPRequestHandler):
 def log_message(self,*args):pass
 def do_GET(self):
  self.send_response(200);self.send_header('Content-Type','text/html; charset=UTF-8');self.end_headers()
  try:self.wfile.write(src)
  except BrokenPipeError:pass
srv=ThreadingHTTPServer(('127.0.0.1',0),S);Thread(target=srv.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{srv.server_port}/'
result={'sha256':sha,'cases':[]}
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROMIUM'],args=['--no-sandbox','--disable-dev-shm-usage','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
 for width in [740,800]:
  c=b.new_context(viewport={'width':width,'height':360},has_touch=True,is_mobile=True)
  attempted=set()
  def route(r):
   if r.request.url.startswith(url) or r.request.url.startswith('data:'):r.continue_()
   else:
    if '.fbx' in r.request.url.lower() or '.glb' in r.request.url.lower():attempted.add(r.request.url)
    r.abort()
  c.route('**/*',route)
  c.add_init_script("localStorage.setItem('afpFtueOffV1','1')")
  p=c.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  p.goto(url,wait_until='load',timeout=90000)
  p.wait_for_function("window.afp309BootReady===true&&!!window.qaBodyPreview",timeout=80000)
  g=p.locator('button[data-act=guest]').first;g.tap();g.wait_for(state='hidden')
  p.evaluate('qaBodyPreview.begin()')
  p.wait_for_function("qaBodyPreview.ready()",timeout=35000)
  team='ally' if width==740 else 'enemy'
  p.evaluate("team=>qaBodyPreview.subjectStart(team,1,false)",team)
  p.wait_for_function("qaBodyPreview.warm().kind==='af37_orman_okcu'",timeout=22000)
  frames=[]
  for i in range(110):
   q=p.evaluate('qaBodyPreview.step(false)');assert not q['err'] and q['vis'],q
   frames.append(q)
   if i%2==0 and 6<=i<=88 and os.environ.get('FRAMES')=='1':
    p.screenshot(path=out/f'{width}-{i:03d}.jpg',type='jpeg',quality=83)
  result['cases'].append(dict(width=width,team=team,frames=frames))
  (out/'checks.json').write_text(json.dumps(result,indent=1))
  assert not errors,errors
  assert any(x['resolved'] for x in frames)
  if os.environ.get('EXPECT_FBX','1')=='1':
   g=[x for x in frames if x['grip'] and x['draw']]
   assert len(g)>=9, ('FBX not drawn on Canvas',width,len(g))
   assert any(x['grip'][0]<-.15 for x in g) and any(x['grip'][0]>=0 for x in g)
  print(width,team,len(frames),flush=True)
  c.close()
 b.close()
