"""Controlled mirror test: native planning, windup, cast, impact and poison ticks."""
from pathlib import Path
here=Path(__file__).resolve().parent
s=(here.parent/'kolosus-result-isolation'/'browser.py').read_text()
def swap(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b)

swap('window.__h10Probe={\n endState:', '''let qaSpecialProbe=null;
window.__h10Probe={
 specialSetup:({side,hero})=>{
  const boss=qaNeutralBoss,type=hero==='poison'?AF264.poison:'af37_tas_devi',before=new Set(units);
  if(!spawnSelectedHero(type,boss.lane,.35))throw Error('unit spawn failed');
  const u=units.find(u=>!before.has(u)&&u.heroType===type);
  if(!u)throw Error('unit missing');
  // Mirror position only; combat uses the original card stats and real ability loop.
  const dir=side==='A'?1:-1;
  u.team=side==='A'?'ally':'enemy';u.x=boss.x-dir*.075;u.speed=0;u.cd=999;u.facingDir=dir;
  const member={seat:side==='A'?1:2,team:side};
  const def=AF285_DEFS[type];
  const unownedPlan=def.plan(u)?.t===boss;
  qaOwner.set(u,member);
  u.lane=0;
  const otherLanePlan=def.plan(u)?.t===boss;
  u.lane=boss.lane;
  const ownPlan=def.plan(u)?.t===boss;
  qaSpecialProbe={u,hero,boss,member,initial:boss.hp,bossX:boss.x,unownedPlan,otherLanePlan,ownPlan,at:elapsed};
  return {unownedPlan,otherLanePlan,ownPlan,initial:boss.hp,atk:u.atk,start:elapsed,step:!!af285Def(u)};
 },
 specialRead:()=>{
  const q=qaSpecialProbe,u=q.u,b=q.boss;
  return {at:elapsed,stage:u._af285S||0,casts:u._af285N||0,selected:u._af285C?.t===b,hp:b.hp,dx:b.x-q.bossX,
   dot:b.dots?.poison?.source===u,tally:qaAttribution.read(),ticks:qaPoisonTicks.slice(),sourceSide:u.team};
 },
 endState:''')
swap("key=next(k for k in patches if k.startswith",'''if os.getenv('QA_SPECIAL_LEGACY')!='1':
 patches.update({
  b"return units.filter(v=>v.team!==u.team&&v.lane===lane&&Math.abs(v.x-x)<=r&&af285Hittable(v));":
  b"return units.filter(v=>bossFoe(u,v,qaNeutralBoss,qaOwner)&&v.lane===lane&&Math.abs(v.x-x)<=r&&af285Hittable(v));",
  b"const valid=units.includes(t)&&af285Hittable(t)&&t.team!==u.team&&t.lane===c.lane&&Math.abs(t.x-origin)<=.31;":
  b"const valid=units.includes(t)&&af285Hittable(t)&&bossFoe(u,t,qaNeutralBoss,qaOwner)&&t.lane===c.lane&&Math.abs(t.x-origin)<=.31;",
 })
key=next(k for k in patches if k.startswith''')
swap("   if os.getenv('QA_CONTROL_END')=='1':",'''   if os.getenv('QA_SPECIAL_SIDE'):
    side=os.environ['QA_SPECIAL_SIDE'];hero=os.environ['QA_SPECIAL_HERO']
    setup=p.evaluate('o=>window.__h10Probe.specialSetup(o)',dict(side=side,hero=hero))
    assert setup['step']
    samples=[];seen=set();deadline=time.monotonic()+25;captured_hit=False
    while True:
     assert time.monotonic()<deadline,'ability test clock stalled'
     state=p.evaluate('window.__h10Probe.specialRead()')
     phase=state['stage']
     if phase not in seen:
      seen.add(phase)
      p.screenshot(path=str(out/f'phase-{phase}.png'))
     if state['hp']<setup['initial'] and not captured_hit:
      p.screenshot(path=str(out/'impact.png'));captured_hit=True
     samples.append(state)
     if state['at']-setup['start']>=4.8:break
     p.wait_for_timeout(70)
    row=dict(width=width,side=side,hero=hero,setup=setup,phases=sorted(seen),
             final=state,samples=samples,pageErrors=errors)
    (out/'SPECIAL.json').write_text(json.dumps(row,indent=2)+'\\n')
    assert not errors and not setup['otherLanePlan'] and state['dx']==0,row
    if side=='B':assert not setup['unownedPlan'],row
    assert setup['ownPlan'] and state['tally'][side]>0 and state['casts']==1,row
    assert not state['tally']['unattributed'] and state['tally'][('A' if side=='B' else 'B')]==0,row
    if hero=='poison':assert len(state['ticks'])>=3 and all(x['credited']['team']==side for x in state['ticks']),row
    relay.stdin.write('end\\n');relay.stdin.flush();assert relay.wait(timeout=10)==0
    b.close()
    sys.exit(0)
   if os.getenv('QA_CONTROL_END')=='1':''')
(here/'browser.py').write_text(s)
