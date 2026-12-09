#!/usr/bin/env python3
"""Four real browser controls through one local V317 PvE engine, not 2v2."""
import hashlib, json, os, subprocess, sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
from playwright.sync_api import sync_playwright
here=Path(__file__).resolve().parent
src,out=map(Path,sys.argv[1:3])
width=int(sys.argv[3]) if len(sys.argv)>3 else 740
raw=src.read_bytes(); sha=hashlib.sha256(raw).hexdigest()
assert sha=='1f422eaca8033a59f7fcd5c8632d0110d4acd091fde3580c7fb80e6aa5353dd2'
marker=b'})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">'
assert raw.count(marker)==1
hook=b"""
window.__h10Probe={
 init:()=>{
 const engine={
 read:()=>({energy:gold,cards:battleCardMap,hand:battleHandSlots,disc:battleDiscardPile,queue:battleDeckQueue,draws:[...af264AllyDraws]}),
 write:s=>{gold=s.energy;battleCardMap=s.cards;battleHandSlots=s.hand;battleDiscardPile=s.disc;battleDeckQueue=s.queue;af264AllyDraws.splice(0,af264AllyDraws.length,...s.draws);},
 send:(c,member)=>{
  const old=new Set(units), cmd=teamCommand(member.team,c);
  const result=member.team==='B'?qaEnemyCard(cmd,battleHandSlots):AFP_LocalMatchAdapter.send(cmd);
  if(!result.ok)return result;
  const fresh=units.filter(u=>!old.has(u)&&u.team===cmd.side&&u.isRoster);
  if(!fresh.length)throw new Error('played without an owned minion');
  fresh.forEach(u=>qaOwner.set(u,member));qaPlayed++;
  return {...result,unit:af330Uid(fresh[0]),spawnedCount:fresh.length};
 }
 };
 const stock=Object.values(battleCardMap),cheap=[...new Map(stock.filter(c=>energyCost(c.type)<=2).map(c=>[c.type,c.id])).values()];
 if(cheap.length<4)throw Error('controlled deck lacks four affordable native types: '+JSON.stringify(stock.map(c=>[c.type,energyCost(c.type)])));
 const decks=makeSeatDecks(stock,cheap.slice(0,4),battleHandSlots);
 window.h10OwnQA=createFourEngineProbe(engine,decks.map(d=>({...engine.read(),...d})));
 return {hand:[...battleHandSlots],card:1,types:decks.map(d=>d.cards[1].type),costs:decks.map(d=>energyCost(d.cards[1].type)),deckSizes:decks.map(d=>Object.keys(d.cards).length),energy:gold};
 },
 hits:()=>qaHits.slice(),
 ready:()=>battleHandSlots.some(cardId=>af330ValidateAllyPlay({cardId,lane:1,x:.39}).ok),
 batch:rows=>{
 const snapshot=()=>({deployed:qaPlayed,native:{ally:matchStats.deployed||0,enemy:matchStats.enemyDeployed||0},units:units.filter(u=>qaOwner.has(u)).map(u=>({id:af330Uid(u),lane:u.lane,x:Math.max(0,Math.min(1,u.x)),owner:qaOwner.get(u),engineSide:u.team,type:u.heroType})),
 seats:[1,2,3,4].map(s=>{const p=window.h10OwnQA.read(s);return {energy:p.energy,hand:p.hand};})});
 const rawSnapshot=snapshot;
 const withLabels=()=>{
  const f=rawSnapshot();
  f.labels=[1,2,3,4].map(seat=>{
   const st=window.h10OwnQA.read(seat);
   return st.hand.map(id=>{
    const type=st.cards[id].type;
    return {id,name:HERO_INFO[type].name,cost:af334CardCost(type,seat%2?'ally':'enemy')};
   });
  });
  return f;
 };
 const before=withLabels();
 return {before,steps:rows.map(row=>{const result=window.h10OwnQA.apply(row);return {result,after:withLabels()}})};
 }
};
"""
orig=(here/'../kolosus-four-engine/four.js').read_bytes()
old=b"engine.send({type:'playCard',side:'ally',cardId,lane,x});"
assert orig.count(old)==1
orig=orig.replace(old,b"engine.send({type:'playCard',side:'ally',cardId,lane,x},{seat,team});")
old=b"clone(initial)"
assert orig.count(old)==1
orig=orig.replace(old,b"clone(initial[s-1])")
old=b"return {...s,hand:"
assert orig.count(old)==1
orig=orig.replace(old,b"return {...s,cards:Object.fromEntries(Object.entries(s.cards).map(([id,c])=>[id,{...c}])),hand:")
doc=raw.replace(marker,orig+(here/'../kolosus-team-engine/team.cjs').read_bytes()+(here/'../kolosus-team-engine/inject.js').read_bytes()+(here/'../kolosus-private-decks/decks.cjs').read_bytes()+hook+marker)
out.mkdir(parents=True,exist_ok=True)
class Handler(BaseHTTPRequestHandler):
 def log_message(self,*_):pass
 def do_GET(self):
  if self.path!='/':self.send_error(404);return
  self.send_response(200);self.send_header('Content-Type','text/html; charset=utf-8');self.end_headers()
  try:self.wfile.write(doc)
  except BrokenPipeError:pass
