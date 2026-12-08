from pathlib import Path
from http.server import SimpleHTTPRequestHandler,ThreadingHTTPServer
from threading import Thread
import json,os,sys
from playwright.sync_api import sync_playwright
from PIL import Image, ImageChops
class Server(SimpleHTTPRequestHandler):
 def log_message(self,*a): pass
server=ThreadingHTTPServer(('127.0.0.1',0),Server)
Thread(target=server.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{server.server_port}/'
out=Path('evidence');out.mkdir(exist_ok=True)
import shutil
if not Path('before.html').exists(): shutil.copyfile('../v317-android-ftue/victory-fallback.html','before.html')
checks={}
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROMIUM'],args=['--no-sandbox','--disable-dev-shm-usage'])
 for w in (740,800):
  boxes={}
  for name in ('before','candidate'):
   ctx=b.new_context(viewport={'width':w,'height':360},reduced_motion='no-preference')
   ctx.route('**/*',lambda r:r.continue_() if r.request.url.startswith(base) or r.request.url.startswith('data:') else r.abort())
   ctx.add_init_script("localStorage.setItem('afpFtueOffV1','1')")
   p=ctx.new_page();errs=[];p.on('pageerror',lambda e:errs.append(str(e)))
   p.goto(base+name+'.html',wait_until='load',timeout=90000)
   p.wait_for_function('window.afp309BootReady===true',timeout=30000)
   guest=p.locator('button[data-act=guest]').first; guest.click(); guest.wait_for(state='hidden')
   p.wait_for_function('window.AFPHomeV207?.state().visible')
   p.wait_for_timeout(700)
   root=p.evaluate_handle('AFPHomeV207.root')
   sel='[data-home-action="packs"]'
   boxes[name]=root.evaluate('r=>[...r.querySelectorAll("button")].filter(x=>x.getClientRects().length).map(x=>[x.dataset.homeAction||x.getAttribute("aria-label"),...["x","y","width","height"].map(k=>x.getBoundingClientRect()[k])])')
   assert len(boxes[name])>=20
   p.screenshot(path=out/f'{w}-{name}.png')
   if name=='before': ctx.close();continue
   assert boxes['before']==boxes[name]
   fx=lambda q:p.evaluate(q)
   assert root.evaluate('r=>getComputedStyle(r.querySelector(".afp-home-lights")).pointerEvents')=='none'
   assert not root.evaluate('r=>r.querySelector(".profile").hasAttribute("data-afp-level-up")')
   assert not root.evaluate('(r,s)=>r.querySelector(s).hasAttribute("data-afp-chest-ready")',sel)
   # Controlled test: actual game refresh with one locally staged profile transition; nothing saved.
   profile='__AFP171Bridge.getProfile()'
   fx('()=>{const b=__AFP171Bridge,p=b.getProfile(); b.getProfile=()=>p}')
   fx(f'()=>{{const a={profile};a.level++;a.xp=60;a.battleChests=[{{type:"battle",startedAt:1,readyAt:1}}];AFPHomeV207.refresh()}}')
   assert root.evaluate('r=>r.querySelector(".profile").hasAttribute("data-afp-level-up")')
   assert root.evaluate('(r,s)=>r.querySelector(s).hasAttribute("data-afp-chest-ready")',sel)
   p.screenshot(path=out/f'{w}-growth-ready.png')
   p.wait_for_timeout(1100)
   fx('()=>AFPHomeV207.refresh()')
   assert not root.evaluate('r=>r.querySelector(".profile").hasAttribute("data-afp-level-up")')
   fx(f'()=>{{{profile}.battleChests[0].readyAt=Date.now()+86400000;AFPHomeV207.refresh()}}')
   assert not root.evaluate('(r,s)=>r.querySelector(s).hasAttribute("data-afp-chest-ready")',sel)
   p.get_by_role('button',name='Geliştirme',exact=True).first.click()
   p.wait_for_function('AFPHomeV207.state().dialog && AFPHomeV207.root.querySelector(".frame").hasAttribute("data-afp-pause")')
   p.keyboard.press('Escape')
   p.wait_for_function('!AFPHomeV207.state().dialog && !AFPHomeV207.root.querySelector(".frame").hasAttribute("data-afp-pause")')
   p.emulate_media(reduced_motion='reduce')
   assert root.evaluate('r=>r.querySelector(".crystal").getAnimations().length')==0
   p.emulate_media(reduced_motion='no-preference')
   if w==800:
    for n in range(72):
     if n==38:
      fx(f'()=>{{const a={profile};a.level++;a.xp=85;a.battleChests[0].readyAt=1;AFPHomeV207.refresh()}}')
     p.evaluate('(n)=>[...AFPHomeV207.root.querySelector(".afp-home-lights").querySelectorAll("i")].forEach(e=>e.getAnimations().forEach(a=>{a.pause();a.currentTime=n*90}))',n)
     p.screenshot(path=out/f'video-{n:03d}.png')
   p.get_by_role('button',name='Desteler').first.click()
   p.wait_for_function('!AFPHomeV207.state().visible')
   assert not errs,errs
   checks[w]={'buttons_unchanged':len(boxes[name]),'level_flash_one_shot':True,'chest_ready_only':True,'reduce_motion':True,'dialog_pause_and_resume':True,'decks_open_original_route':True}
   ctx.close()
   a,b0=(Image.open(out/f'{w}-{f}.png').convert('RGB') for f in ('before','candidate'))
   diff=ImageChops.difference(a,b0); assert diff.crop((200,45,680,188)).getbbox()
   checks[w]['castle_visual_diff_bounds']=list(diff.crop((0,45,w,190)).getbbox())
 b.close()
(out/'checks.json').write_text(json.dumps(checks,indent=2))
print(json.dumps(checks))
