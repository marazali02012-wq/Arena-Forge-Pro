#!/usr/bin/env python3
"""Exact V320 boot trace. Save allowlisted event metadata only, never trace args/assets."""
from pathlib import Path
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright
import base64,hashlib,json,os,sys
src,out=map(Path,sys.argv[1:3]); data=src.read_bytes()
sha=hashlib.sha256(data).hexdigest()
assert sha=='585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777'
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
groups={
 'html_parse':{'ParseHTML'},
 'script_evaluate':{'EvaluateScript','FunctionCall','EventDispatch','RunMicrotasks','v8.evaluateModule','V8.Execute'},
 'script_compile':{'CompileScript','v8.compile','v8.compileModule','V8.CompileCode','V8.CompileStreamed'},
 'image_decode':{'Decode Image','DecodeImage','ImageDecodeTask','PaintImageDecode','ImageDecoder::Decode','Decode LazyPixelRef'},
 'style_layout':{'UpdateLayoutTree','Layout','RecalculateStyles'},
 'paint_raster':{'Paint','RasterTask','UpdateLayer','CompositeLayers','Commit','Layerize'},
 'main_queue':{'RunTask','ThreadControllerImpl::RunTask','TaskQueueManager::ProcessTaskFromWorkQueue'},
}
wanted=set().union(*groups.values())
# Adjacent ranges merged; nested trace event durations must never double-count.
def union(intervals):
 ends=[]
 for a,b in sorted(intervals):
  if b<=a:continue
  if ends and ends[-1][1]>=a:ends[-1]=(ends[-1][0],max(ends[-1][1],b))
  else:ends.append((a,b))
 return ends
def ms(intervals):return round(sum(b-a for a,b in union(intervals))/1000,3)
def exclusive(groups,priority):
 used=[];result={}
 for name in priority:
  now=groups[name];merged=union([*used,*now])
  result[name]=round(ms(merged)-ms(used),3);used=merged
 return result
def normalize(trace,start,stop,pid,tid):
 results={}; names={}; stacks={}; raw=[]
 for e in trace:
  n=e.get('name','');p=e.get('pid');t=e.get('tid');a=e.get('ts',0)
  if n=='thread_name':
   names[str((p,t))]=str(e.get('args',{}).get('name',''))[:70]
  ph=e.get('ph');key=(p,t)
  if ph not in ('B','E','X'):continue
  if ph=='X' and n not in wanted:continue
  if ph=='B':
   stacks.setdefault(key,[]).append((n,a));continue
  if ph=='E':
   q=stacks.get(key,[])
   if not q:continue
   on,oa=q[-1]
   if n and n!=on:continue
   n,a=q.pop()
   z=e.get('ts',0)
  elif ph=='X':z=a+e.get('dur',0)
  else:continue
  if n not in wanted or z<=start or a>=stop:continue
  if p!=pid and n not in groups['image_decode'] and n not in groups['paint_raster']:continue
  aa,bb=max(start,a),min(stop,z)
  if bb<=aa:continue
  raw.append([n,p,t,round((aa-start)/1000,3),round((bb-aa)/1000,3)])
  results.setdefault((p,t),{}).setdefault(n,[]).append((aa,bb))
 main=results.get((pid,tid),{})
 gr={k:[r for n in names for r in main.get(n,[])] for k,names in groups.items()}
 thread_summaries=[]
 for (p,t),g in sorted(results.items()):
  image={n:{'active_ms':ms(g[n]),'events':len(g[n])} for n in groups['image_decode'] if n in g}
  if image:thread_summaries.append({'pid':p,'tid':t,'name':names.get(str((p,t))),'same_renderer':p==pid,'image':image,'image_union_ms':ms([a for n in groups['image_decode'] for a in g.get(n,[])])})
 return {'duration_ms':round((stop-start)/1000,3),'main_pid':pid,'main_tid':tid,'main_groups_union_ms':{k:ms(v) for k,v in gr.items()},
   'main_categories_exclusive_priority_ms':exclusive(gr,['image_decode','html_parse','script_compile','script_evaluate','style_layout','paint_raster']),
   'main_event_names':{n:{'events':len(v),'active_ms':ms(v)} for n,v in sorted(main.items())},
   'image_decode_threads':thread_summaries,'allowlisted_events':raw}