srv=ThreadingHTTPServer(('127.0.0.1',0),Handler)
Thread(target=srv.serve_forever,daemon=True).start()
errors=[]
try:
 with subprocess.Popen(['node',str(here/'relay.cjs')],cwd=here,stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True) as relay, sync_playwright() as pw:
  def call(op):
   relay.stdin.write(op+'\n');relay.stdin.flush()
   return json.loads(relay.stdout.readline())
  port=json.loads(relay.stdout.readline())['port']
  viewers=[]
  def broadcast(f,revision):
   relay.stdin.write(json.dumps(dict(f,revision=revision))+'\n');relay.stdin.flush()
   assert json.loads(relay.stdout.readline())=={'ok':True,'revision':revision}
   for i,v in enumerate(viewers):
    v.locator(f'body[data-revision="{revision}"][data-units="{len(f["units"])}"]').wait_for()
    private=f['seats'][i]
    assert v.locator('output').text_content()==f"Enerji {private['energy']}  |  El: "+' · '.join(map(str,private['hand']))
    actual=v.locator('#cards button').evaluate_all("bs=>bs.map(b=>({id:+b.dataset.card,text:b.textContent,disabled:b.disabled}))")
    labels=f['labels'][i]
    assert [dict(id=x['id'],text=x['text']) for x in actual]==[dict(id=x['id'],text=f"{x['name']} · {x['cost']}") for x in labels],(actual,labels)
    for got,want in zip(actual,labels):
     if private['energy']<want['cost']:assert got['disabled']
    assert v.locator('#cards').evaluate("el=>el.scrollWidth <= el.clientWidth")
    assert v.locator('strong').inner_text()==f"Koltuk {i+1} · Takım "+('A' if i%2==0 else 'B')
   assert len(set(v.locator('canvas').evaluate('c=>c.toDataURL()') for v in viewers))==1
   if revision==4:
    v=viewers[1];v.evaluate('window.qaDisconnect()')
    v.wait_for_function("document.querySelector('#link').textContent==='Bağlantı kesildi'")
    for j in range(10):
     relay.stdin.write('check\n');relay.stdin.flush()
     if 'qa2' not in json.loads(relay.stdout.readline()):break
     v.wait_for_timeout(50)
    else:raise AssertionError('seat did not disconnect')
    v.reload()
    v.locator('body[data-revision="4"]').wait_for()
    for j,screen in enumerate(viewers,1):screen.screenshot(path=str(out/f'mid{j}.png'))
    assert v.locator('output').text_content()==f"Enerji {f['seats'][1]['energy']}  |  El: "+' · '.join(map(str,f['seats'][1]['hand']))

  try:
   b=pw.chromium.launch(executable_path=os.environ['CHROME'],args=['--no-sandbox','--disable-dev-shm-usage'])
   for i in range(1,5):
    v=b.new_page(viewport={'width':width,'height':360})
    v.on('pageerror',lambda e:errors.append(str(e)))
    v.goto(f'http://127.0.0.1:{port}/qa{i}')
    v.wait_for_function("document.querySelector('#link').textContent==='Bağlı'")
    viewers.append(v)
   p=b.new_page(viewport={'width':width,'height':360})
   p.add_init_script("localStorage.setItem('afpFtueOffV1','1')")
   p.route('**/*',lambda r:r.continue_() if r.request.url.startswith('http://127.0.0.1:') else r.abort())
   p.on('pageerror',lambda e:errors.append(str(e)))
   p.goto(f'http://127.0.0.1:{srv.server_port}/',wait_until='load',timeout=90000)
   p.wait_for_function("window.afp309BootReady===true && typeof window.__AFPStartColossusBotFallback==='function'")
   p.locator('button[data-act=guest]').first.click()
   p.locator('button[data-act=guest]').first.wait_for(state='hidden')
   assert p.evaluate("window.__AFPSStartColossusBattleV36074()")
   p.wait_for_function("window.__AFP171Bridge.isPlaying() && window.__AF39.mode()==='boss' && window.__h10Probe.ready()")
   initial=p.evaluate("window.__h10Probe.init()")
   p.screenshot(path=str(out/'before.png'))
   trace=[]
   first=p.evaluate('window.__h10Probe.batch([]).before')
   broadcast(first,1)
   for seat,lane in enumerate([0,0,2,2],1):
    v=viewers[seat-1]
    v.locator(f'button[data-card="{initial["card"]}"]').click()
    button=v.locator(f'button[data-lane="{lane}"]')
    button.click()
    v.wait_for_function("document.querySelector('#intent').textContent==='Hamle sırada'")
    assert button.is_disabled()
    button.evaluate('b=>b.click()') # second UI attempt on disabled control
    if seat==3:
     v.evaluate('window.qaDisconnect()')
     v.wait_for_function("document.querySelector('#link').textContent==='Bağlantı kesildi'")
     for attempt in range(20):
      if 'qa3' not in call('check'):break
      v.wait_for_timeout(25)
     else:raise AssertionError('pending seat did not disconnect')
     v.reload()
     v.locator('body[data-revision="3"]').wait_for()
     assert button.is_disabled() and v.locator('button[data-card]').first.is_disabled()
    row=call('peek')
    assert row['seat']==seat and row['seq']==1 and row['order']==seat and row['lane']==lane, row
    run=p.evaluate('rows=>window.__h10Probe.batch(rows)',[row,row])
    applied,retry=run['steps']; assert applied['result']['result']['ok'],run
    assert retry['result']['duplicate'] and retry['after']==applied['after'],run
    assert applied['result']['result']['type']==initial['types'][seat-1],run
    assert applied['result']['result']['cost']==initial['costs'][seat-1],run
    expected=initial['energy']-applied['result']['result']['cost']
    for i,st in enumerate(applied['after']['seats'],1):
     assert st['energy']==(expected if i==seat else run['before']['seats'][i-1]['energy']),run
     if i==seat:assert initial['card'] not in st['hand'],run
     else:assert st['hand']==run['before']['seats'][i-1]['hand'],run
    before_ids={e['id'] for e in run['before']['units']}
    fresh={e['id']:e for e in applied['after']['units'] if e['id'] not in before_ids}
    assert applied['result']['result']['unit'] in fresh and all(e['lane']==row['lane'] for e in fresh.values()),run
    direction='ally' if seat%2 else 'enemy'
    assert all(e['owner']=={'seat':seat,'team':('A' if seat%2 else 'B')} and e['engineSide']==direction and e['type']==initial['types'][seat-1] and (e['x']<.5 if seat%2 else e['x']>.5) for e in fresh.values()),fresh
    trace.append(dict(row=row,before=run['before'],after=applied['after'],verdict=applied['result']))
    broadcast(applied['after'],seat+1)
    assert call(json.dumps(dict(op='settle',order=seat,ok=True,code='ok')))
    v.wait_for_function("document.querySelector('#intent').textContent==='Kart oynandı'")
    assert call('peek') is None
   assert call('peek') is None
   assert trace[-1]['after']['deployed']==first['deployed']+4
   p.wait_for_timeout(250)
   p.screenshot(path=str(out/'after.png'))
   assert not errors,errors
   for i,v in enumerate(viewers,1):v.screenshot(path=str(out/f'seat{i}.png'))
   relay.stdin.write('end\n');relay.stdin.flush()
   assert relay.wait(timeout=10)==0
   coverage=dict(width=width,sha256=sha,views=4,sharedFieldRevisions=5,reconnectRevision=4,reconnectWhilePending=True,privateHUD=True,privateNamedCards=True,nativeCostsShown=True,uiPlays=4,cardId=1,seatTypes=initial['types'],seatCosts=initial['costs'],deckSizes=initial['deckSizes'],units=len(trace[-1]['after']['units']),pageErrors=errors)
   (out/'coverage.json').write_text(json.dumps(coverage)+'\n')
   (out/'result.json').write_text(json.dumps(dict(width=width,sha256=sha,initial=initial,trace=trace,pageErrors=errors),ensure_ascii=False,indent=2)+'\n')
   print(width,'PASS',initial,'four private name/cost hands shown, all clicks used real native cards',flush=True)
   b.close()
  finally:relay.stdin.close()
finally:srv.shutdown()
