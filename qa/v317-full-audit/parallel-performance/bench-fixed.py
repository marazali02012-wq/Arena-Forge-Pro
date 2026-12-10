"""Offline paired renderer probe, not Android. Patched copy is test-only."""
from pathlib import Path
from playwright.sync_api import sync_playwright
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from threading import Thread
import hashlib, json, os, statistics, sys
src,out=map(Path,sys.argv[1:])
source=src.read_bytes()
digest=hashlib.sha256(source).hexdigest()
assert digest in ('062050b4000508e7c4c70ec2810befee77bd2f858d78136fafa43d203092700a','585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777')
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
async run(n){
 const result={raf:[],draw:[],actual:{},flush:0};let prev=0;
 for(let i=0;i<n;i++){
   const t=performance.now();
   if(prev)result.raf.push(t-prev);prev=t;elapsed=10+i/60;
   const a=performance.now();draw(1/60);result.draw.push(performance.now()-a);
   result.actual[af321Mode]=(result.actual[af321Mode]||0)+1;
   result.flush=Math.max(result.flush,AF321.diag.lastFlushMs||0);
 }
 return {...result,diag:__af321Diag(),errors:window.__afLastDrawError||null,count:units.length};
}
};
'''
doc=source.replace(marker,snippet+marker).replace(init,init.replace(b'if(software)',b'if(software&&!window.__qaPairSoftwareGL)'))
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
def cpu(browser):return {x['id']:(x['type'],x['cpuTime']) for x in browser.send('SystemInfo.getProcessInfo')['processInfo']}
def rss(pid):
 try:return int(next(x for x in Path(f'/proc/{pid}/status').read_text().splitlines() if x.startswith('VmRSS:')).split()[1])
 except (OSError,StopIteration):return None
def q(v,a):return round(sorted(v)[int((len(v)-1)*a)],3)
with sync_playwright() as pw:
 for width in (740,800):
  for mode in (('canvas','webgl') if width==740 else ('webgl','canvas')):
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
   print(width,mode,"warm done",flush=True);cd=b.new_browser_cdp_session();ps0=cpu(cd)
   r=p.evaluate('perfPair.run(24)'); ps1=cpu(cd)
   expected='gl' if mode=='webgl' else '2d'
   assert not err and not r['errors'] and r['count']==24 and r['actual']=={expected:24},(mode,r,err)
   if mode=='webgl':assert r['diag']['engine']['gl'] and r['flush']>0,r['diag']
   rows=[{'type':name,'cpu_ms':round((t1-ps0[pid][1])*1000,2),'rss_kib':rss(pid)} for pid,(name,t1) in ps1.items() if pid in ps0]
   R['rows'].append(dict(width=width,mode=mode,load_ms=round(loadms,2),draw_med_ms=q(r['draw'],.5),draw_p95_ms=q(r['draw'],.95),count=r['count'],diag=r['diag'],gl_flush_max_ms=r['flush'],process=rows))
   (out/'results.json').write_text(json.dumps(R,indent=2)+'\n')
   print(width,mode,R['rows'][-1],flush=True);b.close()
server.shutdown()
