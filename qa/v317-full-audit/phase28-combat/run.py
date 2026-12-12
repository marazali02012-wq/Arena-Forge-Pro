import argparse, hashlib, json, math, os, time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
from playwright.sync_api import sync_playwright

BASE='d47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b'
MARK=b'})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">'
p=argparse.ArgumentParser()
p.add_argument('source',type=Path)
p.add_argument('out',type=Path)
p.add_argument('--widths',default='740,800')
p.add_argument('--steps',type=int,default=140)
p.add_argument('--boss',action='store_true')
p.add_argument('--natural-after',type=int,choices=(740,800))
a=p.parse_args()
raw=a.source.read_bytes()
assert hashlib.sha256(raw).hexdigest()==BASE and raw.count(MARK)==1
probe=Path(__file__).with_name('probe.js').read_bytes()
doc=raw.replace(MARK,b'\n'+probe+b'\n'+MARK,1)
a.out.mkdir(mode=0o700,parents=True,exist_ok=False)
class H(BaseHTTPRequestHandler):
 def log_message(self,*args): pass
 def do_GET(self):
  if self.path!='/': self.send_error(404);return
  self.send_response(200);self.send_header('Content-Type','text/html; charset=utf-8');self.end_headers()
  try:self.wfile.write(doc)
  except BrokenPipeError:pass
