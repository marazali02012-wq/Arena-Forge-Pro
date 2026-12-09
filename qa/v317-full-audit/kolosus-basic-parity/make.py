"""Real battle-loop normal attacks from the shared boss, with mirrored controls."""
from pathlib import Path
here=Path(__file__).resolve().parent
s=(here.parent/'kolosus-heal-source'/'browser.py').read_text()
def swap(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b)

swap('let qaSpecialProbe=null;', '''let qaSpecialProbe=null,qaBasicProbe=null;
const qaBasicHits=[];
function qaBossHasTwoSides(u){return !!(u&&u===qaNeutralBoss&&window.h10OwnQA);}
function qaBasicFoe(u,v){
 return qaBossHasTwoSides(u)?v!==u&&qaOwner.has(v):bossFoe(u,v,qaNeutralBoss,qaOwner);
}
const qaPriorBasicEvent=af264CombatEvent;
af264CombatEvent=function(event,unit,source,amount,kind){
 if(qaBasicProbe&&event==='damaged'&&source===qaNeutralBoss&&kind==='hit'&&unit===qaBasicProbe.target&&amount>0){
  qaBasicHits.push({time:elapsed,amount,hp:unit.hp,facing:source.facingDir,
    distance:Math.abs(source.x-unit.x),lane:unit.lane,locked:source._afTgt===unit});
 }
 return qaPriorBasicEvent.apply(this,arguments);
};''')
swap(' commanderProbe:qaCommanderProbe,',''' basicSetup:({side,scene})=>{
  const boss=qaNeutralBoss,before=new Set(units),range=unitAttackRange(boss);
  if(!spawnSelectedHero('af37_kilicli_asker',boss.lane,.35))throw Error('native card spawn failed');
  const target=units.find(u=>!before.has(u)&&u.heroType==='af37_kilicli_asker');
  if(!target)throw Error('native card missing');
  target.team=side==='A'?'ally':'enemy';target.hp=target.maxHp=1000;
  target.lane=scene==='otherlane'?0:boss.lane;
  target.x=boss.x+(side==='A'?-1:1)*(scene==='far'?range+.07:.095);
  target.speed=0;target.cd=999;
  if(scene!=='unowned')qaOwner.set(target,{team:side,seat:side==='A'?1:2});
  boss.cd=.12;boss._afpBossNextAbilityAt=elapsed+99;
  qaBasicProbe={target,range,at:elapsed,bossX:boss.x};
  return {range,at:elapsed,distance:Math.abs(boss.x-target.x),hp:target.hp};
 },
 basicRead:()=>{
  const b=qaNeutralBoss,q=qaBasicProbe;
  return {at:elapsed,hits:qaBasicHits.slice(),hp:q.target.hp,bossX:b.x,dx:b.x-q.bossX,
   focused:b._afTgt===q.target,retains:af334CanRetainRangeTarget(b,q.target,q.range),lane:b.lane};
 },
 commanderProbe:qaCommanderProbe,''')
swap("key=next(k for k in patches if k.startswith",'''if os.getenv('QA_BASIC_LEGACY')!='1':
 a=next(k for k in patches if k.startswith(b"if(e.team===u.team||e.hp<=0"))
 patches[a]=patches[a].replace(b"bossFoe(u,e,qaNeutralBoss,qaOwner)",b"qaBasicFoe(u,e)")
 a=next(k for k in patches if k.startswith(b"target.hp<=0||target.team===u.team||target._afp177CaptiveBy"))
 patches[a]=patches[a].replace(b"bossFoe(u,target,qaNeutralBoss,qaOwner)",b"qaBasicFoe(u,target)")
 patches.update({
  b"const forward = u.team==='ally' ? e.x>=u.x : e.x<=u.x;":
  b"const forward = qaBossHasTwoSides(u)||(u.team==='ally' ? e.x>=u.x : e.x<=u.x);",
  b"if(u&&target&&(u.team==='ally'?target.x<u.x-.008:target.x>u.x+.008))return false;":
  b"if(u&&target&&!qaBossHasTwoSides(u)&&(u.team==='ally'?target.x<u.x-.008:target.x>u.x+.008))return false;",
  b"const forward=(u.team==='ally'?target.x>=u.x:target.x<=u.x)||af264RearAttack(u,target,d);":
  b"const forward=qaBossHasTwoSides(u)||(u.team==='ally'?target.x>=u.x:target.x<=u.x)||af264RearAttack(u,target,d);",
 })
key=next(k for k in patches if k.startswith''')
swap("   if os.getenv('QA_CONTROL_HEAL')=='1':",'''   if os.getenv('QA_BASIC_SIDE'):
    side=os.environ['QA_BASIC_SIDE'];scene=os.getenv('QA_BASIC_SCENE','near')
    setup=p.evaluate('o=>window.__h10Probe.basicSetup(o)',dict(side=side,scene=scene))
    deadline=time.monotonic()+24
    while True:
     final=p.evaluate('window.__h10Probe.basicRead()')
     if final['at']-setup['at']>2.8:break
     assert time.monotonic()<deadline,'basic attack clock stalled'
     p.wait_for_timeout(75)
    row=dict(side=side,scene=scene,width=width,setup=setup,final=final,pageErrors=errors)
    (out/'BASIC.json').write_text(json.dumps(row,indent=2)+'\\n')
    p.screenshot(path=str(out/'after.png'))
    assert not errors and final['dx']==0,row
    if scene=='near':
     hits=final['hits']; assert hits and all(h['facing']==(-1 if side=='A' else 1) and h['distance']<=setup['range']+1e-6 and h['locked'] for h in hits),row
     assert final['hp']==setup['hp']-sum(h['amount'] for h in hits) and final['retains'],row
    else:assert not final['hits'] and final['hp']==setup['hp'] and not final['retains'],row
    relay.stdin.write('end\\n');relay.stdin.flush();assert relay.wait(timeout=10)==0
    b.close()
    sys.exit(0)
   if os.getenv('QA_CONTROL_HEAL')=='1':''')
(here/'browser.py').write_text(s)
