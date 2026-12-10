#!/usr/bin/env python3
"""Stock V320 consumer ownership: inspect real lazy FX parse and image requests.
Original HTML is served byte-identically. Observer logs hashes/lengths, not assets,
does not override assets, activity, timers, quality or effect behavior.
"""
from pathlib import Path
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright
import hashlib,json,os,re,sys
src,out=map(Path,sys.argv[1:3]);data=src.read_bytes()
def h(b):return hashlib.sha256(b).hexdigest()
assert h(data)=='585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777'
def span(regex):
 m=list(re.finditer(regex,data));assert len(m)==1,(regex,len(m));return m[0]
afx=span(rb'(?is)<script\b[^>]*\bid=["\']afxAssets["\'][^>]*>(.*?)</script\s*>')[1]
new=span(rb'(?is)<script\b[^>]*data-bundled=["\']af_new_minions\.js["\'][^>]*>(.*?)</script\s*>')
motor=span(rb'(?is)<script\b[^>]*data-bundled=["\']afp_motor\.js["\'][^>]*>(.*?)</script\s*>')
def line(offset):return data.count(b'\n',0,offset)+1
img_rx=rb'data:image/[a-z0-9.+-]+;base64,([A-Za-z0-9+/=]+)'
def metadata(block):
 a=list(re.finditer(img_rx,block))
 return {'bytes':len(block),'sha256':h(block),'image_payload_count':len(a),'base64_chars':sum(len(m[1]) for m in a)}
afx_norm=afx.decode().replace('\r\n','\n').replace('\r','\n')
needle=b"const d=src()?.[key];\n   if(!d?.src)return null;\n   const img=new Image();"
afx_owner=span(re.escape(needle))
fx_line_first=line(afx_owner.start())-2
fx_line_last=fx_line_first+18
profile={'afxPayload':{'length':len(afx_norm),'prefix':afx_norm[:48],'suffix':afx_norm[-48:]},
 'fxLines':[fx_line_first,fx_line_last],'minionLines':[line(new.start(1)),line(new.end(1))]}
report={'source_sha256':h(data),'afxAssets':metadata(afx),
 'af_new_minions':metadata(new[1]),'afp_motor':metadata(motor[1]),'source_line_ranges':{k:v for k,v in profile.items() if k!='afxPayload'},
 'rows':[],'complete':False}
out.mkdir(exist_ok=True,parents=True)
class Handler(BaseHTTPRequestHandler):
 def log_message(self,*_):pass
 def do_GET(self):
  if self.path!='/':return self.send_error(404)
  self.send_response(200);self.send_header('Content-Type','text/html; charset=utf-8')
  self.send_header('Cache-Control','no-store');self.send_header('Content-Length',str(len(data)));self.end_headers();self.wfile.write(data)