s=ThreadingHTTPServer(('127.0.0.1',0),H)
Thread(target=s.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{s.server_port}/'
def run_setup(b,w):
 c=b.new_context(viewport={'width':w,'height':360},is_mobile=True,has_touch=True)
 c.route('**/*',lambda r:r.continue_() if r.request.url.startswith(url) else r.abort())
 c.add_init_script("localStorage.setItem('afpFtueOffV1','1')")
 pg=c.new_page();errs=[]
 pg.on('pageerror',lambda e:errs.append(str(e)))
 pg.goto(url,wait_until='load',timeout=90000)
 pg.wait_for_function("window.afp309BootReady&&window.qaP28Combat")
 g=pg.locator('button[data-act=guest]').first
 g.tap();g.wait_for(state='hidden')
 return c,pg,errs
def physical(r): return {k:r[k] for k in ('n','t','rng','roster','damage','portal','err','tickErrors')}
def stats(trace):
 old={};out={'frames':len(trace),'events':sum(len(r['damage']) for r in trace),'positions':0,'visible':0,'crosses':0,'suppressed':0,'jumpsOver8px':0,'largestAddedJump':0,'strokeMismatch':0,'peakLiveGlyphs':0,'examples':[]}
 for r in trace:
  end={}
  candidates=[d for d in r['paint'] if d['alpha']>=.5]
  out['peakLiveGlyphs']=max(out['peakLiveGlyphs'],len(candidates))
  for d in candidates:
   out['positions']+=1
   if not d['pos']:
    out['suppressed']+=1
    continue
   out['visible']+=1;out['crosses']+=d['cross'];out['strokeMismatch']+=d['strokes']!=1
   end[d['id']]=d
   if d['id'] in old:
    previous=old[d['id']]
    j=max(0,math.dist(d['pos'],previous['pos'])-math.dist(d['base'],previous['base']))
    out['largestAddedJump']=max(out['largestAddedJump'],j)
    if j>8:
     out['jumpsOver8px']+=1
     if len(out['examples'])<6:out['examples'].append([r['n'],d['id'],d['text'],previous['pos'],d['pos'],round(j,2)])
  old=end
 return out

def controlled(b,w):
 summary={};rows={}
 cases=[('stock',False,False),('repeat',False,False),('extra',True,False),('order-negative',False,True)]
 for name,extra,mut in cases:
  if w==740 and name in ('repeat','order-negative'):continue
  c,pg,errs=run_setup(b,w)
  try:
   pg.evaluate('qaP28Combat.start()')
   pg.wait_for_function('qaP28Combat.ready()',timeout=30000)
   setup=pg.evaluate('([s,m])=>qaP28Combat.setup(s,m)',[4225,mut])
   trace=[]
   for i in range(0,min(3 if mut else a.steps,a.steps),10):
    trace.extend(pg.evaluate('([n,e])=>qaP28Combat.run(n,e)',[min(10,(3 if mut else a.steps)-i),extra]))
    if i in {20,60,100} and name=='stock':
     pg.screenshot(path=str(a.out/f'{w}-dense-{len(trace)}.png'))
   summary[name]={'setup':setup,'errors':errs,'stats':stats(trace),'observedDrawMutations':max((r['orderChanges'] for r in trace),default=0)}
   rows[name]=trace
  finally:c.close()
 for name in ['repeat','extra']:
  if name not in rows:continue
  m,n=rows['stock'],rows[name]
  first=next((i for i,(x,y) in enumerate(zip(m,n)) if physical(x)!=physical(y)),None)
  mismatch=first is not None or len(m)!=len(n)
  summary[name]['mechanicalComparison']={'match':not mismatch,'paired':min(len(m),len(n)),'firstMismatch':first}
  if first is not None:
   x,y=map(physical,(m[first],n[first]));summary[name]['mechanicalComparison']['fields']=[k for k in x if x[k]!=y[k]]
   summary[name]['mechanicalComparison']['firstDetails']={k:[x[k],y[k]] for k in x if x[k]!=y[k]}
 (a.out/f'{w}-dense-traces.json').write_text(json.dumps(rows,ensure_ascii=False,separators=(',',':')))
 return summary
def natural(b,w):
 c,pg,errs=run_setup(b,w)
 try:
  pg.evaluate('qaP28Combat.naturalStart()')
  pg.wait_for_function("qaP28Combat.naturalState().playing",timeout=30000)
  pg.wait_for_function("window.__AFPBattleSceneArtReady===true",timeout=30000)
  goal=time.monotonic()+42
  attempts=[];seen={'boss':False,'near':False}
  while time.monotonic()<goal:
   q=pg.evaluate('qaP28Combat.naturalState()')
   boss=next((r for r in q['info'] if r[0][2]=='enemy'),None)
   if boss and not seen['boss']:
    seen['boss']=True;pg.screenshot(path=str(a.out/f'{w}-boss.png'))
   if not seen['near'] and any(r['dx']<=r['range'] and r['bi']>=0 and r['mi']>=0 for r in q['bossRows']):
    seen['near']=True;pg.screenshot(path=str(a.out/f'{w}-boss-contact.png'))
   if not q['playing'] or q['end'] or (seen['near'] and sum(z['dx']<=z['range'] and z['bi']>=0 and z['mi']>=0 for z in q['bossRows'])>=16 and len(q['damage'])>=6):break
   cards=pg.locator('#battleRoster .battlePick.energy-ready:visible')
   labels=cards.evaluate_all("(cards)=>cards.map(c => c.getAttribute('aria-label')||'')")
   m01=[i for i,label in enumerate(labels) if 'Kılıçlı Asker' in label]
   selection=[cards.nth(i) for i in m01[:1]]
   for card in (selection or ([cards.first] if labels else [])):
    rect=card.bounding_box(timeout=1200)
    if rect:
     lane=(boss[0][3] if boss else 1) if selection else (0 if not boss or boss[0][3]!=0 else 2)
     x=rect['x']+rect['width']/2;y=rect['y']+rect['height']/2
     pg.mouse.move(x,y);pg.mouse.down();pg.mouse.move(w*.41,q['lanes'][lane],steps=9);pg.mouse.up()
     attempts.append([q['t'],lane,bool(selection)])
     break
   pg.wait_for_timeout(360)
  q=pg.evaluate('qaP28Combat.naturalState()')
  pg.screenshot(path=str(a.out/f'{w}-boss-final.png'))
  return {'attempts':attempts,'seen':seen,'state':q,'errors':errs}
 finally:c.close()

with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM','/usr/bin/chromium'),args=['--no-sandbox','--disable-dev-shm-usage','--disable-webgl'])
 results={'sha':BASE,'probe_sha':hashlib.sha256(probe).hexdigest(),'browser':b.version,'rows':{}}
 try:
  for w in map(int,a.widths.split(',')):
   print('start',w,flush=True)
   results['rows'][w]=natural(b,w) if a.boss else controlled(b,w)
   print('finish',w,flush=True)
   (a.out/'result.json').write_text(json.dumps(results,ensure_ascii=False,indent=2))
  if a.natural_after and not a.boss:
   results['natural']={a.natural_after:natural(b,a.natural_after)}
   (a.out/'result.json').write_text(json.dumps(results,ensure_ascii=False,indent=2))
 finally:b.close();s.shutdown()
