"""Offline paired renderer probe, not Android. Patched copy is test-only."""
from pathlib import Path
from playwright.sync_api import sync_playwright
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from threading import Thread
import hashlib, json, os, statistics, sys, psutil, time
src,out=map(Path,sys.argv[1:])
source=src.read_bytes()
digest=hashlib.sha256(source).hexdigest()
assert digest in ('1158c34158d6d7a89bada08845776cf3cd8080fcfd3211528eb9e13f9ce2c9b8','585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777')
out.mkdir(exist_ok=True,parents=True)
marker=b'})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">'
init=b"if(software){diag.gl=false;diag.glError='software-webgl-canvas';gl=null;glCanvas=null;return false;}"
assert source.count(marker)==source.count(init)==1
snippet=b'''
window.perfPair={
start(mode){
 window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;
 window.__AF321_FORCE_2D=mode==='canvas';
 let seed=72;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
 try{startGame('arena');}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false;}
 if(af316Raf)cancelAnimationFrame(af316Raf);
 af321Mode=mode==='canvas'?'2d':'gl';
 window.perfPair.units=[...['ally','enemy'].flatMap((team,b)=>[...Array(12)].map((_,i)=>{
 const type=['af37_kilicli_asker','af37_agir_zirhli','af37_orman_okcu','af37_tas_devi'][i%4],st=heroStats(type);
 return {uid:701+b*12+i,heroType:type,team,lane:i%3,x:(team==='ally'?.37:.63)+(Math.floor(i/3)-1.5)*.034,facingDir:team==='ally'?1:-1,level:st.level,hp:3000,maxHp:3000,atk:st.atk,cd:.25,attackPeriod:st.period,isRoster:true,speed:0,power:st.power,mass:st.mass,dots:{},showLabelUntil:0,spawnedAt:-20};
 }))];units=window.perfPair.units;
 return __af321Diag();
},
ready(){draw(0);return window.__AFPBattleSceneArtReady===true;},
run(n,offset=0){
 const used=new Set(),baked=new Set(),orders=new Set(); window.__qaSkinUsed=used;window.__qaSkinBaked=baked;const first={...AF321.diag};
 const result={raf:[],draw:[],actual:{},flush:0};let prev=0;
 for(let j=0;j<n;j++){
   const i=j+offset,t=performance.now();
   if(prev)result.raf.push(t-prev);prev=t;elapsed=10+i/60;
   for(const u of units){const n=u.uid-701;u.x=(u.team==='ally'?.405:.595)+.115*Math.sin(i*.46+n*1.9);}
   orders.add(units.slice().sort((a,b)=>a.lane-b.lane||a.x-b.x).map(u=>u.uid).join());
   const a=performance.now();draw(1/60);result.draw.push(performance.now()-a);
   result.actual[af321Mode]=(result.actual[af321Mode]||0)+1;
   result.flush=Math.max(result.flush,AF321.diag.lastFlushMs||0);
 }
 return {...result,orderList:[...orders],orders:orders.size,baked:[...baked].sort(),used:[...used].sort(),calls:(AF321.diag.cpuSkinDraws||0)-(first.cpuSkinDraws||0),bakes:(AF321.diag.cpuSkinBakes||0)-(first.cpuSkinBakes||0),fallback:(AF321.diag.fallback2d||0)-(first.fallback2d||0),diag:__af321Diag(),errors:window.__afLastDrawError||null,count:units.length};
}
};
'''
doc=source.replace(marker,snippet+marker)
for old,new in [
 (b'diag.cpuSkinBakes=(diag.cpuSkinBakes||0)+1;',b'diag.cpuSkinBakes=(diag.cpuSkinBakes||0)+1;window.__qaSkinBaked?.add(key.uid);'),
 (b'diag.cpuSkinDraws=(diag.cpuSkinDraws||0)+1;return true;',b'diag.cpuSkinDraws=(diag.cpuSkinDraws||0)+1;window.__qaSkinUsed?.add(key.uid);return true;')]:
 assert doc.count(old)==1
 doc=doc.replace(old,new)
class H(BaseHTTPRequestHandler):
 def log_message(self,*a):pass
 def do_GET(self):
  if self.path!='/':return self.send_error(404)
  self.send_response(200);self.send_header('Content-Type','text/html;charset=utf-8');self.end_headers()
  try:self.wfile.write(doc)
  except BrokenPipeError:pass
