from playwright.sync_api import sync_playwright
from pathlib import Path
from http.server import SimpleHTTPRequestHandler,ThreadingHTTPServer
from threading import Thread
import os,json,hashlib
from PIL import Image,ImageDraw
out=Path('evidence');out.mkdir(exist_ok=True)
a=b'function af326Upgrade(kind)'
t=b"""window.__growthCardQA={
 pick:()=>PREP_HERO_TYPES.find(x=>isUnlocked(x)&&heroLevel(x)===1),
 stage:(x,yes)=>{af132S().pu[x]=5;profile.heroXP[x]=0;profile.credits=yes?250:0;profile.shards[x]=af132ShardReq(x,heroLevel(x));},
 state:x=>{const saved=JSON.parse(localStorage.getItem('arenaForgeProProfileV19')||'{}');return {level:heroLevel(x),credit:profile.credits,shards:profile.shards[x],need:af132ShardReq(x,heroLevel(x)),saved:saved.heroLevels?.[x]};}
};
"""
for fn in ('candidate','before'):
 src=Path('candidate.html' if fn=='candidate' else '../h04-growth-fx/candidate.html').read_bytes()
 assert src.count(a)==1
 Path('fixture-'+fn+'.html').write_bytes(src.replace(a,t+a))
class Server(SimpleHTTPRequestHandler):
 def log_message(self,*args):pass
sv=ThreadingHTTPServer(('127.0.0.1',0),Server);Thread(target=sv.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{sv.server_port}/'
rows={}
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROMIUM'],args=['--no-sandbox','--disable-dev-shm-usage'])
 for w,variant in [(740,'before'),(740,'candidate'),(800,'candidate')]:
  cx=b.new_context(viewport=dict(width=w,height=360))
  cx.route('**/*',lambda r:r.continue_() if r.request.url.startswith(url) or r.request.url.startswith('data:') else r.abort())
  cx.add_init_script("localStorage.setItem('afpFtueOffV1','1')")
  p=cx.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  p.goto(url+'fixture-'+variant+'.html',wait_until='load',timeout=90000)
  p.wait_for_function('window.afp309BootReady===true',timeout=30000)
  g=p.locator('button[data-act=guest]').first;g.click();g.wait_for(state='hidden')
  typ=p.evaluate('__growthCardQA.pick()');assert typ
  p.evaluate('x=>__growthCardQA.stage(x,false)',typ)
  p.get_by_role('button',name='Minyonlar',exact=True).first.click()
  card=p.locator('.afp134-card[data-act="hero:'+typ+'"]');card.click()
  btn=p.locator('[data-act="upgrade:'+typ+'"]');btn.wait_for(state='visible')
  assert btn.is_disabled() or btn.get_attribute('aria-disabled')=='true'
  assert not p.locator('[data-afp-growth-feedback]').count()
  p.evaluate('x=>__growthCardQA.stage(x,true)',typ);card.click()
  assert btn.is_enabled() and btn.get_attribute('aria-disabled')!='true'
  snap=lambda:p.evaluate('x=>__growthCardQA.state(x)',typ)
  pre=snap();btn.click()
  fx=p.locator('.afp134-miUp[data-afp-growth-feedback="minion"]')
  if variant=='candidate':
   # The fifth power stage resets on upgrade; the original button initially disappears.
   fx.wait_for(state='visible',timeout=3000)
   p.locator('.afp134-miUp').scroll_into_view_if_needed()
  else:
   p.wait_for_timeout(250);assert not fx.count()
  p.screenshot(path=out/f'{w}-{variant}.png')
  post=snap();assert post['level']==pre['level']+1 and post['credit']==pre['credit']-50 and post['saved']==post['level'] and pre['shards']-post['shards']==pre['need'],(pre,post)
  if variant=='candidate':fx.wait_for(state='hidden',timeout=3000)
  assert not errors,errors
  rows[f'{w}-{variant}']={'tap':'Minyonlar → kart → Geliştir','no_glow_if_short':True,'one_saved_level':True,'credit_cost':50,'visible_after_success':variant=='candidate','key':typ}
  cx.close()
 b.close()
(out/'checks.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2));print(rows)
