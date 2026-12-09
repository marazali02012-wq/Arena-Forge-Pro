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
  if g.count():g.tap()
  p.wait_for_function('window.AFPHomeV207.state().visible',timeout=23000)
  p.evaluate("AFXHub.openTab('road')")
  p.locator('#afxRoad').wait_for(state='visible')
  get=lambda: p.evaluate("()=>({credits:window.profile.credits,shards:{...window.profile.shards},base:[...window.profile.trophyRewardsClaimed],parts:[...window.profile.trophyHeroRewardsClaimed]})")
  target,key=(25,'b25') if width==740 else (250,'b250')
  p.evaluate("x=>{window.profile.trophies=x;AFXHub.openTab('shop');AFXHub.openTab('road');AFXHub.sync()}",target)
  p.wait_for_function("([k])=>__qaRoadState().nodes.some(n=>n.key===k&&n.st==='ready')",arg=[key])
  before=get();card=lambda: p.locator(f'#afxRoad [data-afx-rd="{key}"]').first
  modal=p.locator('#afxRoadInfo')
  card().tap()
  modal.locator('[data-afx-rdx=claim]').tap()
  value=get()
  receipt=modal.locator('.af317-road-receipt');receipt.wait_for(state='visible')
  txt=receipt.inner_text()
  deltas={k:value['shards'].get(k,0)-before['shards'].get(k,0) for k in value['shards'] if value['shards'].get(k,0)!=before['shards'].get(k,0)}
  expected={'afn_kehribar_sovalye':3};
  if width==800:expected['af37_golge_avcisi']=3
  assert deltas==expected,(width,deltas)
  dcr=value['credits']-before['credits'];assert dcr==(75 if width==740 else 325)
  p.wait_for_timeout(300)
  p.screenshot(path=out/f'{width}-reward.png')
  if need:
   assert receipt.locator('.af317-shard-token').count()==(1 if width==740 else 0)
   assert receipt.locator('.af317-reward-totals .af317-reward-line').count()==(2 if width==740 else 3)
   assert f'+{dcr} KREDİ' in txt and 'KEHRİBAR ŞÖVALYE' in txt
   if width==800:assert 'GÖLGE AVCI' in txt
   assert receipt.evaluate("e=>e.getBoundingClientRect().bottom<=e.parentNode.querySelector('.afx-winActs').getBoundingClientRect().top")
  assert not modal.locator('[data-afx-rdx=claim]').count()
  modal.locator('[data-afx-rdx=close]').tap();card().tap()
  assert not receipt.count()
  assert get()==value
  p.reload(wait_until='load');p.wait_for_function('window.afp309BootReady&&window.__qaRoadState')
  reloaded=get()
  assert reloaded['credits']==value['credits'] and reloaded['base']==value['base'] and reloaded['parts']==value['parts'] and all(reloaded['shards'].get(k)==value['shards'][k] for k in expected),(value,reloaded)
  assert not errors,errors
  rows.append(dict(width=width,target=target,credits=dcr,shards=deltas,base=value['base'],parts=value['parts'],text=txt,errors=errors))
  (out/'SONUC.json').write_text(json.dumps({'sha256':hashlib.sha256(src).hexdigest(),'runs':rows},ensure_ascii=False,indent=2)+'\n')
  print(width,'credits',dcr,'shards',deltas,flush=True)
  c.close()
 b.close()