server=ThreadingHTTPServer(('127.0.0.1',0),H);Thread(target=server.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{server.server_port}/'
R={'source_sha256':digest,'test_copy_sha256':hashlib.sha256(doc).hexdigest(),'rows':[]}
def cpu(browser):
 found={}
 for proc in psutil.Process().children(recursive=True):
  try:
   argv=proc.cmdline(); typ=next((v.split('=',1)[1] for v in argv if v.startswith('--type=')),None)
   if not typ:
    typ='browser' if 'chrome-headless' in Path(argv[0]).name else None
   if typ:
    stamp=proc.cpu_times();found[proc.pid]=(typ,stamp.user+stamp.system)
  except (IndexError,psutil.NoSuchProcess,psutil.AccessDenied):pass
 return found
def rss(pid):
 try:return int(next(x for x in Path(f'/proc/{pid}/status').read_text().splitlines() if x.startswith('VmRSS:')).split()[1])
 except (OSError,StopIteration):return None
def q(v,a):return round(sorted(v)[int((len(v)-1)*a)],3)
with sync_playwright() as pw:
 for width in (int(os.environ['QA_WIDTH']),):
  for mode in ('canvas',):
   b=pw.chromium.launch(executable_path=os.environ['CHROMIUM'],args=['--no-sandbox','--disable-dev-shm-usage','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
   c=b.new_context(viewport={'width':width,'height':360},device_scale_factor=1)
   c.route('**/*',lambda r:r.continue_() if r.request.url.startswith(url) else r.abort())
   c.add_init_script(f"localStorage.setItem('afpFtueOffV1','1');window.__qaPairSoftwareGL={str(mode=='webgl').lower()};window.__AF321_FORCE_2D={str(mode=='canvas').lower()};")
   p=c.new_page();err=[];p.on('pageerror',lambda e:err.append(str(e)))
   print(width,mode,'launch',flush=True)
   p.goto(url,wait_until='load',timeout=90000);p.wait_for_function('window.afp309BootReady===true')
   g=p.locator('button[data-act=guest]').first;g.click();g.wait_for(state='hidden')
   print(width,mode,'game prepared',flush=True)
   started=p.evaluate('performance.now()')
   p.evaluate('m=>perfPair.start(m)',mode);p.wait_for_function('perfPair.ready()',timeout=30000)
   print(width,mode,'battle ready',flush=True)
   loadms=p.evaluate('performance.now()')-started
   pre=p.evaluate('perfPair.run(6)')
   print(width,mode,"warm done",flush=True);ps0=cpu(None);print(width,mode,"resources ready",flush=True)
   chunks=[]
   for start in range(0,60,10):
    chunks.append(p.evaluate('i=>perfPair.run(10,i)',start))
    print(width,mode,'measured',start+10,flush=True)
    time.sleep(.12)
   r=dict(chunks[-1])
   for key in ('draw',):r[key]=[u for block in chunks for u in block[key]]
   for key in ('used','baked','orderList'):r[key]=sorted({u for block in chunks for u in block[key]})
   for key in ('calls','bakes','fallback'):r[key]=sum(block[key] for block in chunks)
   r['orders']=len(r['orderList']);r['actual']={m:sum(block['actual'].get(m,0) for block in chunks) for m in {m for block in chunks for m in block['actual']}}
   assert not any(block['errors'] for block in chunks)
   ps1=cpu(None);print(width,mode,"draw sample complete",flush=True)
   expected='gl' if mode=='webgl' else '2d'
   assert not err and not r['errors'] and r['count']==24 and r['actual']=={expected:60},(mode,r,err)
   if mode=='webgl':assert r['diag']['engine']['gl'] and r['flush']>0,r['diag']
   rows=[{'type':name,'cpu_ms':round((t1-ps0[pid][1])*1000,2),'rss_kib':rss(pid)} for pid,(name,t1) in ps1.items() if pid in ps0]
   R['rows'].append(dict(width=width,mode=mode,load_ms=round(loadms,2),draw_med_ms=q(r['draw'],.5),draw_p95_ms=q(r['draw'],.95),count=r['count'],orders=r['orders'],baked=r['baked'],used=r['used'],cpu_skin_draws=r['calls'],cpu_skin_bakes=r['bakes'],fallback=r['fallback'],diag=r['diag'],gl_flush_max_ms=r['flush'],process=rows))
   (out/'results.json').write_text(json.dumps(R,indent=2)+'\n')
   assert r['orders']>30 and r['calls']>0
   print(width,mode,R['rows'][-1],flush=True)
   from base64 import b64decode
   pic=p.evaluate("document.querySelector('canvas').toDataURL('image/webp',.82)")
   (out/'arena.webp').write_bytes(b64decode(pic.split(',',1)[1]));b.close()
server.shutdown()
