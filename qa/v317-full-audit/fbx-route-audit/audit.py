import json,sys,os,hashlib
from pathlib import Path
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright
src=Path(sys.argv[1]).read_bytes()
fixture=Path(sys.argv[2]).read_text()
out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
sha=hashlib.sha256(src).hexdigest()
assert sha=='94775b0a6c0761c29b3c69c92c6bd3624984ae724abac1a9c48945320ab9302f'
src=src.replace(b"\r\n",b"\n")
def add(anchor,js):
 global src
 a=anchor.encode();assert src.count(a)==1
 src=src.replace(a,js.encode()+a,1)
fixture=fixture.replace("window.__AF321_FORCE_2D=true;af321Mode='2d';","")
fixture=fixture.replace("atlas:subject.__qaAtlas||null,", "path:subject.__qaPath||null, mode:af321Mode, myAtk:subject.atk, hand:M&&K?Array.from(M).slice(0,54):null,")
add('})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">',fixture)
add('  const custom=window.AFNewMinions.has(u.heroType);',"  if(u.uid===701)u.__qaPath='fallback';\n")
a='  if(af321Mode===\'gl\'&&!window.__AF321_FORCE_2D&&AF321.hasGL())AF321.push(K,M,V,afGhostAlpha,flash,[st.P.cx,st.P.cy],outline);'
add(a,"  if(u.uid===701)u.__qaPath=(af321Mode==='gl'&&!window.__AF321_FORCE_2D&&AF321.hasGL())?'native-webgl-mesh':'native-canvas-mesh';\n")
add('  return true;\n}\nlet afTank2DBaked=null;', "  if(u.uid===701)u.__qaPath='offline-mesh-attack-sheet';\n")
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
  has=p.evaluate("AFNewMinions.has('af37_kilicli_asker')")
  assert not has
  p.evaluate('qaBodyPreview.begin()')
  p.wait_for_function("qaBodyPreview.ready()",timeout=35000)
  for team in ('ally','enemy'):
   p.evaluate("([t,l])=>qaBodyPreview.subjectStart(t,l)",[team,1])
   frames=[];captured=set()
   for i in range(104):
    s=p.evaluate('qaBodyPreview.step()');frames.append(s)
    mode='attack' if s.get('path')=='offline-mesh-attack-sheet' else 'walk' if s.get('walk',0)>.5 else ''
    t=s.get('tau')
    if mode=='attack' and t is not None:mode+='-prepare' if t<0 else '-hit'
    if mode and mode not in captured and (mode!='walk' or i>10):
     captured.add(mode)
     p.screenshot(path=out/f'{width}-{team}-{mode}.png')
   routes={k:sum(x['path']==k for x in frames) for k in sorted({x['path'] for x in frames if x['path']})}
   r=dict(width=width,team=team,render_mode=frames[-1]['mode'],paths=routes,walk_frames=sum(x.get('walk',0)>.5 for x in frames),hits=frames[-1]['hits'],hp_start=frames[0]['enemyHp'],hp_low=min(x['enemyHp'] for x in frames),model_requests=len(attempted),art_atlas_installed=has,errors=errors)
   assert r['hits']>0 and r['hp_low']<r['hp_start'] and r['walk_frames']>4 and not has and not attempted and not errors
   assert all(not x['err'] for x in frames)
   print(r,flush=True);result['cases'].append(r)
   (out/'checks.json').write_text(json.dumps(result,indent=2))
  c.close()
 b.close()
