#!/usr/bin/env python3
"""TEST ONLY: defer a single existing Echo battlefield bitmap until menu open.
No bytes removed from art or external file/network dependency. No source/package change.
"""
from pathlib import Path
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright
from urllib.parse import urlparse
import base64,hashlib,json,os,re,sys
src,out=map(Path,sys.argv[1:3]);stock=src.read_bytes()
def h(data):return hashlib.sha256(data).hexdigest()
assert h(stock)=='585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777'
def one(doc,a,b):
 assert doc.count(a)==1,a[:120]
 return doc.replace(a,b,1)
pattern=rb"""(<script id="af203-art-preload">)window\.__AF203BattleArt=new Image\(\);window\.__AF203BattleArt\.src='(data:image/webp;base64,[A-Za-z0-9+/=]+)';(</script>)"""
m=list(re.finditer(pattern,stock))
assert len(m)==1;m=m[0];src_url=m[2]
decoded=base64.b64decode(src_url.split(b',',1)[1],validate=True)
assert len(decoded)>300_000 and decoded[:4]==b'RIFF' and decoded[8:12]==b'WEBP'
lazy=m[1]+b"(function(){const src='"+src_url+b"';window.__AF203EnsureBattleArt=function(){if(window.__AF203BattleArt)return window.__AF203BattleArt;const img=new Image();window.__AF203BattleArt=img;img.src=src;return img;};})();"+m[3]
candidate=one(stock,m[0],lazy)
owner=b"function open(){build();if(bridge()?.getBattleActive?.()){return;}intro.hidden=false;"
candidate=one(candidate,owner,owner.replace(b"intro.hidden=false;",b"window.__AF203EnsureBattleArt();intro.hidden=false;"))
candidate=one(candidate,b"const art=window.__AF203BattleArt;",b"const art=window.__AF203BattleArt||window.__AF203EnsureBattleArt();")
# Rule body contains the exact original inline WebP payload, not an equivalent-looking render.
for doc in (stock,candidate):assert doc.count(src_url)==1 and h(base64.b64decode(src_url.split(b',',1)[1]))==h(decoded)
# Probe inserted identically into both QA copies to observe real draw completion and fallback attempts.
def instrument(doc):
 doc=one(doc,b"function af203DrawField(){\n  const art=",b"function af203DrawField(){\n  const s=window.__qaEchoField||(window.__qaEchoField={missing:0,drawn:0,firstDraw:null,firstMissing:null});\n  const art=")
 old=b"if(!art?.complete||!art.naturalWidth){\n    ctx.fillStyle='#100e21';"
 doc=one(doc,old,old.replace(b"    ctx.fillStyle",b"    s.missing++;if(s.firstMissing===null)s.firstMissing=performance.now();\n    ctx.fillStyle"))
 old=b"  ctx.restore();\n}\nfunction drawBackground(){"
 return one(doc,old,b"  ctx.restore();s.drawn++;if(s.firstDraw===null)s.firstDraw=performance.now();\n}\nfunction drawBackground(){")
docs={'stock':instrument(stock),'deferred':instrument(candidate)}
out.mkdir(exist_ok=True,parents=True)
class Handler(BaseHTTPRequestHandler):
 def log_message(self,*_):pass
 def do_GET(self):
  kind=urlparse(self.path).path.lstrip('/')
  if kind not in docs:return self.send_error(404)
  doc=docs[kind];self.send_response(200);self.send_header('Content-Type','text/html;charset=utf-8')
  self.send_header('Content-Length',str(len(doc)));self.send_header('Cache-Control','no-store');self.end_headers();self.wfile.write(doc)
srv=ThreadingHTTPServer(('127.0.0.1',0),Handler)
Thread(target=srv.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{srv.server_port}/'
R={'source_sha256':h(stock),'prototype_sha256':h(candidate),'atlas_sha256':h(decoded),'atlas_bytes':len(decoded),
   'instrumented_sha256':{k:h(v) for k,v in docs.items()},'rows':[],'complete':False}
def save():
 t=out/'results.tmp';t.write_text(json.dumps(R,indent=2)+'\n');t.replace(out/'results.json')
with sync_playwright() as pw:
 for width in (740,800):
  for kind in ('stock','deferred'):
   b=pw.chromium.launch(executable_path=os.environ['CHROMIUM'],args=['--no-sandbox','--disable-dev-shm-usage'])
   R['browser']=b.version
   c=b.new_context(viewport={'width':width,'height':360},is_mobile=True,has_touch=True,device_scale_factor=1)
   c.route('**/*',lambda route:route.continue_() if route.request.url in {url+'stock',url+'deferred'} else route.abort())
   c.add_init_script("localStorage.setItem('afpFtueOffV1','1')")
   p=c.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
   p.goto(url+kind,wait_until='commit',timeout=90000)
   p.wait_for_function('window.afp309BootReady===true',timeout=30000)
   boot=p.evaluate("""()=>({elapsed:performance.now(),imageAllocated:!!window.__AF203BattleArt,
     width:window.__AF203BattleArt?.naturalWidth||0})""")
   assert boot['imageAllocated']==(kind=='stock'),boot
   g=p.locator('button[data-act=guest]').first;g.tap();g.wait_for(state='hidden')
   p.evaluate("""()=>{let seed=317;Math.random=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
    window.AFPEchoEvent.open();window.__qaEchoStartBegin=performance.now();}""")
   start=p.locator('[data-echo="start"]');start.tap(timeout=10000)
   p.wait_for_function("window.__AF39.mode()==='echo'&&window.__AF39.playing()&&window.__qaEchoField?.drawn>0",timeout=35000)
   stage=p.evaluate("""async()=>{const img=window.__AF203BattleArt,encoded=img.src.split(',',2)[1];
    const m=Uint8Array.from(atob(encoded),c=>c.charCodeAt(0));
    const digest=Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',m)),x=>x.toString(16).padStart(2,'0')).join('');
    return {srcHash:digest,width:img.naturalWidth,height:img.naturalHeight,field:window.__qaEchoField,
     started:window.__qaEchoStartBegin,mode:window.__AF39.mode(),playing:window.__AF39.playing(),
     ready:window.__AFPBattleSceneArtReady===true&&window.__AFPBattleSceneFrameReady===true};}""")
   assert stage['srcHash']==h(decoded) and stage['width']>0 and stage['height']>0 and stage['playing'] and stage['mode']=='echo'
   p.wait_for_function("window.__AFP295Debug.snap().units.some(u=>u.team==='enemy')",timeout=14000)
   frame=out/f'{width}-{kind}.png';p.screenshot(path=frame,timeout=10000)
   row={'width':width,'kind':kind,'boot':boot,'stage':stage,'openToFirstTexturedFieldMs':round(stage['field']['firstDraw']-stage['started'],3),
    'noFlatFieldBeforeTexture':stage['field']['missing']==0,'frame_sha256':h(frame.read_bytes()),'page_errors':errors}
   R['rows'].append(row);save(); print(width,kind,boot,row['openToFirstTexturedFieldMs'],stage['field']['missing'],stage['srcHash'],flush=True)
   assert not errors,errors
   b.close()
srv.shutdown()
R['complete']=True;R['both_deferred_first_frames_textured']=all(r['noFlatFieldBeforeTexture'] for r in R['rows'] if r['kind']=='deferred');save()
