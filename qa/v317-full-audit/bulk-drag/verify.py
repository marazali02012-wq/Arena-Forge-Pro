"""Local Chromium touch input in offline Arena. No simulated energy, cards, or spawns."""
import os, sys, json, hashlib
from pathlib import Path
from threading import Thread
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from playwright.sync_api import sync_playwright
raw=Path(sys.argv[1]).read_bytes();sha=hashlib.sha256(raw).hexdigest()
assert sha=='062050b4000508e7c4c70ec2810befee77bd2f858d78136fafa43d203092700a'
marker=b'})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">'
assert raw.count(marker)==1
raw=raw.replace(marker,b"""
window.__qaH07=(()=>{
 const paid=[];const apply=af330ApplyAllyPlay;
 af330ApplyAllyPlay=function(...args){
   const before=gold,hand=battleHandSlots.slice(),ret=apply.apply(this,args);
   paid.push({before,after:gold,hand,handAfter:battleHandSlots.slice(),args:JSON.parse(JSON.stringify(args)),ok:!!ret});return ret;
 };
 return {
 start(){window.__afVsPass=true;window.__AFPQueueFallbackBypass=true;try{startGame('arena');}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false;}},
 snap(){return {gold,hand:battleHandSlots.map(id=>[id,battleCardMap[id]?.type]),ally:units.filter(x=>x.team==='ally').map(x=>[x.uid,x.lane,x.heroType]),paid:paid.slice(),
    drag:afBattleDragState?{preview:afBattleDragState.preview,result:afBattleDragState.result}:null,
    point:[W*.36,laneY(1,W*.36)],time:elapsed};}
 };
})();
"""+marker)
class S(BaseHTTPRequestHandler):
 def log_message(self,*a):pass
 def do_GET(self):
  self.send_response(200);self.send_header('Content-Type','text/html; charset=utf-8');self.end_headers()
  try:self.wfile.write(raw)
  except BrokenPipeError:pass
s=ThreadingHTTPServer(('127.0.0.1',0),S);Thread(target=s.serve_forever,daemon=True).start()
uri=f'http://127.0.0.1:{s.server_port}/'
out=Path('proof');out.mkdir(exist_ok=True)
results=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROMIUM'],args=['--no-sandbox','--disable-dev-shm-usage'])
 for w in [740,800]:
  c=b.new_context(viewport={'width':w,'height':360},has_touch=True,is_mobile=True)
  c.route('**/*',lambda a:a.continue_() if a.request.url.startswith(uri) else a.abort())
  c.add_init_script("localStorage.setItem('afpFtueOffV1','1')")
  p=c.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  p.goto(uri,wait_until='load',timeout=90000);p.wait_for_function('window.afp309BootReady===true&&window.__qaH07')
  g=p.locator('button[data-act=guest]').first;g.tap();g.wait_for(state='hidden')
  p.evaluate('__qaH07.start()')
  p.wait_for_function('window.__AFPBattleSceneArtReady&&document.querySelector("#battleRoster .battlePick.energy-ready")',timeout=45000)
  cdp=c.new_cdp_session(p)
  def touch(k,xy=None):
   cdp.send('Input.dispatchTouchEvent',{'type':k,'touchPoints':[] if xy is None else [{'x':xy[0],'y':xy[1],'id':1}]})
  def state():return p.evaluate('__qaH07.snap()')
  def drag(card,dest,label,end='touchEnd'):
   card.wait_for(state='visible');r=card.bounding_box();assert r
   at=[r['x']+r['width']/2,r['y']+r['height']/2];pre=state()
   card_meta=card.evaluate("""c=>[c.dataset.battleCardId||c.dataset.cardId||c.getAttribute('data-card-id'),c.dataset.heroType,+c.querySelector('.battleEnergyCost').textContent]""")
   touch('touchStart',at)
   for i in range(1,5):touch('touchMove',[at[j]+(dest[j]-at[j])*i/4 for j in (0,1)])
   p.wait_for_timeout(180)
   during=state()
   p.screenshot(path=out/f'{w}-{label}.png')
   touch(end);p.wait_for_timeout(90);post=state()
   return dict(before=pre,during=during,after=post,card=card_meta)
  ready=p.locator('#battleRoster .battlePick.energy-ready:visible').first
  invalid=drag(ready,[w*.4,14],'wrong-area')
  cancelled=drag(ready,state()['point'],'cancel','touchCancel')
  expensive=p.locator('#battleRoster .battlePick:not(.energy-ready):visible').first
  no_energy=drag(expensive,state()['point'],'no-energy')
  valid=drag(ready,state()['point'],'valid')
  row=dict(width=w,errors=errors,wrong=invalid,cancel=cancelled,expensive=no_energy,valid=valid)
  (out/f'{w}.json').write_text(json.dumps(row,ensure_ascii=False,indent=2))
  assert not errors,errors
  for q in [invalid,cancelled,no_energy]:
   assert q['during']['drag']['preview'] and q['after']['drag'] is None,q
   assert q['after']['paid']==q['before']['paid'] and q['after']['hand']==q['before']['hand'] and q['after']['ally']==q['before']['ally'],q
  assert not invalid['during']['drag']['result']['fieldValid'],invalid
  assert no_energy['during']['drag']['result']['code']=='energy',no_energy
  assert valid['during']['drag']['result']['valid'] and valid['after']['drag'] is None,valid
  tx=valid['after']['paid'][len(valid['before']['paid']):]
  assert len(tx)==1 and tx[0]['ok'] and tx[0]['before']-tx[0]['after']==valid['card'][2],tx
  assert valid['after']['hand']!=valid['before']['hand'] and len(valid['after']['ally'])>len(valid['before']['ally']),valid
  results.append(dict(width=w,accepted=tx,invalid_codes=[invalid['during']['drag']['result']['code'],no_energy['during']['drag']['result']['code']]))
  print(w,'PASS',flush=True)
  c.close()
 b.close()
(out/'result.json').write_text(json.dumps(dict(sha256=sha,results=results),ensure_ascii=False,indent=2))