# Capture B/E nesting faithfully: every complete/end trace event may interleave, names should match.
categories='devtools.timeline,disabled-by-default-devtools.timeline,blink.user_timing,loading,v8,disabled-by-default-v8.compile,toplevel'
with sync_playwright() as pw:
 for width in (740,800):
  b=pw.chromium.launch(executable_path=os.environ['CHROMIUM'],args=['--no-sandbox','--disable-dev-shm-usage'])
  c=b.new_context(viewport={'width':width,'height':360},device_scale_factor=1,is_mobile=True,has_touch=True)
  c.route('**/*',lambda r:r.continue_() if r.request.url.startswith(url) else r.abort())
  p=c.new_page();page_errors=[];p.on('pageerror',lambda e:page_errors.append(str(e)))
  cd=c.new_cdp_session(p);bc=b.new_browser_cdp_session()
  for state in ('fresh','same-process-reload'):
   ended=[];handler=lambda e:ended.append(e)
   bc.on('Tracing.tracingComplete',handler)
   bc.send('Tracing.start',{'categories':categories,'transferMode':'ReturnAsStream','options':'record-until-full'})
   if state=='fresh':p.goto(url,wait_until='commit',timeout=90000)
   else:p.reload(wait_until='commit',timeout=90000)
   p.wait_for_function('window.afp309BootReady===true',timeout=60000)
   nav=p.evaluate("""()=>{performance.mark('afp_qa_boot_observed');const n=performance.getEntriesByType('navigation')[0];
    return {observed:performance.now(),responseStart:n.responseStart,responseEnd:n.responseEnd,domInteractive:n.domInteractive,domContentLoaded:n.domContentLoadedEventEnd,loadEvent:n.loadEventEnd,transferSize:n.transferSize,decodedBodySize:n.decodedBodySize};}""")
   bc.send('Tracing.end')
   for _ in range(200):
    if ended:break
    p.wait_for_timeout(25)
   assert ended and ended[0].get('stream') and not ended[0].get('dataLossOccurred'),ended
   bc.remove_listener('Tracing.tracingComplete',handler)
   h=ended[0]['stream'];parts=[];size=0
   while True:
    r=bc.send('IO.read',{'handle':h,'size':512000})
    part=base64.b64decode(r['data']) if r.get('base64Encoded') else r['data'].encode()
    parts.append(part);size+=len(part)
    assert size<96*1024*1024,size # memory cap; raw trace is not persisted with asset args
    if r.get('eof'):break
   bc.send('IO.close',{'handle':h})
   trace=json.loads(b''.join(parts))['traceEvents']
   stops=[e for e in trace if e.get('name')=='afp_qa_boot_observed']
   assert stops, [e.get('name') for e in trace if 'afp' in str(e.get('name'))][:15]
   stop=stops[-1];t=stop['ts']
   starts=[e for e in trace if e.get('name')=='navigationStart' and e.get('pid')==stop['pid'] and e.get('tid')==stop['tid'] and e.get('ts',0)<t]
   # Same renderer/thread can report iframe or superseded navigation starts.
   # Match only to the target document's actual Performance.timeOrigin.
   origin=round(t-nav['observed']*1000)
   near=min(starts,key=lambda x:abs(x['ts']-origin)) if starts else None
   offset=round((near['ts']-origin)/1000,3) if near else None
   use_marker=near is not None and abs(offset)<5
   start=near['ts'] if use_marker else origin
   assert 0<t-start<120_000_000 and abs((t-start)/1000-nav['observed'])<5,(t,start,nav)
   profile=normalize(trace,start,t,stop['pid'],stop['tid']); del trace,parts
   assert profile['main_groups_union_ms']['html_parse']>0 and profile['main_groups_union_ms']['script_evaluate']>0,profile['main_groups_union_ms']
   result={'source_sha256':sha,'width':width,'state':state,'browser':b.version,'trace_categories':categories,'raw_bytes_read':size,'navigation_start_marker':use_marker,'nearest_trace_navigation_marker_offset_ms':offset,'nav':nav,'profile':profile,'page_errors':list(page_errors)}
   f=out/f'{width}-{state}.json';tmp=f.with_suffix('.tmp')
   tmp.write_text(json.dumps(result,separators=(',',':'))+'\n');tmp.replace(f)
   assert not page_errors,page_errors
   print(width,state,profile['duration_ms'],profile['main_groups_union_ms'],len(profile['allowlisted_events']),profile['image_decode_threads'],flush=True)
  b.close()
srv.shutdown()
