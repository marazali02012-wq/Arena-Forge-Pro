import os,sys,json,hashlib,re
from pathlib import Path
from threading import Thread
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from playwright.sync_api import sync_playwright
D=Path(__file__).parent
src=Path(sys.argv[1]).read_bytes();out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
need=os.environ.get('EXPECT_STYLE','1')!='0'
anchor=b" window.AFXHub={version:VER,state:"
assert src.count(anchor)==1
doc=src.replace(anchor,b""" window.__qaRoadState=()=>{const d=rdData();return {cups:d.cups,nodes:d.nodes.map(n=>({key:n.key,cups:n.cups,st:n.st,char:n.char||null,title:n.title,hasArt:!!n.art})),owned:[...d.owned],credits:P().credits};};
"""+anchor)
class S(BaseHTTPRequestHandler):
 def log_message(self,*a):pass
 def do_GET(self):
  self.send_response(200);self.send_header('Content-Type','text/html;charset=utf-8');self.end_headers()
  try:self.wfile.write(doc)
  except BrokenPipeError:pass
s=ThreadingHTTPServer(('127.0.0.1',0),S);Thread(target=s.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{s.server_port}/'
rows=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROMIUM'],args=['--no-sandbox','--disable-dev-shm-usage'])
 for width in [740,800]:
  c=b.new_context(viewport={'width':width,'height':360},has_touch=True,is_mobile=True,reduced_motion='reduce' if width==800 else 'no-preference')
  c.route('**/*',lambda q:q.continue_() if q.request.url.startswith(url) or q.request.url.startswith('data:') else q.abort())
  c.add_init_script("localStorage.setItem('afpFtueOffV1','1')")
  p=c.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  p.goto(url,wait_until='load',timeout=90000)
  p.wait_for_function('window.afp309BootReady && window.__qaRoadState && window.AFXHub')
  g=p.locator('button[data-act=guest]:visible').first
  if g.count():
   g.tap();g.wait_for(state="hidden")
  p.wait_for_function('window.AFPHomeV207.state().visible',timeout=23000)
  p.evaluate("AFXHub.openTab('shop')")
  p.locator('#af171Shop').wait_for(state='visible')
  p.wait_for_function("document.elementFromPoint(innerWidth*0.45,innerHeight*0.5)?.closest('#af171Shop')!==null")
  count=lambda: p.locator('#af171Shop .af282-offer').count()
  read=lambda: p.locator('#af171Shop .af282-offer button').evaluate_all("xs=>xs.map(b=>({action:b.dataset.act,label:b.innerText,disabled:b.getAttribute('aria-disabled')}))")
  account=lambda:p.evaluate("()=>({credits:window.profile.credits,owned:Object.keys(window.profile.cosmeticsOwned||{}).length,trophies:window.profile.trophies})")
  base=account()
  offers=count()
  p.wait_for_timeout(220)
  p.screenshot(path=out/f'{width}-featured.png')
  if need:
   assert offers==0,('Daily offers are still on Featured',width,offers)
   assert p.locator('#af171Shop .af173-hero .af4-item').count()==1
   tab=p.locator('#af171Tab-daily')
   tab.tap();p.locator('#af171Shop[data-category=daily]').wait_for(state='visible')
   entries=read();assert len(entries)==3,entries
   assert p.locator('#af171ShopPanel').get_attribute('aria-labelledby')=='af171Tab-daily'
   assert tab.get_attribute('aria-selected')=='true'
   assert p.locator('.af282-daily header small').inner_text().startswith('Yenilenme')
   assert not p.locator('.af171-galleryNav:visible').count()
   p.wait_for_timeout(220)
   p.screenshot(path=out/f'{width}-daily.png')
   tabs=p.locator('#af171Shop [role=tab]')
   assert len(tabs.all())==6
   metrics=[]
   for k in ['cosmetics','relics','eventshop','play','featured','daily']:
    t=p.locator('#af171Tab-'+k);t.tap()
    p.locator('#af171Shop[data-category='+k+']').wait_for(state='visible')
    m=t.evaluate("b=>{const r=b.getBoundingClientRect(),n=b.closest('nav');return [r.height,n.scrollHeight,n.clientHeight]}")
    assert m[0]>=34 and m[1]<=m[2]+2,m
    assert (k=='daily')==bool(count())
    metrics.append([k,m])
   assert account()==base
  else:
   assert offers==3
   assert not p.locator('#af171Tab-daily').count()
   entries=read();metrics=[]
  rows.append(dict(width=width,entries=entries,featured_offers=offers,tabs=metrics,billing=p.evaluate('AFPPlayBillingV175.enabled'),errors=errors))
  assert not rows[-1]['billing'] and not errors,rows[-1]
  (out/'SONUC.json').write_text(json.dumps({'sha256':hashlib.sha256(src).hexdigest(),'runs':rows},ensure_ascii=False,indent=2)+'\n')
  print(width,offers,len(entries),'PASS',flush=True);c.close()
 b.close()
