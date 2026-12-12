#!/usr/bin/env python3
"""Exact offline HTML, short browser-only combat entrance / graphics profile probe."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
from playwright.sync_api import sync_playwright
import argparse
import os
import json
from preflight import PHASE28, sha

p=argparse.ArgumentParser(description=__doc__)
p.add_argument("source",type=Path)
p.add_argument("out",type=Path)
p.add_argument("--profiles",nargs="+",default=["740:low","800:auto","740:auto","800:low"])
a=p.parse_args()
assert sha(a.source)==PHASE28
a.out.mkdir(parents=True,exist_ok=True)
data=a.source.read_bytes()

class Host(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path != "/":
            return self.send_error(404)
        self.send_response(200)
        self.send_header("Content-Type","text/html; charset=utf-8")
        self.send_header("Cache-Control","no-store")
        self.send_header("Content-Length",str(len(data)))
        self.end_headers()
        try:
            self.wfile.write(data)
        except (BrokenPipeError,ConnectionResetError):
            pass

GEOM="""sel=>{
 const target=document.querySelector(sel);
 let owner=null;
 for(const ss of document.styleSheets){
   try{for(const v of ss.cssRules)if(v.selectorText===sel&&v.style?.getPropertyValue('inset')==='0px')owner=v.style;}catch(_){}
 }
 if(!target||!owner)throw Error('Echo box/rule missing: '+sel);
 const read=()=>{
  const {x,y,width,height}=target.getBoundingClientRect();
  const corners=[[2,2],[innerWidth-2,2],[2,innerHeight-2],[innerWidth-2,innerHeight-2]];
  return {rect:[x,y,width,height],hits:corners.filter(([a,b])=>target.contains(document.elementFromPoint(a,b))).length};
 };
 const original=owner.cssText;
 try{
   const stock=read();
   owner.removeProperty('inset');
   const legacy=read();
   for(const edge of ['top','right','bottom','left'])owner.setProperty(edge,'0');
   const fallback=read();
   return {stock,legacy,fallback};
 }finally{owner.cssText=original}
}"""

with ThreadingHTTPServer(("127.0.0.1",0),Host) as http, sync_playwright() as pw:
    Thread(target=http.serve_forever,daemon=True).start()
    url=f"http://127.0.0.1:{http.server_port}/"
    b=pw.chromium.launch(executable_path=os.environ.get("CHROMIUM","/usr/bin/chromium"),
                         args=["--no-sandbox","--disable-dev-shm-usage","--use-gl=angle",
                               "--use-angle=swiftshader","--enable-unsafe-swiftshader"])
    r={"exact_html_sha256":PHASE28,"browser":b.version,"rows":[]}
    for sample in a.profiles:
        width,kind=sample.split(":")
        assert kind in ("auto","low")
        row={"width":int(width),"profile":kind,"errors":[]}
        r["rows"].append(row)
        c=b.new_context(viewport={"width":int(width),"height":360},
                        device_scale_factor=1,has_touch=True,is_mobile=True,
                        service_workers="block")
        try:
            c.route("**/*",lambda route: route.continue_() if route.request.url==url else route.abort())
            c.add_init_script("""
              (()=>{let seed=0x54728;
               Math.random=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
               localStorage.setItem('afpFtueOffV1','1');
               Object.defineProperty(navigator,'hardwareConcurrency',{get:()=>8});
               Object.defineProperty(navigator,'deviceMemory',{get:()=>6});
               const counts={gl:0,canvas:0};
               let rafClock=null,lastPaint=null;
               const paints=[];
               window.__qaPerfResetPaint=()=>{paints.length=0; lastPaint=null};
               window.__qaPerfPaints=()=>paints.slice();
               window.__qaPerfCounts=()=>({...counts});
               const raf=window.requestAnimationFrame;
               window.requestAnimationFrame=function(callback){
                 return raf.call(this,function(t){
                   const prev=rafClock; rafClock=t;
                   try{return callback(t)}finally{rafClock=prev}
                 });
               };
               for(const ns of [window.WebGLRenderingContext,window.WebGL2RenderingContext]){
                 for(const key of ['drawArrays','drawElements','drawArraysInstanced','drawElementsInstanced']){
                   const d=ns&&Object.getOwnPropertyDescriptor(ns.prototype,key);
                   if(d&&typeof d.value==='function'){
                     const raw=d.value;
                     Object.defineProperty(ns.prototype,key,{...d,value:function(...a){
                       const ret=raw.apply(this,a); counts.gl++; return ret;
                     }});
                   }
                 }
               }
               const di=CanvasRenderingContext2D.prototype.drawImage;
               CanvasRenderingContext2D.prototype.drawImage=function(...a){
                 const ret=di.apply(this,a); if(this.canvas.id==='game'){
                    counts.canvas++;
                    if(rafClock!==null&&rafClock!==lastPaint){
                      if(paints.length<400) paints.push(rafClock);
                      lastPaint=rafClock;
                    }
                 }
                 return ret;
               };
               if(%s) localStorage.setItem('arenaForgeProSettingsV274', JSON.stringify({quality:'low'}));
              })();
            """ % str(kind=="low").lower())
            tab=c.new_page()
            tab.on("pageerror",lambda e:row["errors"].append(str(e)))
            tab.goto(url,wait_until="commit",timeout=65000)
            tab.wait_for_function("window.afp309BootReady===true",timeout=35000)
            row["boot_ms"]=round(tab.evaluate("performance.now()"),1)
            guest=tab.locator("button[data-act=guest]:visible").first
            guest.click(timeout=10000)
            tab.wait_for_function("window.AFPHomeV207.state().visible",timeout=18000)
            row["hub"]=tab.evaluate("""()=>({render:__af321Diag(),cores:navigator.hardwareConcurrency,
              mem:navigator.deviceMemory,inner:[innerWidth,innerHeight],scroll:[document.documentElement.scrollWidth,document.documentElement.scrollHeight]})""")
            assert row["hub"]["render"]["lowPower"] is (kind=="low")
            tab.evaluate("window.AFPEchoEvent.open()")
            start=tab.locator("#af203Intro [data-echo=start]:visible")
            start.wait_for(state="visible",timeout=7500)
            if kind=="auto":
                row["legacy_intro"]=tab.evaluate(GEOM,"#af203Intro")
            start.click(timeout=7500)
            tab.wait_for_function("window.__AF39.playing()&&window.__AF39.mode()==='echo'", timeout=15000)
            tab.wait_for_function("window.__AFPBattleSceneArtReady===true && window.__AFP295Debug.snap().units.some(u=>u.team==='enemy')",timeout=16000)
            starter=tab.locator("#battleRoster .battlePick.energy-ready:visible").first
            if starter.count():
                rect=starter.bounding_box()
                lane=tab.evaluate("__AFP295Debug.snap().lanes[1]")
                tab.mouse.move(rect["x"]+rect["width"]/2,rect["y"]+rect["height"]/2)
                tab.mouse.down()
                tab.mouse.move(int(width)*.33,lane,steps=7)
                tab.mouse.up()
            row["placed_units"]=tab.evaluate("__AFP295Debug.snap().units.filter(u=>u.team==='ally').length")
            row["sample"]=tab.evaluate("""()=>new Promise(resolve=>{
              const times=[],long=[],start=__qaPerfCounts(); __qaPerfResetPaint(); let last;
              const timer=setTimeout(()=>finish(),4000);
              const obs=new PerformanceObserver(list=>list.getEntries().forEach(x=>long.push(x.duration)));
              obs.observe({entryTypes:['longtask']});
              function finish(){
                 clearTimeout(timer);obs.disconnect();
                 const end=__qaPerfCounts(), stamps=__qaPerfPaints();
                 const cad=stamps.slice(1).map((x,i)=>x-stamps[i]).sort((x,y)=>x-y);
                 const paintQ=(p)=>cad[Math.floor((cad.length-1)*p)]??null;
                 const q=(p)=>times.slice().sort((x,y)=>x-y)[Math.floor((times.length-1)*p)]??null;
                 resolve({n:times.length,p50:q(.5),p95:q(.95),max:q(1),long,calls:{gl:end.gl-start.gl,canvas:end.canvas-start.canvas},drawErrors:window.__afDrawErrors||0,paintRaf:{n:stamps.length,p50:paintQ(.5),p95:paintQ(.95),max:paintQ(1)},
                   render:__af321Diag(), playing:__AF39.playing(), mode:__AF39.mode()});
              }
              function frame(t){
                if(last!==undefined)times.push(t-last);last=t;
                if(times.length<100)requestAnimationFrame(frame);else finish();
              }
              requestAnimationFrame(frame);
            })""")
            tab.screenshot(path=str(a.out/f"{width}-{kind}.png"),timeout=15000)
            if kind=="auto":
                # Presentation-only simulation after the run; not a naturally completed wave.
                tab.evaluate("AFPEchoEvent.waveCleared({wave:1,phase:0,name:'QA',kills:0,waiting:true})")
                row["legacy_choice_ui_fixture"]=tab.evaluate(GEOM,"#af203Choice")
                tab.evaluate("document.querySelector('#af203Choice').hidden=true")
            row["pass"]=len(row["errors"])==0 and row["sample"]["playing"] and row["sample"]["n"]>5 and row["sample"]["drawErrors"]==0 and row["sample"]["calls"]["canvas"]>0
        except Exception as exc:
            row["error"]=str(exc)
            row["pass"]=False
        finally:
            print(json.dumps(row,ensure_ascii=False),flush=True)
            (a.out/"results.json").write_text(json.dumps(r,indent=2,ensure_ascii=False)+"\n")
            c.close()
    b.close()
    http.shutdown()
assert all(x["pass"] for x in r["rows"]),r