srv=ThreadingHTTPServer(('127.0.0.1',0),Handler)
Thread(target=srv.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{srv.server_port}/'
observer=r"""
(cfg)=>{
 const nativeParse=JSON.parse;
 const desc=Object.getOwnPropertyDescriptor(HTMLImageElement.prototype,'src');
 if(!desc?.set)throw new Error('native Image.src setter unavailable');
 let phase='navigation',images=[],parses=[];
 window.__qaOwnerSetPhase=p=>phase=p;
 window.__qaOwnerRead=()=>{
  const groups={};
  for(const e of images){
   const k=e.owner+' '+e.phase;
   const g=groups[k]??=( {count:0,data_chars:0,ready:0,arbitrarySetTimeMs:0} );
   g.count++;g.data_chars+=e.len;
   const src=e.weak.deref();if(src?.complete&&src.naturalWidth>0)g.ready++;
   g.arbitrarySetTimeMs+=e.cost;
  }
  return {parses:parses.slice(),groups,fx:window.__AFXStats?.(),
   newMinionLoaded:window.AFNewMinions?.loaded(),newMinionFailed:window.AFNewMinions?.failed()};
 };
 localStorage.setItem('afpFtueOffV1','1');
 JSON.parse=function(s){
  if(typeof s!=='string'||s.length!==cfg.afxPayload.length||!s.startsWith(cfg.afxPayload.prefix)||!s.endsWith(cfg.afxPayload.suffix))return Reflect.apply(nativeParse,this,arguments);
  const begin=performance.now();
  try{return Reflect.apply(nativeParse,this,arguments);}
  finally{parses.push({phase,ms:performance.now()-begin,chars:s.length});}
 };
 Object.defineProperty(HTMLImageElement.prototype,'src',{...desc,set:function(s){
  if(typeof s!=='string'||!s.startsWith('data:image/'))return Reflect.apply(desc.set,this,arguments);
  const stack=(new Error().stack||'').split('\n').slice(2,6);
  let owner=null;
  for(const loc of stack){
   const m=loc.match(/http:\/\/127\.0\.0\.1:\d+\/:([0-9]+):[0-9]+/);if(!m)continue;
   const n=Number(m[1]);
   if(n>=cfg.fxLines[0]&&n<=cfg.fxLines[1]){owner='AFX sheet';break;}
   if(n>=cfg.minionLines[0]&&n<=cfg.minionLines[1]){owner=loc.includes('afBulkAtlasGet')?'bulk atlas':'new sprite';break;}
  }
  if(!owner)return Reflect.apply(desc.set,this,arguments);
  const t=performance.now(),v=Reflect.apply(desc.set,this,arguments);
  images.push({owner,phase,len:s.length,cost:performance.now()-t,weak:new WeakRef(this)});
  return v;
 }});
};
"""
def save():
 f=out/'results.tmp';f.write_text(json.dumps(report,indent=2)+'\n');f.replace(out/'results.json')
with sync_playwright() as pw:
 for width in (740,800):
  b=pw.chromium.launch(executable_path=os.environ['CHROMIUM'],args=['--no-sandbox','--disable-dev-shm-usage'])
  report['browser']=b.version
  c=b.new_context(viewport={'width':width,'height':360},is_mobile=True,has_touch=True,device_scale_factor=1)
  c.route('**/*',lambda r:r.continue_() if r.request.url==url else r.abort())
  c.add_init_script('('+observer.strip().rstrip(';')+')('+json.dumps(profile)+')')
  p=c.new_page();err=[];p.on('pageerror',lambda e:err.append(str(e)))
  p.goto(url,wait_until='commit',timeout=90000)
  p.wait_for_function('window.afp309BootReady===true',timeout=30000)
  row={'width':width,'stages':[],'page_errors':err};report['rows'].append(row)
  def checkpoint(label):
   z=p.evaluate('window.__qaOwnerRead()')
   row['stages'].append({'name':label,**z});save()
   print(width,label,z,flush=True);return z
  boot=checkpoint('boot')
  assert not boot['parses'] and boot['fx']['state']==0
  p.evaluate("window.__qaOwnerSetPhase('guest');")
  g=p.locator('button[data-act=guest]').first;g.tap();g.wait_for(state='hidden')
  checkpoint('guest')
  p.evaluate("""()=>{window.__qaOwnerSetPhase('echo-intro');window.AFPEchoEvent.open();}""")
  s=p.locator('[data-echo="start"]');s.wait_for(state='visible')
  checkpoint('echo-intro')
  p.evaluate("window.__qaOwnerSetPhase('real-start');");s.tap(timeout=10000)
  p.wait_for_function("window.__AF39.mode()==='echo'&&window.__AF39.playing()&&window.__AFPBattleSceneArtReady&&window.__AFXStats().requested>0",timeout=30000)
  first=checkpoint('first-effects-requested')
  p.evaluate("window.__qaOwnerSetPhase('natural-first-enemy');")
  p.wait_for_function("window.__AFP295Debug.snap().units.some(u=>u.team==='enemy')",timeout=15000)
  last=checkpoint('natural-first-enemy')
  assert len(first['parses'])==1 and first['parses'][0]['phase']=='real-start' and first['fx']['requested']>0 and last['fx']['loaded']>0 and not err
  pic=out/f'{width}-first-enemy.png';p.screenshot(path=pic,timeout=10000);row['frame_sha256']=h(pic.read_bytes())
  row['complete']=True;save();b.close()
report['complete']=True;save();srv.shutdown()
