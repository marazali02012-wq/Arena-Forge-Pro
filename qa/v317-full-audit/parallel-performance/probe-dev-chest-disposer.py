#!/usr/bin/env python3
"""Exact stock plus exact reversible candidate. Isolated occupancy/closure probe; no durable profiles."""
from pathlib import Path
from hashlib import sha256
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright
import os,json,sys,runpy
raw=Path(sys.argv[1]).read_bytes();out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
fn=runpy.run_path(str(Path(__file__).parent/'apply-dev-chest-disposer.py'))
mark=b'function afOpenBattleChest(index){'
fixture=b"""window.qaReveal={show(label){showRewardReveal(label,[{type:'afn_gece_yirticisi',label:'+1 PAR\xc3\x87A'}],'+75 kal\xc4\xb1c\xc4\xb1 kredi');},
daily(){claimDailyReward();},
seed(){const now=trustedNow();profile.lastDailyReward='';profile.battleChests=[{id:'qa-dispose-real',type:'small',earnedAt:now-2e6,startedAt:now-2e6,readyAt:now-10},null,null,null];},
reward(){return {credits:profile.credits,opened:profile.packsOpened||0,remaining:afBattleChestSlots()[0]?.id||null};}};
"""
init="""localStorage.setItem('afpFtueOffV1','1');
(()=>{
 const keys=new WeakMap(),live=new Set(),d=document;let aid=0,added=0,removed=0;
 const A=EventTarget.prototype.addEventListener,R=EventTarget.prototype.removeEventListener;
 EventTarget.prototype.addEventListener=function(t,f,...args){
  if(this===d&&t==='keydown'&&typeof f==='function'&&String(f).includes("e.key==='Escape')close()")){
    if(!keys.has(f))keys.set(f,++aid);live.add(keys.get(f));added++;
  }
  return A.call(this,t,f,...args)
 };
 EventTarget.prototype.removeEventListener=function(t,f,...args){
  if(this===d&&t==='keydown'&&keys.has(f)){if(live.delete(keys.get(f)))removed++;}
  return R.call(this,t,f,...args)
 };
 window.qaRevealListeners=()=>({live:[...live],added,removed});
})();"""
assert raw.count(mark)==1
R={'exact_stock':sha256(raw).hexdigest(),'exact_candidate':sha256(fn['apply'](raw)).hexdigest(),'rows':[]}
def save():(out/'results.json').write_text(json.dumps(R,indent=2)+'\n')
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROMIUM'],args=['--no-sandbox','--disable-dev-shm-usage'])
 for variant,s in [('stock',raw),('candidate',fn['apply'](raw))]:
  doc=s.replace(mark,fixture+mark)
  class Server(BaseHTTPRequestHandler):
   def log_message(self,*a):pass
   def do_GET(self):
    self.send_response(200);self.send_header('Content-Type','text/html;charset=utf-8');self.end_headers()
    try:self.wfile.write(doc)
    except BrokenPipeError:pass
  srv=ThreadingHTTPServer(('127.0.0.1',0),Server);Thread(target=srv.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{srv.server_port}/'
  for w in (740,800):
   cx=b.new_context(viewport={'width':w,'height':360})
   cx.route('**/*',lambda x:x.continue_() if x.request.url==url else x.abort());cx.add_init_script(init)
   p=cx.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.goto(url,wait_until='load',timeout=90000)
   p.wait_for_function('window.afp309BootReady===true')
   g=p.locator('button[data-act=guest]').first;g.click();g.wait_for(state='hidden')
   p.wait_for_function('AFPHomeV207.state().visible')
   p.evaluate('qaReveal.seed()')
   pre=p.evaluate('qaReveal.reward()')
   p.get_by_role('button',name='Sandıklar').first.click()
   ready=p.get_by_role('button',name='SANDIĞI AÇ',exact=True).first;ready.wait_for(state='visible');ready.click()
   modal=p.locator('#chestRevealBackdrop');modal.wait_for(state='visible')
   post=p.evaluate('qaReveal.reward()')
   assert post['credits']==pre['credits']+75 and post['opened']==pre['opened']+1 and post['remaining'] is None
   p.wait_for_function('document.querySelector(".af40-reveal-chest-image")?.complete')
   main=p.evaluate('''()=>{const i=document.querySelector(".af40-reveal-chest-image"),k=i.dataset.afqTier;return [i.naturalWidth,i.naturalHeight,i.src===AFQChestArt(k,true)]}''')
   assert main[0]>0 and main[1]>0 and main[2]
   steps=[p.evaluate('qaRevealListeners()')]
   # Legitimate second route invoked via its original game entry while first modal remains.
   # Offline disposable fixture only: normal pointer is masked by the modal.
   p.evaluate('qaReveal.daily()')
   assert modal.locator('.chestRevealTitle').text_content()=='GÜNLÜK ÖDÜL'
   post_daily=p.evaluate('qaReveal.reward()')
   assert post_daily['credits']==post['credits']+100 and post_daily['opened']==post['opened']
   steps.append(p.evaluate('qaRevealListeners()'))
   for i in range(4):
    p.evaluate('qaReveal.show("BASİT SANDIK AÇILDI")')
    assert modal.count()==1
    steps.append(p.evaluate('qaRevealListeners()'))
   modal.get_by_role('button',name='DEVAM ET',exact=True).click()
   after_button=p.evaluate('qaRevealListeners()')
   assert modal.count()==0
   p.keyboard.press('Escape')
   after_key_drain=p.evaluate('qaRevealListeners()')
   p.evaluate('qaReveal.show("BASİT SANDIK AÇILDI")')
   p.keyboard.press('Escape')
   assert modal.count()==0
   after_escape=p.evaluate('qaRevealListeners()')
   p.evaluate('qaReveal.show("BASİT SANDIK AÇILDI")')
   modal.evaluate('e=>e.click()')
   assert modal.count()==0
   after_backdrop=p.evaluate('qaRevealListeners()')
   remain=p.evaluate('qaReveal.reward()')
   assert remain==post_daily and not errors
   seq=[len(x['live']) for x in steps]
   row={'variant':variant,'width':w,'real_small_reward':{'before':pre,'after':post},'real_daily_reward_offline':post_daily,'openedImageWHAndMatch':main,'listener_history':steps,
        'after_button':after_button,'after_key_drain':after_key_drain,'after_escape':after_escape,'after_backdrop':after_backdrop,'errors':errors}
   R['rows'].append(row);save()
   assert seq==([1,2,3,4,5,6] if variant=='stock' else [1]*6),(variant,w,steps)
   assert len(after_button['live'])==(5 if variant=='stock' else 0)
   assert not any([after_escape['live'],after_backdrop['live']])
   if variant=='candidate':assert not after_key_drain['live']
   cx.close()
  srv.shutdown()
 b.close()
R['complete']=True;save()
