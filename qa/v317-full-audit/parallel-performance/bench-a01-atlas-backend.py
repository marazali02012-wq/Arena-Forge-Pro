#!/usr/bin/env python3
"""Exact input SHA, single Chromium at a time, controlled game draw path."""
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright
import hashlib, json, sys, os
fixture=Path(sys.argv[7]).read_text().encode()
fixture=fixture.replace(b"stop();window.__AF321_FORCE_2D=true;af321Mode='2d';window.AFNewMinions.preload(ID,true);",b"stop();window.AFNewMinions.preload(ID,true);")
fixture=fixture.replace(b"  setup(team,lane,kind){",b"""  crowd(n,mixed=false){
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
})(); localStorage.setItem('afpFtueOffV1','1');
"""
out=Path(sys.argv[5]);out.parent.mkdir(parents=True,exist_ok=True)
chromium=sys.argv[6]
report={'finished':False,'runs':[]}
def save():
 out.write_text(json.dumps(report,indent=2)+'\n')
with sync_playwright() as pw:
 for width in (740,800):
  for label,filename,sha in [('control',sys.argv[1],sys.argv[2]),('candidate',sys.argv[3],sys.argv[4])]:
   src=Path(filename).read_bytes(); assert hashlib.sha256(src).hexdigest()==sha
   marker=b'})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">'
   hook=b"   const size = meta.cell * scale, direction = facing || (team === 'ally' ? 1 : -1);"
   assert src.count(marker)==src.count(hook)==1
   ih=b"   img.onerror = () => { img.failed = true; };"
   assert src.count(ih)==1
   it=b"if(type==='afn_gece_yirticisi'){const m=window.__afBench,t=performance.now();if(state==='walk')m.walkSrc=src;img.addEventListener('load',()=>{m.starts[state]={loadMs:performance.now()-t,width:img.naturalWidth,height:img.naturalHeight,base64Chars:src.length-src.indexOf(',')-1}},{once:true});}"
   doc=src.replace(ih,ih+it).replace(marker,fixture+marker).replace(hook,hook+b"if(type==='afn_gece_yirticisi')window.__afBench.wolf(state,typeof pawFrame==='number' && img.naturalWidth===1920 && state==='walk'?pawFrame:frame,img);")
   class Server(BaseHTTPRequestHandler):
    def log_message(self,*a): pass
    def do_GET(self):
     self.send_response(200);self.send_header('Content-Type','text/html;charset=utf-8');self.end_headers()
     try:self.wfile.write(doc)
     except BrokenPipeError:pass
   srv=ThreadingHTTPServer(('127.0.0.1',0),Server);Thread(target=srv.serve_forever,daemon=True).start()
   url=f'http://127.0.0.1:{srv.server_port}/'
   try:
    # No --use-angle / explicit software opt-in / forced game fallback. Observe actual default renderer.
    b=pw.chromium.launch(executable_path=chromium,args=['--no-sandbox','--disable-dev-shm-usage'])
    cx=b.new_context(viewport={'width':width,'height':360},has_touch=True,is_mobile=True,device_scale_factor=1)
    cdp=b.new_browser_cdp_session(); gpu=cdp.send('SystemInfo.getInfo')['gpu']
    cx.route('**/*',lambda r:r.continue_() if r.request.url==url else r.abort());cx.add_init_script(init)
    p=cx.new_page();errs=[];p.on('pageerror',lambda e:errs.append(str(e)))
    p.goto(url,wait_until='load',timeout=90000);p.wait_for_function('afp309BootReady===true')
    guest=p.locator('button[data-act=guest]').first;guest.tap();guest.wait_for(state='hidden')
    p.evaluate('qaWolf.start()');p.wait_for_function('qaWolf.ready()',timeout=35000)
    p.evaluate('qaWolf.crowd(24)')
    p.evaluate('qaWolf.measured(1000)')
    if os.environ.get('A01_HEAP_ONLY')=='1':
     cdpPage=cx.new_cdp_session(p)
     cdpPage.send('HeapProfiler.enable')
     heap=[]
     for i in range(7):
      p.evaluate('qaWolf.crowd(24)')
      v=p.evaluate('qaWolf.measured(200)')
      cdpPage.send('HeapProfiler.collectGarbage')
      q=cdpPage.send('Runtime.getHeapUsage')
      heap.append({**q,'frames':v['samples']})
     codec=p.evaluate("""async ()=>{
       const src=window.__afBench.walkSrc, raw=atob(src.slice(src.indexOf(',')+1)), bytes=new Uint8Array(raw.length);
       for(let i=0;i<raw.length;i++)bytes[i]=raw.charCodeAt(i);
       const rows=[];
       for(let i=0;i<5;i++){const blob=new Blob([bytes],{type:'image/webp'}),t=performance.now(),b=await createImageBitmap(blob);rows.push({ms:performance.now()-t,width:b.width,height:b.height});b.close();}
       return rows;
     }""")
     report['runs'].append(dict(width=width,label=label,inputSHA=sha,browser=b.version,heap=heap,codecBlobNoBase64=codec,errors=errs));save()
     assert not errs and all(x['frames']>0 for x in heap),(errs,heap)
     continue
    rows=[]
    for _ in range(3):
     rows.append(p.evaluate("""async ()=>{
        const m=window.__afBench;m.active=true;m.draws=0;m.maxFrame=-1;m.atlasSize={};
        try{return {...await m.record(()=>qaWolf.measured(2000)),wolfCanvasDraws:m.draws,wolfFrameMax:m.maxFrame,wolfAtlas:m.atlasSize};}
        finally{m.active=false}
     }"""))
    p.evaluate('qaWolf.crowd(24,true)')
    mixed=p.evaluate('window.__afBench.record(()=>qaWolf.measured(1500))')
    shot=out.parent/f'a01-{label}-{width}.png';p.screenshot(path=shot)
    report['runs'].append(dict(width=width,label=label,inputSHA=sha,instrumentedSHA=hashlib.sha256(doc).hexdigest(),browser=b.version,dims=p.evaluate('qaWolf.dims()'),gpu=gpu['devices'],gfx=gpu['featureStatus'],samples=rows,mixedDefaultDiagnostic=mixed,atlasLoad=p.evaluate('window.__afBench.starts'),errors=errs,screenSHA=hashlib.sha256(shot.read_bytes()).hexdigest()));save()
    assert not errs and all(x['wolfCanvasDraws']>0 and x['samples']>5 and x['wolfAtlas'].get('walk',[0])[0]==(960 if label=='control' else 1920) for x in rows),(errs,rows)
   finally:
    b.close()
    srv.shutdown()
report['finished']=True;save()
