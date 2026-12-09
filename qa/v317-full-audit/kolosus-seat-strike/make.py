"""Use the tested seat sequence/cooldowns for native Ruul's level-1 meteor."""
from pathlib import Path
h=Path(__file__).resolve().parent
root=h.parent
def edit(s,a,b):
 assert s.count(a)==1,(a,s.count(a))
 return s.replace(a,b)
def derive(name,*changes):
 s=(root/'kolosus-seat-spell'/name).read_text()
 for a,b in changes:s=edit(s,a,b)
 (h/name).write_text(s)
derive('intake.cjs')
derive('viewer.html')
derive('relay.cjs',("spellCd:seatSpell[v.player.seat-1]??null,", """spellName:process.env.QA_SEAT_STRIKE==='1'?'Kızıl Kuyruk':'Yeşil Şifa',
   spellCd:seatSpell[v.player.seat-1]??null,"""))
derive('client.cjs',("spell.textContent='Yeşil Şifa'+","spell.textContent=(state.spellName||'Yeşil Şifa')+"))
s=(root/'kolosus-seat-spell'/'browser.py').read_text()
def swap(a,b):
 global s
 s=edit(s,a,b)
swap("const qaSpellTotals=new WeakMap();","""const qaSpellTotals=new WeakMap(),qaStrikeSeats=new WeakMap();
let qaDamageOwner=null;
const qaNativeSpellDamage=af327DealDamage;
af327DealDamage=function(target,amount,options){
 const prev=qaDamageOwner;
 qaDamageOwner=target===qaNeutralBoss?qaStrikeSeats.get(options?.cmdSide):null;
 try{return qaNativeSpellDamage.apply(this,arguments);}finally{qaDamageOwner=prev;}
};""")
swap(""" const stats=af332Totals('terrin',{noGear:true,lv:1});
 qaSpellSeats=Array.from({length:4},(_,i)=>{
  const side=af332MakeSide(i%2===0?'ally':'enemy','terrin',1,null,['te_circle'],{te_circle:1});
  qaSpellTotals.set(side,stats);side.fx=af327S.fx;return side;
 });""",""" const strike=window.__h10SeatStrike===true,hero=strike?'ruul':'terrin',spell=strike?'ru_lava':'te_circle';
 const stats=af332Totals(hero,{noGear:true,lv:1});
 qaSpellSeats=Array.from({length:4},(_,i)=>{
  const side=af332MakeSide(i%2===0?'ally':'enemy',hero,1,null,[spell],{[spell]:1});
  if(strike)qaStrikeSeats.set(side,{seat:i+1,team:i%2===0?'A':'B'});
  qaSpellTotals.set(side,stats);side.fx=af327S.fx;return side;
 });""")
swap(" spellSetup:()=>{",""" strikeSetup:()=>{
  qaSpellSetup();
  function make(i,team,lane,x){
   const old=new Set(units);
   if(!spawnSelectedHero('af37_kilicli_asker',lane,.36))throw Error('spawn');
   const u=units.find(v=>!old.has(v)&&v.heroType==='af37_kilicli_asker');
   if(!u)throw Error('unit missing');
   u.team=team;u.x=x;u.lane=lane;u.speed=0;u.cd=999;u.hp=u.maxHp=1000;
   if(i)qaOwner.set(u,{seat:i,team:i%2===0?'B':'A'});
   return u;
  }
  qaSpellTargets=[
   make(1,'ally',1,.44),make(2,'enemy',1,.56),
   make(3,'ally',0,.47),make(4,'enemy',2,.53),
   make(0,'ally',1,.24),make(0,'enemy',1,.76)
  ];
  qaNeutralBoss.cd=999;qaNeutralBoss._afpBossNextAbilityAt=elapsed+999;
  for(const side of [af327S,af327E])if(side)side.think=999;
  return window.__h10Probe.strikeRead();
 },
 strikeRead:()=>({...window.__h10Probe.spellRead(),tally:qaAttribution.read(),heals:qaBossHeals.slice(),
  portals:[allySharedHP,enemySharedHP]}),
 spellSetup:()=>{""")
