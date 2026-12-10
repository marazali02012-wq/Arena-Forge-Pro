#!/usr/bin/env python3
"""Exact input SHA, single Chromium at a time, controlled game draw path."""
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright
import hashlib, json, sys, os
fixture=Path(sys.argv[7]).read_text().encode()
fixture=fixture.replace(b"stop();window.__AF321_FORCE_2D=true;af321Mode='2d';window.AFNewMinions.preload(ID,true);",b"stop();window.AFNewMinions.preload(ID,true);")
fixture=fixture.replace(b"  setup(team,lane,kind){",b"""  diag(){return {...AF321.diag}},
  crowd(n,mixed=false){
   stop();elapsed=10;last=performance.now();lastPresentedFrame=last;
   units=Array.from({length:n},(_,i)=>unit(mixed&&i%4===0?'warrior':ID,i%2?'enemy':'ally',i%3,.19+i*.027,800+i,3000));
   for(const x of units)x.speed=heroStats(ID).speed;
  },
  measured(duration){
   const gaps=[], draws=[];let at=null,start=null;
   return new Promise(resolve=>{
    function sample(t){
     if(start===null)start=t;
     if(at!==null)gaps.push(t-at);
     at=t;elapsed=10+(t-start)/1000;
     // Controlled motion, same deterministic positions for both builds; real walking selector needs nonzero dx.
     for(let i=0;i<units.length;i++)units[i].x=.19+i*.027+Math.sin((t-start)/700+i*.08)*.025;
     const s=performance.now();draw(Math.min(.1,(gaps[gaps.length-1]||16.667)/1000));draws.push(performance.now()-s);
     if(t-start<duration){requestAnimationFrame(sample);return;}
     const sum=a=>a.reduce((x,y)=>x+y,0), per=(a,q)=>a.slice().sort((x,y)=>x-y)[Math.min(a.length-1,Math.ceil(a.length*q)-1)];
     resolve({samples:gaps.length,frameHz:1000*gaps.length/sum(gaps),rafP50:per(gaps,.5),rafP95:per(gaps,.95),drawP50:per(draws,.5),drawP95:per(draws,.95),drawMax:Math.max(...draws),rafMax:Math.max(...gaps),af321Mode,hasGL:AF321.hasGL()});
    }
    requestAnimationFrame(sample);
   });
  },
  setup(team,lane,kind){""")
init=r"""(()=>{
 const c={active:null,records:{},all:{}}, contexts=new WeakMap();let seq=0;
 const add=(dict,k)=>{dict[k]=(dict[k]||0)+1};
 const get=HTMLCanvasElement.prototype.getContext;
 HTMLCanvasElement.prototype.getContext=function(kind,...args){
  const v=get.call(this,kind,...args);
  if(v&&/webgl/.test(kind)&&!contexts.has(v)){
   const dbg=v.getExtension('WEBGL_debug_renderer_info');
   const key=String(++seq); contexts.set(v,key);
   c.records[key]={kind,id:this.id||null,width:this.width,height:this.height,renderer:dbg?v.getParameter(dbg.UNMASKED_RENDERER_WEBGL):v.getParameter(v.RENDERER)};
  }
  return v;
 };
 for(const ctor of [window.WebGLRenderingContext,window.WebGL2RenderingContext].filter(Boolean)){
  for(const k of ['drawArrays','drawElements','texImage2D','texSubImage2D']){
   if(!Object.hasOwn(ctor.prototype,k))continue; const fn=ctor.prototype[k];
   ctor.prototype[k]=function(...args){
    const label=(contexts.get(this)||'unknown')+':'+k; add(c.all,label);if(c.active)add(c.active,label);
    return fn.apply(this,args);
   };
  }
 }
 window.__afBench={
  record(fn){c.active={};return fn().then(v=>({...v,glCalls:c.active,contexts:c.records,glLifetime:c.all})).finally(()=>{c.active=null})},
  atlasSize:{}, starts:{}, draws:0,
  wolf(state,frame,image){const m=this; if(m.active){m.draws++;const w=image.naturalWidth,h=image.naturalHeight;if(!m.atlasSize[state])m.atlasSize[state]=[w,h];m.maxFrame=Math.max(m.maxFrame,frame);}}
 };
 const prim={active:false,rows:{}};window.__afPrimitive=prim;
 // Forward the original primitive and exact argues; only observe the main battle context.
 const ip=CanvasRenderingContext2D.prototype;
 for(const k of ['drawImage','fillRect','strokeRect','fill','stroke','putImageData']){
  const native=ip[k];ip[k]=function(...args){
    if(prim.active&&this.canvas.id==='game'){
     const i=args[0];
     const type=k==='drawImage'?(i?.constructor?.name||'?')+':'+(i.naturalWidth||i.width)+'×'+(i.naturalHeight||i.height):'paint';
     const f=String(this.filter||'none'), blur=this.shadowBlur;
     const key=[k,type,f,blur].join('|');
     prim.rows[key]=(prim.rows[key]||0)+1;
    }
    return native.apply(this,args);
  };
 }
})(); localStorage.setItem('afpFtueOffV1','1');
"""
out=Path(sys.argv[5]);out.parent.mkdir(parents=True,exist_ok=True)
chromium=sys.argv[6]
report={'finished':False,'runs':[]}
def save():
 out.write_text(json.dumps(report,indent=2)+'\n')
from collections import Counter
src=Path(sys.argv[1]).read_bytes();assert hashlib.sha256(src).hexdigest()==sys.argv[2]
marker=b'})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">'
assert src.count(marker)==1
doc=src.replace(marker,fixture+marker)
class Server(BaseHTTPRequestHandler):
 def log_message(self,*a):pass
 def do_GET(self):
  self.send_response(200);self.send_header('Content-Type','text/html;charset=utf-8');self.end_headers()
  try:self.wfile.write(doc)
  except BrokenPipeError:pass
srv=ThreadingHTTPServer(('127.0.0.1',0),Server);Thread(target=srv.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{srv.server_port}/'
report['inputSHA']=sys.argv[2]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=chromium,args=['--no-sandbox','--disable-dev-shm-usage'])
 cx=b.new_context(viewport={'width':800,'height':360},is_mobile=True,has_touch=True,device_scale_factor=1)
 browser=b.new_browser_cdp_session()
 cx.route('**/*',lambda r:r.continue_() if r.request.url==url else r.abort());cx.add_init_script(init)
 p=cx.new_page();p.goto(url,wait_until='load',timeout=90000);p.wait_for_function('afp309BootReady===true')
 guest=p.locator('button[data-act=guest]').first;guest.tap();guest.wait_for(state='hidden')
 p.evaluate('qaWolf.start()');p.wait_for_function('qaWolf.ready()',timeout=35000)
 for tag,isMixed in [('pure',False),('mixed',True),('return_pure',False)]:
  p.evaluate('m=>qaWolf.crowd(24,m)',isMixed);p.evaluate('qaWolf.measured(450)')
  row=p.evaluate("""async()=>{ const m=window.__afPrimitive;
    m.active=true; m.rows={};const d=window.qaWolf.diag();
    let r=await qaWolf.measured(750);m.active=false;
    let after=window.qaWolf.diag();
    const h={};for(const [k,v] of Object.entries(after))if(Number.isFinite(v))h[k]=v-(d[k]||0);
    return {raf:r,commands:m.rows,diagnostics:h};
  }""")
  report['runs'].append({'tag':tag,'sample':row});save()
  p.screenshot(path=out.parent/(tag+'.png'))
 b.close()
srv.shutdown()
report['finished']=True;save()
