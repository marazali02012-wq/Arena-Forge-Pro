"""Build the regression runner from the verified integrated harness."""
from pathlib import Path
root=Path(__file__).resolve().parent
s=(root.parent/'kolosus-integrated'/'browser.py').read_text()
s=s.replace('import hashlib, json, os, subprocess, sys, tempfile, sqlite3','import hashlib, json, os, subprocess, sys, tempfile, sqlite3, time')
s=s.replace("width=int(sys.argv[3]) if len(sys.argv)>3 else 740","width=int(sys.argv[3]);seed=int(sys.argv[4])")
s=s.replace("str(here/'relay.cjs')","str(here/'../kolosus-integrated/relay.cjs')")
a=s.index(' const fixedId=');b=s.index(' const engine={',a);s=s[:a]+s[b:]
s=s.replace('read:()=>({energy:gold,cards:', 'read:()=>({energy:gold,cap:energyCap,drawCount:battleDrawCount,cards:')
s=s.replace('write:s=>{gold=s.energy;', 'write:s=>{gold=s.energy;energyCap=s.cap;battleDrawCount=s.drawCount;')
s=s.replace(' send:(c,member)=>{',' interval:ENERGY_REGEN_SECONDS,capAt:af36CapSchedule,draw:()=>drawBattleCard(),\n send:(c,member)=>{')
a=s.index('  const card=Object.values(cards)');b=s.index(' },\n bossHits:',a)
s=s[:a]+"""  plans.push({...base,cards,hand:[...base.hand],queue:[...base.queue],disc:[],draws:[],clock:elapsed,nextEnergy:elapsed+engine.interval});
 }
 window.h10OwnQA=createFourEngineProbe(engine,plans);
 return plans.map(d=>d.hand.map(id=>d.cards[id].type));
"""+s[b:]
s=s.replace(" bossHits:()=>qaBossHits.slice(),"," cycle:()=>window.h10OwnQA.advance(elapsed),\n bossHits:()=>qaBossHits.slice(),")
s=s.replace("boss:window.__h10Probe.boss(),deployed:qaPlayed","boss:window.__h10Probe.boss(),at:elapsed,playing,deployed:qaPlayed")
line="""orig=orig.replace(old,b"return {...s,cards:Object.fromEntries(Object.entries(s.cards).map(([id,c])=>[id,{...c}])),hand:")"""
s=s.replace(line,line+"""
a=b"if(result.ok)states.set(seat,clone(engine.read()));"
assert orig.count(a)==1
orig=orig.replace(a,b"if(result.ok)states.set(seat,clone({...engine.read(),clock:states.get(seat).clock,nextEnergy:states.get(seat).nextEnergy}));")
a=b"  read(seat){return states.has(seat)?clone(states.get(seat)):null;},"
assert orig.count(a)==1
orig=orig.replace(a,a+b'''
  advance(now){
   for(const [seat,s] of states){
    const state=clone(s),original=engine.read();
    try{
     if(!advanceResources(state,now,engine.interval,slot=>{engine.write(slot);engine.draw();Object.assign(slot,engine.read());},engine.capAt))throw Error('invalid seat clock');
     states.set(seat,state);
    }finally{engine.write(original);}
   }
  },
''')
legacy=b'function af36CapSchedule(){return Math.min(MAX_BATTLE_ENERGY,AF333_TIMING.energy.capStart+Math.floor(elapsed/AF36_CAP_STEP));}'
assert raw.count(legacy)==1
raw=raw.replace(legacy,b'function af36CapSchedule(at=elapsed){return Math.min(MAX_BATTLE_ENERGY,AF333_TIMING.energy.capStart+Math.floor(at/AF36_CAP_STEP));}')""")
s=s.replace("+hook+marker)","+(here/'../kolosus-cap-schedule/clock.cjs').read_bytes()+hook+marker)")
s=s.replace('   assert p.evaluate("window.__AFPSStartColossusBattleV36074()")','''   p.evaluate("seed=>{let x=seed;Math.random=()=>((x=(Math.imul(x,1664525)+1013904223)>>>0)/4294967296)}",seed)
   assert p.evaluate("window.__AFPSStartColossusBattleV36074()")''')
