from pathlib import Path
from http.server import SimpleHTTPRequestHandler,ThreadingHTTPServer
from threading import Thread
import json,os,hashlib
from playwright.sync_api import sync_playwright
out=Path('evidence');out.mkdir(exist_ok=True)
src=Path('candidate.html').read_bytes()
assert hashlib.sha256(src).hexdigest()=='f3b6d7a7895b027bf06eda7926d87082d0c6be9da69fadd15e4b2e7bb6bf2a00'
hook='''window.__growthQA={
 minion:()=>PREP_HERO_TYPES.find(t=>isUnlocked(t)&&heroLevel(t)===1&&af132Pu(t)===0),
 hero:()=>af332P().sel,
 seed:(k,id,ok)=>{
  profile.level=4;profile.credits=ok?999:0;
  if(k==='hero'){const h=af332H(id);h.xp=af332XpNeed(h.lv);h.shards=af332LevelCost(h.lv).shards;}
  if(k==='minion'){const s=af132S(),g=af132Group(id);s.runes[g]=ok?af132PuCost(id):0;}
 },
 open:(k,id)=>{if(k==="minion")window.__growthOpenForge(id);else window.__AF324.go(k==='hero'?'heroes|'+id+'|progress':'world|fort');},
 snap:(id,t)=>{
  const h=af332H(id),f=af326FortLevels(),s=af132S();
  const rec=JSON.parse(localStorage.getItem('arenaForgeProProfileV19')||'{}');
  return {credit:profile.credits,hero:h.lv,minion:af132Pu(t),fort:f.castle,savedHero:rec.af332?.heroes?.[id]?.lv,savedFort:rec.fortress?.castle};
 }
};
'''
anchor=b'function af326Upgrade(kind)'
assert src.count(anchor)==1
forge=b' function af284OpenForge(t){'
assert src.count(forge)==1
Path('fixture.html').write_bytes(src.replace(anchor,hook.encode()+anchor).replace(forge,b' window.__growthOpenForge=af284OpenForge;'+forge))
class Server(SimpleHTTPRequestHandler):
 def log_message(self,*a):pass
srv=ThreadingHTTPServer(('127.0.0.1',0),Server)
Thread(target=srv.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{srv.server_port}/'
r={}
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROMIUM'],args=['--no-sandbox','--disable-dev-shm-usage'])
 for w in (740,800):
  c=b.new_context(viewport=dict(width=w,height=360),reduced_motion='no-preference')
  c.route('**/*',lambda q:q.continue_() if q.request.url.startswith(url) or q.request.url.startswith('data:') else q.abort())
  c.add_init_script("localStorage.setItem('afpFtueOffV1','1')")
  p=c.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  p.goto(url+'fixture.html',wait_until='load',timeout=90000);p.wait_for_function('window.afp309BootReady===true',timeout=30000)
  guest=p.locator('button[data-act=guest]').first;guest.click();guest.wait_for(state='hidden');p.wait_for_timeout(650)
  hero,minion=p.evaluate('()=>[__growthQA.hero(),__growthQA.minion()]')
  assert hero and minion
  snap=lambda:p.evaluate('([h,m])=>__growthQA.snap(h,m)',[hero,minion])
  result={}
  for k,id,q in [('fort','castle','[data-act="fort:castle"]:visible'),('hero',hero,'[data-act="h:level|'+hero+'"]:visible'),('minion',minion,'#af284Forge [data-af284-action="advance"]')]:
   stage=lambda ok:p.evaluate('([k,id,ok])=>{__growthQA.seed(k,id,ok);__growthQA.open(k,id)}',[k,id,ok])
   stage(False)
   btn=p.locator(q).first;btn.wait_for(state='visible')
   assert btn.is_disabled() or btn.get_attribute('aria-disabled')=='true', (k,btn.get_attribute('class'))
   assert p.locator('[data-afp-growth-feedback]').count()==0
   p.screenshot(path=out/f'{w}-{k}-blocked.png')
   if k=='minion':
    p.locator('#af284Forge [data-af284-action="close"]').click();p.locator('#af284Forge').wait_for(state='detached')
   stage(True);btn.wait_for(state='visible')
   assert btn.is_enabled() and btn.get_attribute('aria-disabled')!='true'
   pre=snap()
   btn.click()
   fx=p.locator(f'[data-afp-growth-feedback="{k}"]:visible')
   fx.wait_for(state='visible',timeout=4000)
   p.wait_for_timeout(210);p.screenshot(path=out/f'{w}-{k}-ok.png')
   post=snap()
   assert post[k]==pre[k]+1,(k,pre,post)
   if k=='hero': assert post['savedHero']==post['hero'] and pre['credit']-post['credit']==50
   if k=='fort': assert post['savedFort']==post['fort'] and pre['credit']-post['credit']==100
   if k=='minion': assert pre['credit']==post['credit']
   fx.wait_for(state='hidden',timeout=2200);result[k]={'blocked_no_glow':True,'real_button_increment':1,'credits_spent':pre['credit']-post['credit'],'effect_auto_clears':True}
   if k=='minion':
    p.locator('#af284Forge [data-af284-action="close"]').click();p.locator('#af284Forge').wait_for(state='detached')
  p.evaluate('(id)=>{__growthQA.seed("minion",id,true);__growthQA.open("minion",id);window.AFPV165ProfileError=true}',minion)
  pre=snap()
  p.locator('#af284Forge [data-af284-action="advance"]').click()
  p.get_by_text('Kayıt yapılamadı. Harcama geri alındı.',exact=True).wait_for()
  assert not p.locator('[data-afp-growth-feedback]').count()
  assert snap()['minion']==pre['minion']
  result['save_rejected_minion']={'no_glow':True,'growth_rolled_back':True}
  assert not errors,errors
  r[w]=result;c.close()
 b.close()
(out/'checks.json').write_text(json.dumps(r,indent=2))
print(json.dumps(r))
