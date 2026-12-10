from pathlib import Path
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright
from base64 import b64decode
import os,sys,json,hashlib,re
here=Path(__file__).parent

src=Path(sys.argv[1]).read_bytes(); out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
def insert(doc,needle,extra):
 assert doc.count(needle)==1,needle
 return doc.replace(needle,extra+needle)
marker=re.search(rb'\}\)\(\);\n{2,6}</script>\n<script id="v246HeroicHomeLayout">',src)
assert marker
doc=insert(src,marker.group(),(here/'battle-fixture.js').read_bytes())
doc=insert(doc,b'   if(candidateAtlas){\n     const b=candidateAtlas.box,cs=candidateScale;',b"   if(type==='afn_kirik_kuklaci')window.qaPuppetFrame?.(state,frame,img,direction,team,candidateAtlas?.frame??null);\n")
doc=insert(doc,b'    af311DrawGrave(f,x,y,alpha);',b'    window.qaPuppetGrave?.(f,x,y);\n')
doc=insert(doc,b'  ctx.save();try{afM54Braid(at(from),at(end),p,.67,af285Lite(),.50);}',b"  window.qaPuppetAnchor?.('cast',A,B,a,d,p,i);\n")
doc=insert(doc,b'  afM54Braid(A,B,q,Math.min(1,.78+q*.18)',b"  window.qaPuppetAnchor?.('pull',A,B,a,af285Dir(u),q,i);\n")
doc=insert(doc,b'  ctx.save(); ctx.translate(at.x, 0);\n  if (e.dir',b"  if(f.card==='afn_kirik_kuklaci'&&e.s===28)window.qaPuppetGlyph?.(f,fr,at.x,typeof bond==='undefined'?null:bond);\n")
class H(BaseHTTPRequestHandler):
 def log_message(self,*_):pass
 def do_GET(self):
  self.send_response(200);self.send_header('Content-Type','text/html;charset=utf-8');self.end_headers()
  try:self.wfile.write(doc)
  except BrokenPipeError:pass
sv=ThreadingHTTPServer(('127.0.0.1',0),H);Thread(target=sv.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{sv.server_port}/'
res={'sha':hashlib.sha256(src).hexdigest(),'rows':{}}
assert res['sha']==os.environ.get('A09_SHA','556fbd30d24e5ad427c405631aba9fd501e20313dc3f6789dc5d3d63104ed269')
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROMIUM'],args=['--no-sandbox','--disable-dev-shm-usage'])
 for w in ((740,) if os.getenv('QA_QUICK') else (740,800)):
  cx=b.new_context(viewport={'width':w,'height':360},has_touch=True,is_mobile=True)
  cx.route('**/*',lambda r:r.continue_() if r.request.url.startswith(url) else r.abort())
  cx.add_init_script("localStorage.setItem('afpFtueOffV1','1')")
  p=cx.new_page(); errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  p.goto(url,wait_until='load',timeout=90000)

  p.wait_for_function('window.afp309BootReady===true&&window.qaPuppet')
  guest=p.locator('button[data-act=guest]').first;guest.tap();guest.wait_for(state='hidden')
  p.evaluate('qaPuppet.start()');p.wait_for_function('qaPuppet.ready()',timeout=35000)
  for team in (('ally',) if os.getenv('QA_QUICK') else ('ally','enemy')):
   for lane in (range(1) if os.getenv('QA_QUICK') else range(3)):
    for scenario in ('special','cut','miss','overlap','pull-cut'):
     key=f'{w}-{team}-{lane}-{scenario}'
     p.evaluate('a=>qaPuppet.setup(...a)',[team,lane,scenario])
     rows,pics=p.evaluate('''scene=>{const rows=[],pic={};for(let j=0;j<86;j++){
       const r=qaPuppet.step(scene);rows.push(r);
       const fr=r.frames.at(-1);
       const cap=(n,ok)=>{if(ok&&!pic[n])pic[n]=qaPuppet.jpg();};
       cap('moving',r.drag&&r.glyph.length&&r.marks.some(m=>m.kind==='pull'&&m.p>.55));
       cap('settled',!r.drag&&r.glyph.length&&j>48);
       if(scene==='cut'&&(j===34||j===35))pic['strict-t'+j]=qaPuppet.jpg();
       cap('idle',scene==='idle'&&fr?.state==='idle');
       cap('walk',scene==='walk'&&fr?.state==='walk'&&fr.frame>=2);
       cap('normal',scene==='normal'&&r.attacks[0]>0&&fr?.state==='attack');
       cap('special',scene==='special'&&r.marks.some(m=>m.kind==='pull'&&m.p>.25));
       cap('cast',r.marks.some(m=>m.kind==='cast'&&m.p>.17));
       cap('cut',scene==='cut'&&r.hookCut);
       cap('miss',scene==='miss'&&j===40);
       cap('hurt',scene==='hurt'&&r.hp[0]<3000&&fr?.state==='hurt');
       cap('grave',scene==='grave'&&!r.alive&&r.stones.length);
     }return [rows,pic];}''',scenario)
     assert not errors and not any(r['err'] for r in rows),(key,errors)
     for n,pic in pics.items():(out/f'{key}-{n}.webp').write_bytes(b64decode(pic.split(',')[1]))
     res['rows'][key]=rows
  cx.close()
 b.close()
(out/'trace.json').write_text(json.dumps(res,separators=(',',':')))

print(len(res['rows']),'A09 runtime cases')
