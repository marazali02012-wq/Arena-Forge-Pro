"""Block/log legacy autonomous commander spells in the isolated 4-seat host only."""
from pathlib import Path
here=Path(__file__).resolve().parent
s=(here.parent/'kolosus-support-target'/'browser.py').read_text()
def swap(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b)

swap('let qaSupport=null;', '''let qaSupport=null,qaAutoActive=false,qaBotProbe=null;
const qaCasts=[];
const qaNativeCast=af327Cast,qaNativeAuto=af327AIStep;
af327Cast=function(slot,lane,x,side){
 const caster=side||af327S,spell=caster?.abil?.[slot]?.sp?.id;
 const ok=qaNativeCast.apply(this,arguments);
 if(ok)qaCasts.push({time:elapsed,source:qaAutoActive?'legacy-ai':'explicit-engine',team:caster.team,hero:caster.hero,spell,lane});
 return ok;
};
af327AIStep=function(side,dt){
 if(!window.__h10LegacyAuto&&gameMode==='boss'&&window.__AFPColossusPvEContext?.active&&
    (window.h10OwnQA||window.__h10ArmBeforeStart)&&side===af327E)return;
 const prev=qaAutoActive;qaAutoActive=true;
 try{return qaNativeAuto.apply(this,arguments);}finally{qaAutoActive=prev;}
};
''')
swap(" supportSetup:({method,side})=>{",""" autoSetup:()=>{
  const boss=qaNeutralBoss,l=boss.lane,prev=new Set(units);
  if(!spawnSelectedHero('af37_kilicli_asker',l,.35))throw Error('bot test spawn failed');
  const u=units.find(x=>!prev.has(x)&&x.heroType==='af37_kilicli_asker');
  if(!u)throw Error('bot test unit absent');
  u.team='enemy';u.x=.68;u.hp=u.maxHp*.4;u.speed=0;u.cd=999;
  qaOwner.set(u,{seat:2,team:'B'});
  boss.cd=999;boss._afpBossNextAbilityAt=elapsed+99;
  const state=af327E;
  state.tier={...state.tier,abil:1};
  state.abil[0]={...state.abil[0],sp:AF332_SPELLS.te_circle,lv:1,cd:0};
  state.think=0;
  qaBotProbe={u,start:u.hp,time:elapsed};
  return {hp:u.hp,time:elapsed,spell:state.abil[0].sp.id};
 },
 autoRead:()=>({time:elapsed,hp:qaBotProbe?.u.hp??null,events:qaCasts.slice(),cards:qaPlayed}),
 autoExplicit:()=>af327Cast(0,qaBotProbe.u.lane,qaBotProbe.u.x,af327E),
 supportSetup:({method,side})=>{""")
swap('   assert p.evaluate("window.__AFPSStartColossusBattleV36074()")','''   end_variant=os.getenv('QA_RESULT_VARIANT','fixed')
   p.evaluate("o=>{window.__h10LegacyAuto=o.legacy;window.__h10ArmBeforeStart=o.arm}",dict(legacy=os.getenv('QA_BOT_LEGACY')=='1',arm=end_variant!='solo'))
   assert p.evaluate("window.__AFPSStartColossusBattleV36074()")''')
swap("   if os.getenv('QA_SUPPORT_METHOD'):",'''   if os.getenv('QA_CONTROL_AUTO')=='1':
    setup=p.evaluate('window.__h10Probe.autoSetup()')
    deadline=time.monotonic()+20;impact=False
    while True:
     passive=p.evaluate('window.__h10Probe.autoRead()')
     if not impact and passive['hp']>setup['hp']:
      p.screenshot(path=str(out/'auto-heal.png'));impact=True
     if passive['time']-setup['time']>=1.36:break
     assert time.monotonic()<deadline,'clock stalled'
     p.wait_for_timeout(60)
    result=dict(width=width,setup=setup,passive=passive,pageErrors=errors)
    if not impact:p.screenshot(path=str(out/'no-auto.png'))
    if passive['hp']==setup['hp']:
     result['explicitAccepted']=p.evaluate('window.__h10Probe.autoExplicit()')
     p.wait_for_function('window.__h10Probe.autoRead().hp>'+str(setup['hp']))
     result['afterExplicit']=p.evaluate('window.__h10Probe.autoRead()')
     p.screenshot(path=str(out/'explicit.png'))
    (out/'AUTO.json').write_text(json.dumps(result,indent=2)+'\\n')
    assert not errors and not passive['cards'],result
    old=[v for v in passive['events'] if v['source']=='legacy-ai']
    if end_variant=='solo':
     assert len(old)==1 and passive['hp']>setup['hp'],result
    else:
     assert not old and passive['hp']==setup['hp'],result
     assert result['explicitAccepted'] and result['afterExplicit']['events'][-1]['source']=='explicit-engine',result
    relay.stdin.write('end\\n');relay.stdin.flush();assert relay.wait(timeout=10)==0
    b.close()
    sys.exit(0)
   if os.getenv('QA_SUPPORT_METHOD'):''')
swap("reconciled=reconciliation,","reconciled=reconciliation,casts=p.evaluate('window.__h10Probe.autoRead().events'),")
(here/'browser.py').write_text(s)