# Opponent list only for native strike sides; keep the excluded support list from prior QA.
swap("key=next(k for k in patches if k.startswith",'''if os.getenv('QA_STRIKE_LEGACY')!='1':
 k=next(k for k in patches if k.startswith(b"const sp=ev.sp,lane=ev.lane,side=ev.side||af327S,list=units.filter"))
 patches[k]=patches[k].replace(b"!(window.h10OwnQA&&e===qaNeutralBoss&&team===side.team)&&e.team===team",b"(window.h10OwnQA&&e===qaNeutralBoss?(team!==side.team&&(qaStrikeSeats.has(side)||e.team===team)):e.team===team)")
key=next(k for k in patches if k.startswith''')
swap(".read_bytes().replace(b't:elapsed});", """.read_bytes().replace(b"qaOwner.get(source)??(kind",b"qaOwner.get(source)??qaDamageOwner??(kind").replace(b't:elapsed});""")
swap("   if os.getenv('QA_SEAT_SPELL')=='1':",'''   if os.getenv('QA_SEAT_STRIKE')=='1':
    p.evaluate('window.__h10SeatStrike=true')
    start=p.evaluate('window.__h10Probe.strikeSetup()')
    rev=1;broadcast(p.evaluate('window.__h10Probe.batch([]).before'),rev)
    assert all(v.locator('#spell').is_disabled() for v in viewers)
    p.wait_for_function('window.__h10Probe.strikeRead().cd.every(c=>c===0)',timeout=18000)
    rev+=1;broadcast(p.evaluate('window.__h10Probe.batch([]).before'),rev)
    evidence=[]
    # B first, so the uncorrected enemy relation fails on its first authorized cast.
    for i in [1,0,3,2]:
     v=viewers[i]
     before=p.evaluate('window.__h10Probe.strikeRead()')
     assert v.locator('#spell').text_content()=='Kızıl Kuyruk'
     v.locator('#spell').click();v.locator('button[data-lane="1"]').click()
     v.wait_for_function("document.querySelector('#intent').textContent==='Hamle sırada'")
     row=call('peek');assert row['type']=='castSpell' and row['seat']==i+1 and row['lane']==1
     result=p.evaluate('r=>window.__h10Probe.batch([r]).steps[0].result',row)
     assert result['result']['ok']
     assert p.evaluate('r=>window.__h10Probe.batch([r]).steps[0].result.duplicate',row)
     cd=p.evaluate('i=>window.__h10Probe.strikeRead().cd[i]',i)
     assert call(json.dumps(dict(op='settle',order=row['order'],ok=True,code='spell',spellCd=cd)))
     v.get_by_text('Büyü kullanıldı').wait_for()
     assert v.locator('#spell').is_disabled()
     opponent=(0 if i%2 else 1)
     p.wait_for_function('o=>window.__h10Probe.strikeRead().hp[o.i]<o.hp',arg=dict(i=opponent,hp=before['hp'][opponent]))
     # Native impact updates minion and boss HP in the same engine frame.
     after=p.evaluate('window.__h10Probe.strikeRead()')
     p.screenshot(path=str(out/f'hit-{i+1}.png'))
     evidence.append(dict(seat=i+1,order=row['order'],before=before,after=after))
     (out/'STRIKE.json').write_text(json.dumps(dict(width=width,start=start,end=after,steps=evidence,pageErrors=errors),indent=2)+'\\n')
     assert all(after['hp'][j]==before['hp'][j] for j in range(6) if j!=opponent),evidence
     assert after['portals']==start['portals'] and not after['heals'],evidence
     loss=before['boss']-after['boss']
     assert loss>0 and after['tally']['bySeat'][i]-before['tally']['bySeat'][i]==loss and not after['tally']['unattributed'],evidence
     assert all(after['tally']['bySeat'][j]==before['tally']['bySeat'][j] for j in range(4) if j!=i)
     rev+=1;broadcast(p.evaluate('window.__h10Probe.batch([]).before'),rev)
     v.screenshot(path=str(out/f'seat-{i+1}.png'))
    assert after['casts']==[1,1,1,1] and not after['botCasts'] and not errors
    relay.stdin.write('end\\n');relay.stdin.flush();assert relay.wait(timeout=10)==0
    b.close()
    sys.exit(0)
   if os.getenv('QA_SEAT_SPELL')=='1':''')
(h/'browser.py').write_text(s)
# Controlled spell probes isolate impact from autonomous stage reinforcements.
swap("key=next(k for k in patches if k.startswith",'''patches[b"if(isColossusRun()&&elapsed>=state.nextWaveAt&&host.combatUnitCount()<b.maxUnits){"]=b"if(!root.__h10ControlSpells&&isColossusRun()&&elapsed>=state.nextWaveAt&&host.combatUnitCount()<b.maxUnits){"
key=next(k for k in patches if k.startswith''')
swap("fresh.forEach(u=>qaOwner.set(u,member));qaPlayed++;","fresh.forEach(u=>{qaOwner.set(u,member);if(window.__h10ControlSpells){u.cd=999;u.speed=0;}});qaPlayed++;")
swap("   assert p.evaluate(\"window.__AFPSStartColossusBattleV36074()\")","""   p.evaluate('v=>window.__h10ControlSpells=v',os.getenv('QA_SEAT_STRIKE')=='1' or os.getenv('QA_SEAT_SPELL')=='1')
   assert p.evaluate("window.__AFPSStartColossusBattleV36074()")""")
swap("assert final['casts']==[1,1,1,1] and final['boss']==start['boss'] and not final['botCasts'] and not errors","assert final['casts']==[1,1,1,1] and final['boss']==start['boss'] and not final['botCasts'] and not errors,(start,final,errors)")
(h/'browser.py').write_text(s)
