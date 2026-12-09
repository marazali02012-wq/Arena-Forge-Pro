from playwright.sync_api import sync_playwright
from pathlib import Path
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from threading import Thread
import os,json,sys,hashlib
src=Path(sys.argv[1]).read_bytes()
out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
class Server(BaseHTTPRequestHandler):
 def log_message(self,*a):pass
 def do_GET(self):
  if self.path!='/':self.send_error(404);return
  self.send_response(200);self.send_header('Content-Type','text/html; charset=utf-8');self.end_headers();self.wfile.write(src)
sv=ThreadingHTTPServer(('127.0.0.1',0),Server);Thread(target=sv.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{sv.server_port}/'
rows={}
GEOM="""(sels)=>{const keys=['width','height','aspectRatio','objectFit','objectPosition','clipPath','transform','opacity','padding','maxWidth','gridTemplateColumns'];const part=e=>{if(!e)return null;const r=e.getBoundingClientRect(),s=getComputedStyle(e);const shape={x:r.x,y:r.y,w:r.width,h:r.height};return {cls:e.className,shape,style:Object.fromEntries(keys.map(k=>[k,s[k]])),tag:e.tagName,alt:e.getAttribute('alt'),src:e.tagName==='IMG'?{w:e.naturalWidth,h:e.naturalHeight}:undefined,text:(e.innerText||'').slice(0,160)}};return Object.fromEntries(sels.map(s=>[s,part(document.querySelector(s))]));}"""
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROMIUM'],args=['--no-sandbox','--disable-dev-shm-usage'])
 for w in (740,800):
  cx=b.new_context(viewport=dict(width=w,height=360),has_touch=True,is_mobile=True,device_scale_factor=1)
  cx.route('**/*',lambda r:r.continue_() if r.request.url.startswith(url) or r.request.url.startswith('data:') else r.abort())
  cx.add_init_script("localStorage.setItem('afpFtueOffV1','1')")
  p=cx.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  p.goto(url,wait_until='load',timeout=90000);p.wait_for_function('window.afp309BootReady===true',timeout=30000)
  g=p.locator('button[data-act=guest]').first;g.tap();g.wait_for(state='hidden')
  p.get_by_role('button',name='Desteler').first.tap()
  slot=p.locator('#battlePrepOverlay .hmdDeckSlot.filled').first;slot.wait_for(state='visible')
  p.wait_for_timeout(680)
  slots=p.locator('#battlePrepOverlay .hmdDeckSlot.filled')
  actuals=slots.evaluate_all('es=>es.map(e=>({name:e.querySelector("strong")?.textContent,slot:e.getAttribute("data-slot"),art:e.querySelector("img")?.outerHTML?.replace(/src="[^"]+"/g,"").slice(0,500)}))')
  sel=['#hmdDeckSlots','#battlePrepOverlay .hmdDeckSlot.filled','#battlePrepOverlay .hmdDeckSlot.filled .af-minion-art','#battlePrepOverlay .hmdDeckSlot.filled img','#battlePrepOverlay .hmdDeckSlot.filled strong','#battlePrepOverlay .hmdPoolCard','#battlePrepOverlay .hmdPoolCard img']
  g0=p.evaluate(GEOM,sel+['.hmdDeckShell','#hmdCommanderRail','#hmdCommanderName','#hmdStartBattle','#hmdChangeCommander'])
  existing=p.locator('#battlePrepOverlay .hmdSpellRail .hmdSpellTile:visible');assert existing.count()==2
  fit=slots.evaluate_all('''es=>es.map(e=>{const b=e.getBoundingClientRect(),test=document.elementFromPoint((b.left+b.right)/2,(b.top+b.bottom)/2);return e.contains(test)&&b.left>=0&&b.top>=0&&b.right<=innerWidth&&b.bottom<=innerHeight;})''')
  assert len(fit)==12 and all(fit),fit
  assert p.locator('#hmdStartBattle').evaluate('e=>{const b=e.getBoundingClientRect();return e.contains(document.elementFromPoint((b.left+b.right)/2,(b.top+b.bottom)/2));}')
  assert all(p.locator('#hmdCommanderName').evaluate('e=>[e.scrollWidth,e.clientWidth]')[0]<=p.locator('#hmdCommanderName').evaluate('e=>e.clientWidth') for _ in [0])
  p.screenshot(path=out/f'{w}-DESTE.png')
  slot.tap();detail=p.locator('#hmdHeroDetailOverlay.open');detail.wait_for(state='visible')
  btn=detail.locator('#afp93Upgrade');btn.wait_for(state='visible')
  p.wait_for_timeout(220)
  g1=p.evaluate(GEOM,['#hmdHeroDetailOverlay.open','#hmdHeroDetailOverlay .afp93-detail-portrait','#hmdHeroDetailOverlay .afp93-artbox','#hmdHeroDetailOverlay .afp93-artbox img','#hmdHeroDetailOverlay .afp93-upgrade','#afp93Upgrade'])
  p.screenshot(path=out/f'{w}-DETAY.png')
  typ=detail.get_attribute('data-hero-type')
  detail.locator('.hmdHeroDetailClose').tap();detail.wait_for(state='hidden')
  slots.last.tap();detail.wait_for(state='visible')
  assert detail.get_attribute('data-hero-type')!=typ
  assert detail.locator('#afp93Upgrade').is_visible()
  detail.locator('.hmdHeroDetailClose').tap();detail.wait_for(state='hidden')
  assert slots.count()==12 and not errors
  rows[w]={'deck':g0,'detail':g1,'card':typ,'slots':actuals,'issues':errors}
  (out/'checks.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2))
  cx.close()
 b.close()
print(hashlib.sha256(src).hexdigest(),list(rows),flush=True)
