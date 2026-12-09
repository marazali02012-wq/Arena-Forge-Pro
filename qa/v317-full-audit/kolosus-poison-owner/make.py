"""Trace native poison ticks in the isolated 4-seat candidate without changing combat."""
from pathlib import Path
here=Path(__file__).resolve().parent
s=(here.parent/'kolosus-detached-boss'/'browser.py').read_text()

def replace(old,new):
 global s
 assert s.count(old)==1, old
 s=s.replace(old,new)

replace('window.__h10Probe={',"""const qaPoisonTicks=[];
function qaPoisonTick(target,status,amt,options){
 if(target!==qaNeutralBoss)return af327DealDamage(target,amt,options);
 const owner=qaOwner.get(status.source),previous=qaDotOwner;
 if(window.__h10CreditPoison)qaDotOwner=owner;
 try {
  const applied=af327DealDamage(target,amt,options);
  if(applied>0)qaPoisonTicks.push({at:elapsed,applied,owner:owner??null,credited:qaDotOwner??null,key:options.key,nativeSource:!!options.source});
  return applied;
 } finally {qaDotOwner=previous;}
}
window.__h10Probe={poisonTicks:()=>qaPoisonTicks.slice(),""")
replace('for a,b in patches.items():',"""patches[b"if(amt>0)af327DealDamage(u,amt,{team:d.team,kind:'dot',color:'#9cff6a',key:d.key});"]=b"if(amt>0)qaPoisonTick(u,d,amt,{team:d.team,kind:'dot',color:'#9cff6a',key:d.key});"
for a,b in patches.items():""")
replace('  try:\n   b=pw.chromium.launch','  try:\n   b=pw.chromium.launch') if False else None
replace('   initial=p.evaluate("window.__h10Probe.init()")',
        '''   p.evaluate("flag=>window.__h10CreditPoison=flag",os.getenv('QA_POISON_LEGACY')!='1')
   initial=p.evaluate("window.__h10Probe.init()")''')
replace('               pageErrors=errors,finished=False,sidePhase=side_phase,portalControl=probe)',
        '''               pageErrors=errors,finished=False,sidePhase=side_phase,portalControl=probe,
               poisonTicks=p.evaluate('window.__h10Probe.poisonTicks()'),unowned=p.evaluate('window.__h10Probe.unowned()'))''')
replace("   relay.stdin.write('end\\n');",'''   owned=[x for x in report['poisonTicks'] if x['owner']]
   assert all(x['nativeSource'] is False for x in report['poisonTicks'])
   if os.getenv('QA_REQUIRE_POISON')=='1':assert owned,'No owned poison hit in this match'
   assert all(x['credited']==(x['owner'] if os.getenv('QA_POISON_LEGACY')!='1' else None) for x in report['poisonTicks'])
   relay.stdin.write('end\\n');''')
(here/'browser.py').write_text(s)

# Controlled fixture uses the real minion's special impact and the running tick loop.
replace('window.__h10Probe={poisonTicks:()=>qaPoisonTicks.slice(),','''window.__h10Probe={poisonTicks:()=>qaPoisonTicks.slice(),
 controlledPoison:()=>{
  const old=new Set(units),boss=qaNeutralBoss;
  if(!spawnSelectedHero(AF264.poison,boss.lane,.33))throw Error('Zehirci could not deploy');
  const unit=units.find(u=>!old.has(u)&&u.heroType===AF264.poison);
  if(!unit)throw Error('Zehirci missing');
  qaOwner.set(unit,{seat:1,team:'A'});
  AF285_DEFS[AF264.poison].impact(unit,{t:boss,lane:boss.lane,data:{launchX:unit.x}});
  const poison=boss.dots?.poison;
  if(poison?.source!==unit)throw Error('Native Zehirci impact did not apply poison');
  units.splice(units.indexOf(unit),1);
  return {remainingHp:boss.hp,key:poison.key,sourceRemoved:!units.includes(unit)};
 },''')
replace("   def snap():",'''   if os.getenv('QA_CONTROL_POISON')=='1':
    control=p.evaluate('window.__h10Probe.controlledPoison()')
    p.wait_for_function('window.__h10Probe.poisonTicks().length>=1')
    p.wait_for_timeout(1850)
    ticks=p.evaluate('window.__h10Probe.poisonTicks()')
    observed=sum(t['applied'] for t in ticks)
    correct=sum(t['applied'] for t in ticks if t['credited']==t['owner'])
    trail=dict(width=width,control=control,ticks=ticks,tally=p.evaluate('window.__h10Probe.tally()'),
               unowned=p.evaluate('window.__h10Probe.unowned()'),pageErrors=errors)
    (out/'CONTROL.json').write_text(json.dumps(trail,indent=2)+'\\n')
    assert observed>0 and correct==observed and control['sourceRemoved'] and not errors,trail
    relay.stdin.write('end\\n');relay.stdin.flush();assert relay.wait(timeout=10)==0
    b.close()
    sys.exit(0)
   def snap():''')
(here/'browser.py').write_text(s)