a=s.index('   initial=p.evaluate')
s=s[:a]+'''   initial=p.evaluate("window.__h10Probe.init()")
   p.screenshot(path=str(out/'before.png'))
   def snap():
    return p.evaluate("()=>{window.__h10Probe.cycle();return window.__h10Probe.batch([]).before}")
   first=snap()
   rev=1;broadcast(first,rev)
   trace=[];turn=0;started=time.monotonic()
   state=first
   while state['boss']['hp']>0 and state['playing'] and time.monotonic()-started<55 and len(trace)<48:
    state=snap()
    if state['boss']['hp']==0 or not state['playing']:break
    rev+=1;broadcast(state,rev)
    choice=None
    for off in range(4):
     slot=(turn+off)%4
     cards=[c for c in state['labels'][slot] if c['cost']<=state['seats'][slot]['energy']]
     if cards:choice=(slot,cards[0]);break
    if choice is None:p.wait_for_timeout(260);continue
    slot,card=choice;turn=slot+1
    v=viewers[slot]
    v.locator(f'button[data-card="{card["id"]}"]').click()
    v.locator('button[data-lane="1"]').click()
    v.wait_for_function("document.querySelector('#intent').textContent==='Hamle sırada'")
    row=call('peek')
    assert row['seat']==slot+1 and row['cardId']==card['id']
    run=p.evaluate('r=>window.__h10Probe.batch([r])',row)
    step=run['steps'][0];result=step['result']['result']
    assert call(json.dumps(dict(op='settle',order=row['order'],ok=result['ok'],code=result['code'])))
    trace.append(dict(seat=slot+1,name=card['name'],energy=state['seats'][slot]['energy'],ok=result['ok'],reason=result['code']))
    state=step['after']
    if not result['ok']:p.wait_for_timeout(240)
   final=p.evaluate('window.__h10Probe.batch([]).before')
   tally=p.evaluate("window.__h10Probe.tally()")
   heals=p.evaluate("window.__h10Probe.heals()")
   slam=p.evaluate("window.__h10Probe.slamHits()")
   reconciliation=abs(tally['total']-first['boss']['hp']+final['boss']['hp']-sum(h['amount'] for h in heals))<1e-7
   report=dict(seed=seed,width=width,openingHands=initial,clock=final['at'],finalHp=final['boss']['hp'],trace=trace,
               tally=tally,heals=heals,slamTeams=sorted(set(x['team'] for x in slam)),reconciled=reconciliation,
               pageErrors=errors,finished=False)
   (out/'result.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\\n')
   if final['boss']['hp']==0 and reconciliation:
    rev+=1;broadcast(final,rev,dict(views=4,sha256=sha,bossBefore=first['boss'],heals=heals,tally=tally))
    outcome=call(json.dumps(dict(op='finish')))
    for v in viewers:
     assert v.locator('#result').inner_text()=='Kolosus yenildi'
     assert v.locator('#result').get_attribute('data-event')==outcome['eventId']
    with sqlite3.connect(Path(tmp)/'result.sqlite') as con:
     assert con.execute('SELECT count(*) FROM results').fetchone()==(1,)
    report['finished']=True
    report['finish']=outcome['eventId']
   p.screenshot(path=str(out/'after.png'))
   (out/'result.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\\n')
   print(width,seed,{k:report[k] for k in ['clock','finalHp','finished','reconciled','slamTeams','pageErrors']},'played',sum(r['ok'] for r in trace),flush=True)
   assert report['finished'] and not errors,report
   relay.stdin.write('end\\n');relay.stdin.flush();assert relay.wait(timeout=10)==0
   b.close()
  finally:relay.stdin.close()
finally:srv.shutdown()
'''
(root/'browser.py').write_text(s)
