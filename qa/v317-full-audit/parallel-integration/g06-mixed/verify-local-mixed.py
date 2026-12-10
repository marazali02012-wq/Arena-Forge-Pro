from pathlib import Path
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright
from base64 import b64decode
from hashlib import sha256
import os,sys,json
root=Path(sys.argv[1]); result=root/'proof'; result.mkdir(exist_ok=True)
files={'old':root.parent/'a01-intake/a01-v2-current.html','red':root/'red.html','new':root/'candidate.html'}
pins={'old':'c4e5166092458115ceda139239786023d073c0fefc1f26b1076b1a938a2d238e','red':'f84b037617dd52de3db786b981c3329a6570b8df86611e92a13f3897392ea2c2','new':'c9cb5961a586c18a65cb16e8635fde50bfe2c5d464915cda24958003a6acb461'}
mark=b'})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">'
f=Path(sys.argv[2]).read_bytes()
before=b"netRemote(){window.__AFPOnlineContext="
assert f.count(before)==1
f=f.replace(before,b"""netRemote(){
   window.qaLegacy=0;
   const oldStroke=ctx.stroke.bind(ctx);
   ctx.stroke=function(...a){if(ctx.strokeStyle==='#f7eb8d')window.qaLegacy++;return oldStroke(...a);};
   window.__AFPOnlineContext=""")
docs={}
for k,p in files.items():
 b=p.read_bytes()
 assert sha256(b).hexdigest()==pins[k] and b.count(mark)==1
 docs['/'+k]=b.replace(mark,f+mark)
class Handler(BaseHTTPRequestHandler):
 def log_message(self,*_):pass
 def do_GET(self):
  value=docs.get(self.path)
  if value is None:self.send_error(404);return
  self.send_response(200);self.send_header('Content-Type','text/html;charset=utf-8');self.end_headers()
  try:self.wfile.write(value)
  except (BrokenPipeError,ConnectionResetError):pass
srv=ThreadingHTTPServer(('127.0.0.1',0),Handler); Thread(target=srv.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{srv.server_port}'
all_rows={}
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path=os.environ['CHROMIUM'],args=['--no-sandbox','--disable-dev-shm-usage'])
 for w in (740,800):
  def open_page(version):
   c=browser.new_context(viewport={'width':w,'height':360},has_touch=True,is_mobile=True)
   c.route('**/*',lambda r:r.continue_() if r.request.url.startswith(url+'/') else r.abort())
   c.add_init_script("localStorage.setItem('afpFtueOffV1','1')")
   p=c.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
   p.goto(url+'/'+version,wait_until='load',timeout=90000)
   p.wait_for_function('window.afp309BootReady===true&&window.qaG01G02')
   g=p.locator('button[data-act=guest]').first;g.tap();g.wait_for(state='hidden')
   p.evaluate('qaG01G02.start()');p.wait_for_function('qaG01G02.ready()',timeout=35000)
   return c,p,errors
  hosts={}
  for version in ('old','new'):
   c,p,err=open_page(version)
   p.evaluate("qaG01G02.setup('ally',1,4225,.12); qaG01G02.netHost()")
   p.wait_for_function('qaG01G02.readyPair()',timeout=30000)
   hosts[version]=p.evaluate("""()=>{const arr=[];for(let j=0;j<49;j++){
    const s=qaG01G02.step();arr.push({i:j,t:s.ts,hp:[s.a.hp,s.b.hp],x:[s.a.x,s.b.x],snap:qaG01G02.snapshot(),hostFrozen:s.socket.frozen});
   }return arr}""")
   assert not err,err
   c.close()
  assert all([a['t'],a['hp'],a['x']]==[b['t'],b['hp'],b['x']] for a,b in zip(hosts['old'],hosts['new']))
  combos=[('old','old'),('old','new'),('new','new'),('new','old')]
  if w==740:combos.append(('old','red'))
  for hv,rv in combos:
   c,p,err=open_page(rv)
   p.evaluate('qaG01G02.netRemote()')
   rows=[]
   for r in hosts[hv]:
    s=r['snap']
    view=p.evaluate('s=>{window.qaLegacy=0;const r=qaG01G02.mirror(s);return {...r,legacy:window.qaLegacy}}',s)
    assert view['ok'] and view['hp']==r['hp'],(w,hv,rv,r['i'],view)
    fx=[v for v in s['af285Fx'] if v['k']=='scout_arrow']
    rows.append({'i':r['i'],'hp':r['hp'],'x':r['x'],'fx':fx,'view':view})
    if r['i']==36:
     shot=p.evaluate('qaG01G02.shot()')
     (result/f'{w}-{hv}-{rv}.webp').write_bytes(b64decode(shot.split(',')[1]))
   assert not p.evaluate('s=>qaG01G02.mirror(s).ok',hosts[hv][-1]['snap'])
   assert not err,err
   nfx=sum(bool(r['fx']) for r in rows)
   frozen=sum(bool(r['view']['frozen']) for r in rows)
   legacy=sum(bool(r['view']['legacy']) for r in rows)
   assert nfx>0 and all(r['hp'][1]>=2971 for r in rows)
   assert all((f['a'],f['b'])==((0,0) if hv=='old' else (701,702)) for r in rows for f in r['fx'])
   key=f'{w}-{hv}-{rv}'
   all_rows[key]={'fxFrames':nfx,'frozenFrames':frozen,'legacyFrames':legacy,'rows':rows}
   print(key,nfx,frozen,legacy,rows[-1]['hp'],flush=True)
   c.close()
 browser.close()
(result/'trace.json').write_text(json.dumps({'pins':pins,'runs':all_rows},separators=(',',':')))

# Verified 740 and 800: new followers draw 9/9 with either source; updated
# positive IDs retain exact bow pivot. An old follower remains unchanged.
# Before dummy-free local red receives valid no-ID snapshots but draws zero.
# All 441 genuine app snapshots local only, no live endpoints or sockets.
# Result trace SHA=2216f3aa0bb77e1bee075c7ad1b44cb3de455b9a6e5eabf07676784549ad33f7.
