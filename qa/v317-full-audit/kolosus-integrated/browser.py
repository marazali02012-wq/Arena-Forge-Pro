#!/usr/bin/env python3
"""Four real browser controls through one local V317 PvE engine, not 2v2."""
import hashlib, json, os, subprocess, sys, tempfile, sqlite3
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
from playwright.sync_api import sync_playwright
here=Path(__file__).resolve().parent
src,out=map(Path,sys.argv[1:3])
width=int(sys.argv[3]) if len(sys.argv)>3 else 740
raw=src.read_bytes(); sha=hashlib.sha256(raw).hexdigest()
assert sha in {'591a4bb8d0caa207abd48b1bb4871dca928bd3b1e6a84d6ac919286e48b94b7b','1f422eaca8033a59f7fcd5c8632d0110d4acd091fde3580c7fb80e6aa5353dd2'}
marker=b'})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">'
assert raw.count(marker)==1
hook=b"""
window.__h10Probe={
 init:()=>{
 const fixedId=Object.keys(battleCardMap).map(Number).find(id=>battleCardMap[id].type==='af37_orman_okcu');
 if(!fixedId)throw new Error('QA opening deck has no forest archer');
 if(!battleHandSlots.includes(fixedId)){
  const index=battleDeckQueue.indexOf(fixedId);
  if(index<0)throw new Error('QA opening deck cannot draw forest archer');
  [battleHandSlots[0],battleDeckQueue[index]]=[battleDeckQueue[index],battleHandSlots[0]];
 }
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
 const base=engine.read(),stock=Object.values(base.cards),plans=[];
 for(let k=0;k<4;k++){
  const cards=Object.fromEntries(stock.map((_,i)=>{const c=stock[(i+k)%12];return [i+1,{...c,id:i+1,slotIndex:i%2}];}));
  const card=Object.values(cards).find(c=>c.type==='af37_orman_okcu').id;
  const others=Object.keys(cards).map(Number).filter(id=>id!==card),roll=others.slice(k).concat(others.slice(0,k));
  plans.push({...base,cards,card,hand:[card,...roll.slice(0,4)],queue:roll.slice(4),disc:[],draws:[]});
 }
 window.h10OwnQA=createFourEngineProbe(engine,plans);
 return {cards:plans.map(d=>d.card),hands:plans.map(d=>d.hand),energy:gold};
 },
 bossHits:()=>qaBossHits.slice(),testHeal:()=>{const before=qaNeutralBoss.hp;af327HealUnit(qaNeutralBoss,20,null,true);return qaNeutralBoss.hp-before;},tally:()=>qaAttribution.read(),unowned:()=>qaUnowned.slice(),burns:()=>qaSourceBurn.slice(),heals:()=>qaBossHeals.slice(),slamHits:()=>qaSlamHits.slice(),info:()=>({elapsed,playing,boss:qaNeutralBoss&&[qaNeutralBoss.hp,qaNeutralBoss._afpBossNextAbilityAt,qaNeutralBoss.attackPulse],units:units.filter(u=>qaOwner.has(u)).map(u=>[qaOwner.get(u),u.hp,u.x])}),boss:()=>qaNeutralBoss?{hp:qaNeutralBoss.hp,maxHp:qaNeutralBoss.maxHp}:null,
 ready:()=>battleHandSlots.some(cardId=>af330ValidateAllyPlay({cardId,lane:1,x:.39}).ok),
 batch:rows=>{
 const snapshot=()=>({boss:window.__h10Probe.boss(),deployed:qaPlayed,native:{ally:matchStats.deployed||0,enemy:matchStats.enemyDeployed||0},units:units.filter(u=>qaOwner.has(u)).map(u=>({id:af330Uid(u),lane:u.lane,x:Math.max(0,Math.min(1,u.x)),owner:qaOwner.get(u),engineSide:u.team})),
 seats:[1,2,3,4].map(s=>{const p=window.h10OwnQA.read(s);return {energy:p.energy,hand:p.hand};}),
 labels:[1,2,3,4].map(seat=>{const s=window.h10OwnQA.read(seat);return s.hand.map(id=>{const type=s.cards[id].type;return {id,name:HERO_INFO[type].name,cost:af334CardCost(type,seat%2?'ally':'enemy')};});})});
 const before=snapshot();
 return {before,steps:rows.map(row=>{const result=window.h10OwnQA.apply(row);return {result,after:snapshot()}})};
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
patches={
 b"af327AddDot(target,2.4,2,'burn',u.team);u._afp355BurnReady":b"qaApplyRuul(target,2.4,2,'burn',u);u._afp355BurnReady",
 b"af327DealDamage(u,rest,{team:d.team,kind:'dot',color:k===":b"qaDealStatus(u,d,rest,{team:d.team,kind:'dot',color:k===",
 b"af327DealDamage(u,amt,{team:d.team,kind:'dot',color:k==='poison'?'#9cff6a':'#ff9b46',source:d.source":b"qaDealStatus(u,d,amt,{team:d.team,kind:'dot',color:k==='poison'?'#9cff6a':'#ff9b46',source:d.source",

 b"boss._afpBossNextAbilityAt=elapsed+interval;\n const allies=units.filter(u=>u&&u.team==='ally'&&u.hp>0&&!u.isBarrier);":b"boss._afpBossNextAbilityAt=elapsed+interval;\n const allies=units.filter(u=>u&&(boss===qaNeutralBoss?qaOwner.has(u):u.team==='ally')&&u.hp>0&&!u.isBarrier);",
 b"const hit=pool.filter(u=>Math.abs(u.lane-boss.lane)<=1).slice(0,5);":b"const eligible=pool.filter(u=>Math.abs(u.lane-boss.lane)<=1);const hit=boss===qaNeutralBoss?selectSlamTargets(eligible,5):eligible.slice(0,5);",

 b"bossUnit._afpBossBaseSpeed=-sp;units.push(bossUnit);":b"bossUnit._afpBossBaseSpeed=-sp;units.push(bossUnit);if(colGolem){qaNeutralBoss=bossUnit;bossUnit.x=.5;bossUnit.lane=1;bossUnit.speed=0;bossUnit._afpBossBaseSpeed=0;qaWatchBossHp(bossUnit);}",
 b"if(e.team===u.team||e.hp<=0||e._afp177CaptiveBy":b"if(!bossFoe(u,e,qaNeutralBoss,qaOwner)||e.hp<=0||e._afp177CaptiveBy",
 b"target.hp<=0||target.team===u.team||target._afp177CaptiveBy":b"target.hp<=0||!bossFoe(u,target,qaNeutralBoss,qaOwner)||target._afp177CaptiveBy",
}
for a,b in patches.items():
 assert raw.count(a)==1,a
 raw=raw.replace(a,b)
doc=raw.replace(marker,orig+(here/'../kolosus-shared-boss/boss.cjs').read_bytes()+(here/'../kolosus-team-engine/team.cjs').read_bytes()+(here/'../kolosus-boss-slam/slam.cjs').read_bytes()+(here/'../kolosus-boss-slam/inject.js').read_bytes()+(here/'../kolosus-attribution/attribution.cjs').read_bytes()+(here/'../kolosus-damage-source/provenance.js').read_bytes()+(here/'../kolosus-damage-source/trace.js').read_bytes()+hook+marker)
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
 with tempfile.TemporaryDirectory() as tmp, subprocess.Popen(['node',str(here/'relay.cjs'),str(Path(tmp)/'result.sqlite'),f'qa-browser-{width}'],cwd=here,stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True) as relay, sync_playwright() as pw:
  def call(op):
   relay.stdin.write(op+'\n');relay.stdin.flush()
   line=relay.stdout.readline()
   assert line, f'relay closed without acknowledgement: {relay.poll()}'
   return json.loads(line)
  port=json.loads(relay.stdout.readline())['port']
  viewers=[]
  def broadcast(f,revision,evidence=None):
   relay.stdin.write(json.dumps(dict(f,revision=revision,evidence=evidence))+'\n');relay.stdin.flush()
   assert json.loads(relay.stdout.readline())=={'ok':True,'revision':revision}
   for i,v in enumerate(viewers):
    v.locator(f'body[data-revision="{revision}"][data-units="{len(f["units"])}"]').wait_for()
    hp=f['boss']
    assert v.locator('#boss').inner_text()==f"Kolosus {hp['hp']} / {hp['maxHp']}"
    private=f['seats'][i]
    labels=f['labels'][i]
    assert v.locator('#cards button').all_text_contents()==[x['name']+' · '+str(x['cost']) for x in labels]
    assert v.locator('#cards').evaluate("el=>el.scrollWidth<=el.clientWidth")
    assert v.locator('output').text_content()==f"Enerji {private['energy']}  |  El: "+' · '.join(map(str,private['hand']))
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
    assert v.locator('#boss').inner_text()==f"Kolosus {f['boss']['hp']} / {f['boss']['maxHp']}"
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
   p.wait_for_function("window.__AFP171Bridge.isPlaying() && window.__AF39.mode()==='boss' && window.__h10Probe.ready() && window.__h10Probe.boss()?.hp>0")
   initial=p.evaluate("window.__h10Probe.init()")
   p.screenshot(path=str(out/'before.png'))
   trace=[]
   first=p.evaluate('window.__h10Probe.batch([]).before')
   assert len(set(initial['cards']))==4 and len({tuple(x) for x in initial['hands']})==4
   broadcast(first,1)
   for seat,lane in enumerate([1,1,1,1],1):
    v=viewers[seat-1]
    card=initial['cards'][seat-1]
    assert v.locator(f'button[data-card="{card}"]').inner_text()=='Orman Okçusu · 2'
    v.locator(f'button[data-card="{card}"]').click()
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
    assert row['seat']==seat and row['cardId']==card and row['seq']==1 and row['order']==seat and row['lane']==lane, row
    run=p.evaluate('rows=>window.__h10Probe.batch(rows)',[row,row])
    applied,retry=run['steps']; assert applied['result']['result']['ok'],run
    assert retry['result']['duplicate'] and retry['after']==applied['after'],run
    expected=initial['energy']-applied['result']['result']['cost']
    for i,st in enumerate(applied['after']['seats'],1):
     assert st['energy']==(expected if i==seat else run['before']['seats'][i-1]['energy']),run
     if i==seat:assert card not in st['hand'],run
     else:assert st['hand']==run['before']['seats'][i-1]['hand'],run
    before_ids={e['id'] for e in run['before']['units']}
    fresh={e['id']:e for e in applied['after']['units'] if e['id'] not in before_ids}
    assert applied['result']['result']['unit'] in fresh and all(e['lane']==row['lane'] for e in fresh.values()),run
    direction='ally' if seat%2 else 'enemy'
    assert all(e['owner']=={'seat':seat,'team':('A' if seat%2 else 'B')} and e['engineSide']==direction and (e['x']<.5 if seat%2 else e['x']>.5) for e in fresh.values()),fresh
    trace.append(dict(row=row,before=run['before'],after=applied['after'],verdict=applied['result']))
    broadcast(applied['after'],seat+1)
    assert call(json.dumps(dict(op='settle',order=seat,ok=True,code='ok')))
    v.wait_for_function("document.querySelector('#intent').textContent==='Kart oynandı'")
    assert call('peek') is None
    if seat==2:
     try:p.wait_for_function("()=>{const h=window.__h10Probe.slamHits();return h.some(x=>h.some(y=>x.t===y.t&&x.team!==y.team))}",timeout=18000)
     except Exception:
      print('SLAM DEBUG',p.evaluate("()=>[window.__h10Probe.info(),window.__h10Probe.slamHits(),window.__h10Probe.bossHits()]"),flush=True)
      raise
     p.screenshot(path=str(out/'slam.png'))
     if os.environ.get('QA_HEAL')=='1':assert p.evaluate("window.__h10Probe.testHeal()")==20

   assert call('peek') is None
   assert trace[-1]['after']['deployed']==first['deployed']+4
   p.wait_for_function("()=>{const h=window.__h10Probe.bossHits();return ['A','B'].every(t=>h.some(x=>x.team===t));}",timeout=26000)
   hits=p.evaluate("window.__h10Probe.bossHits()")
   assert all(h['before']-h['hp']==h['loss'] and h['loss']>0 for h in hits)
   slam=p.evaluate("window.__h10Probe.slamHits()")
   assert any(x['t']==y['t'] and x['team']!=y['team'] for x in slam for y in slam)
   assert all(x['damage']>0 and x['visibleAttack'] for x in slam)
   assert max(sum(x['t']==t for x in slam) for t in {x['t'] for x in slam})<=5
   shared=p.evaluate('window.__h10Probe.batch([]).before')
   assert shared['boss']['hp']<first['boss']['hp']
   broadcast(shared,6)
   assert call(json.dumps(dict(op='finish'))) is None
   try:p.wait_for_function("()=>window.__h10Probe.boss()?.hp===0",timeout=36000)
   except Exception:
    print('FINISH DEBUG',p.evaluate("()=>[window.__h10Probe.info(),window.__h10Probe.bossHits()]"),flush=True)
    raise
   final=p.evaluate('window.__h10Probe.batch([]).before')
   assert final['boss']['hp']==0
   tally=p.evaluate("window.__h10Probe.tally()")
   unowned=p.evaluate('window.__h10Probe.unowned()')
   burns=p.evaluate('window.__h10Probe.burns()')
   heals=p.evaluate('window.__h10Probe.heals()')
   print('ATTRIBUTION',tally,'BURNS',burns,'HEALS',heals,'UNOWNED',unowned,flush=True)
   assert not unowned and burns,(burns,unowned)
   if os.environ.get('QA_HEAL')=='1':assert sum(x['amount'] for x in heals)>=20,heals
   assert abs(sum(h['amount'] for h in unowned)-tally['unattributed'])<1e-7
   assert tally['A']>0 and tally['B']>0,tally
   assert abs(tally['total']-first['boss']['hp']-sum(h['amount'] for h in heals))<1e-7,(tally,first['boss'])
   assert tally['A']+tally['B']+tally['unattributed']==tally['total']

   evidence=dict(views=4,sha256=sha,bossBefore=first['boss'],heals=heals,tally=tally)
   # Exercise a real SQLite failure *after* the match finishes in the engine.
   # The disposable test DB rejects a seat insert, rolling back the entire receipt.
   if os.environ.get('QA_TERMINAL_RETRY')=='1':
    with sqlite3.connect(Path(tmp)/'result.sqlite') as con:
     con.execute("CREATE TRIGGER qa_reject_finish BEFORE INSERT ON seat_receipts BEGIN SELECT RAISE(ABORT,'QA transient write failure'); END")
    rejected=call(json.dumps(dict(final,revision=7,evidence=evidence)))
    assert rejected=={'ok':False,'code':'frame_commit_rejected','revision':7},rejected
    assert call(json.dumps(dict(op='finish'))) is None
    assert sorted(call('check'))==['qa1','qa2','qa3','qa4']
    for v in viewers:
     assert v.locator('body').get_attribute('data-revision')=='6'
     assert v.locator('#result').get_attribute('data-event') is None
     assert v.locator('#boss').inner_text()==f"Kolosus {shared['boss']['hp']} / {shared['boss']['maxHp']}"
    viewers[1].screenshot(path=str(out/'rejected-kept-live.png'))
    with sqlite3.connect(Path(tmp)/'result.sqlite') as con:
     assert con.execute('SELECT count(*) FROM results').fetchone()==(0,)
     assert con.execute('SELECT count(*) FROM seat_receipts').fetchone()==(0,)
     con.execute('DROP TRIGGER qa_reject_finish')
    print('ROLLBACK PASS: four live clients, prior frame, zero partial rows',flush=True)
   broadcast(final,7,evidence)
   verdict=call(json.dumps(dict(op='finish')))
   assert {k:verdict[k] for k in ('eventId','kind','atRevision')}=={'eventId':'boss_defeated:7','kind':'boss_defeated','atRevision':7}
   assert verdict['receipt']['team_damage']=={k:tally[k] for k in ('A','B')}
   assert verdict['receipt']['event_id']==verdict['eventId']
   assert len(verdict['receipt']['seats'])==4
   with sqlite3.connect(Path(tmp)/'result.sqlite') as con:
    assert con.execute('SELECT count(*) FROM results').fetchone()==(1,)
    assert con.execute('SELECT count(*) FROM seat_receipts').fetchone()==(4,)
   broadcast(final,8) # Retransmission with a new frame number cannot produce a new outcome.
   for v in viewers:
    badge=v.locator('#result')
    assert badge.inner_text()=='Kolosus yenildi' and badge.get_attribute('data-event')==verdict['eventId']
    assert badge.get_attribute('data-reads')=='1'
    assert v.locator('button[data-card]:enabled,button[data-lane]:enabled').count()==0
   v=viewers[1]
   v.evaluate('window.qaDisconnect()')
   v.wait_for_function("document.querySelector('#link').textContent==='Bağlantı kesildi'")
   for attempt in range(20):
    if 'qa2' not in call('check'):break
    v.wait_for_timeout(25)
   else:raise AssertionError('finished seat did not disconnect')
   v.reload()
   v.locator('body[data-revision="8"]').wait_for()
   badge=v.locator('#result')
   assert badge.inner_text()=='Kolosus yenildi' and badge.get_attribute('data-event')==verdict['eventId']
   assert v.locator('button[data-card]:enabled,button[data-lane]:enabled').count()==0
   assert call('peek') is None and call(json.dumps(dict(op='finish')))==verdict
   p.screenshot(path=str(out/'after.png'))
   assert not errors,errors
   for i,v in enumerate(viewers,1):v.screenshot(path=str(out/f'seat{i}.png'))
   relay.stdin.write('end\n');relay.stdin.flush()
   assert relay.wait(timeout=10)==0
   reread=subprocess.run([sys.executable,str(here/'../kolosus-result-flow/store_cli.py'),'read',str(Path(tmp)/'result.sqlite'),f'qa-browser-{width}'],check=True,capture_output=True,text=True)
   assert json.loads(reread.stdout)==verdict['receipt']
   with sqlite3.connect(Path(tmp)/'result.sqlite') as con:
    assert con.execute('SELECT count(*) FROM results').fetchone()==(1,)
    assert con.execute('SELECT count(*) FROM seat_receipts').fetchone()==(4,)

   coverage=dict(width=width,sha256=sha,views=4,sharedFieldRevisions=8,reconnectRevision=4,reconnectWhilePending=True,privateHUD=True,namedPrivateHands=initial['hands'],privateArcherIds=initial['cards'],uiPlays=4,finish=verdict,allDisplayedOnce=True,finishedReconnect=True,finalHP=final['boss']['hp'],tally=tally,unowned=unowned,ruulBurn=burns,heals=heals,controlledHeal=os.environ.get("QA_HEAL")=="1",committedRows=1,seatReceipts=4,reopenedReceipt=True,bossBefore=first['boss'],bossAfter=shared['boss'],hits=hits,slam=slam,units=len(trace[-1]['after']['units']),pageErrors=errors)
   (out/'coverage.json').write_text(json.dumps(coverage)+'\n')
   (out/'result.json').write_text(json.dumps(dict(width=width,sha256=sha,initial=initial,trace=trace,pageErrors=errors),ensure_ascii=False,indent=2)+'\n')
   print(width,'PASS',initial,'four different named hands entered real boss, slam, one durable finish',flush=True)
   b.close()
  finally:relay.stdin.close()
finally:srv.shutdown()
