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
  p.evaluate("AFXHub.openTab('shop')")
  p.locator('#af171Shop').wait_for(state='visible')
  shop={}
  for k in ['featured','daily','cosmetics','relics','eventshop','play']:
   p.locator('#af171Tab-'+k).tap()
   card=p.locator('#af171Shop[data-category='+k+']');card.wait_for(state='visible')
   p.wait_for_timeout(140)
   shop[k]=card.evaluate("""e=>{const b=e.querySelector('.af4-shopSectionBody'),r=b.getBoundingClientRect(),t=e.querySelector('[aria-selected=true]'),s=t.getBoundingClientRect();return {left:r.left,right:r.right,top:r.top,bottom:r.bottom,scroll:b.scrollHeight,view:b.clientHeight,clipX:b.scrollWidth>b.clientWidth+3,tabW:s.width,tabH:s.height,offer:e.querySelectorAll('.af282-offer').length,enabled:!!AFPPlayBillingV175.enabled}}""")
   if k in ['featured','cosmetics','play']:p.screenshot(path=out/f'{width}-shop-{k}.png')
   assert not shop[k]['enabled']
  p.evaluate("AFXHub.openTab('road')")
  p.locator('#afxRoad').wait_for(state='visible')
  get=lambda: p.evaluate('__qaRoadState()')
  d=get();chars=[n for n in d['nodes'] if n['char']]
  assert len({n['char'] for n in chars})==len(chars)>0
  assert p.evaluate('ids=>ids.every(id=>__AFP171Bridge.isActiveMinion(id)&&!__AFP171Bridge.isStarterMinion(id)&&!__AFP171Bridge.passMinionLevel(id))',[n['char'] for n in chars])
  p.screenshot(path=out/f'{width}-road.png')
  assert [n['cups'] for n in d['nodes']]==sorted(n['cups'] for n in d['nodes'])
  placements=p.evaluate("""()=>Object.fromEntries([...document.querySelectorAll('#afxRoad .af228-reward[data-afx-rd^=c]')].map(x=>[x.dataset.afxRd,{cups:Number(x.closest('[data-cups]').dataset.cups),art:!!x.querySelector('img[src]')}]))""")
  assert len(placements)==len(chars) and all(placements[n['key']]['cups']==n['cups'] and placements[n['key']]['art'] for n in chars),(len(placements),len(chars))
  lane=p.locator('#afxRoad .afx-rdTrackWrap')
  assert lane.evaluate('n=>n.scrollWidth>n.clientWidth')

  id=next(n for n in chars if n['st']=='locked'); key=id['key']
  card=lambda: p.locator(f'#afxRoad [data-afx-rd="{key}"]').first
  card().tap();modal=p.locator('#afxRoadInfo');modal.wait_for(state='visible')
  assert not modal.locator('[data-afx-rdx=claim]').count()
  assert modal.locator('.afx-ribbon').inner_text()=='KİLİTLİ ÖDÜL'
  modal.locator('[data-afx-rdx=close]').tap()
  p.evaluate("x=>{window.profile.trophies=x;window.__AFP171Bridge.saveTrophyProfile();AFXHub.openTab('shop');AFXHub.openTab('road');AFXHub.sync()}",id['cups'])
  p.wait_for_function("([k])=>__qaRoadState().nodes.some(n=>n.key===k&&n.st==='ready')",arg=[key])
  before=get()
  card().tap(); pre=modal.locator('.afx-rdInfo .afx-rdArt').first
  assert pre.locator('img').count()==1
  pre_src=pre.locator('img').get_attribute('src')
  p.screenshot(path=out/f'{width}-ready.png')
  modal.locator('[data-afx-rdx=claim]').tap();p.wait_for_timeout(100)
  after=get();assert id['char'] not in before['owned'] and id['char'] in after['owned'],(id,before['owned'],after['owned'])
  assert modal.locator('.afx-ribbon').inner_text()=='ÖDÜL KAZANILDI'
  assert not modal.locator('[data-afx-rdx=claim]').count()
  fx=modal.locator('.af317-road-receipt').count()
  receipt=modal.locator('.af317-road-receipt').inner_text() if fx else ''
  motion=modal.locator('.af317-road-receipt').evaluate('(el)=>getComputedStyle(el).animationName') if fx else ''
  if need:
   stage=modal.locator('.af317-claim-stage')
   assert stage.count()==1 and stage.locator('img').count()==1,'No dedicated minion reveal scene'
   art=stage.locator('img').first
   assert art.get_attribute('src')==pre_src
   assert art.evaluate('(el)=>parseFloat(getComputedStyle(el).height)')>=108
   assert stage.locator('img').evaluate('(n)=>n.naturalWidth>0')
   anima=stage.evaluate("(stage)=>stage.getAnimations({subtree:true}).map(x=>x.animationName)")
   if width==740:
    assert 'af317-card-reveal' in anima,anima
    for ms in [80,370,730]:
     stage.evaluate('''(s,t)=>s.getAnimations({subtree:true}).forEach(a=>{a.pause();a.currentTime=t})''',ms)
     p.screenshot(path=out/f'{width}-t{ms}.png')
   else:assert not anima,anima
   assert stage.evaluate("e=>e.getBoundingClientRect().bottom <= document.querySelector('#afxRoadInfo .afx-winActs').getBoundingClientRect().top"),'Visual content overlaps action buttons'
  p.screenshot(path=out/f'{width}-claimed.png')
  modal.locator('[data-afx-rdx=close]').tap()
  card().tap()
  assert not modal.locator('[data-afx-rdx=claim]').count()
  assert get()['credits']==after['credits']
  assert not modal.locator('.af317-claim-stage').count()
  assert not modal.evaluate("e=>e.classList.contains('af317-active-reveal')")
  p.reload(wait_until='load');p.wait_for_function('window.afp309BootReady && window.__qaRoadState')
  persisted=id['char'] in get()['owned'];assert persisted
  rows.append(dict(width=width,errors=errors,shop=shop,minions=len(chars),missing_art=[q['char'] for q in chars if not q['hasArt']],sample=id['char'],threshold=id['cups'],ownership_increments=len(after['owned'])-len(before['owned']),credit_delta=after['credits']-before['credits'],receipt=receipt,receipt_count=fx,motion=motion,persisted=persisted))
  (out/'SONUC.json').write_text(json.dumps({'sha256':hashlib.sha256(src).hexdigest(),'runs':rows},ensure_ascii=False,indent=2)+'\n')
  assert not errors,errors
  if need:
   assert fx==1 and 'KOLEKSİYONA' in receipt,('Missing saved reward confirmation',fx,receipt)
   assert motion=='none',motion
   assert all(q['tabH']>=34 and q['bottom']<=360 and not q['clipX'] for q in shop.values()),shop
  print(width,'shop, road, receipt',fx,flush=True);c.close()
 b.close()
