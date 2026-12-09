from pathlib import Path
here=Path(__file__).resolve().parent
s=(here.parent/'kolosus-special-parity'/'browser.py').read_text()
def swap(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b)

swap("+(here/'../kolosus-damage-source/trace.js').read_bytes()+",
     "+(here/'../kolosus-damage-source/trace.js').read_bytes().replace(b't:elapsed});\\n  hp=value;',b't:elapsed,source:qaHealActor,stack:Error().stack?.split(\"\\\\n\").slice(1,9)});\\n  hp=value;')+")
swap("let qaSpecialProbe=null;",'''let qaHealActor=null;
const qaNativeHeal=af327HealUnit;
af327HealUnit=function(target,amount,source,quiet){
 if(target!==qaNeutralBoss)return qaNativeHeal.apply(this,arguments);
 const previous=qaHealActor;
 qaHealActor={type:source?.heroType||source?.enemyType||null,side:source?.team||null,owner:qaOwner.get(source)||null,bossSelf:source===target,amount};
 try{return qaNativeHeal.apply(this,arguments);}finally{qaHealActor=previous;}
};
let qaSpecialProbe=null;''')
swap("final=state,samples=samples,pageErrors=errors)","final=state,samples=samples,pageErrors=errors,heals=p.evaluate('window.__h10Probe.heals()'))")
(here/'browser.py').write_text(s)

swap("let qaSpecialProbe=null;",'''let qaSpecialProbe=null;
function qaCommanderProbe(){
 const boss=qaNeutralBoss,lane=boss.lane;
 const spawn=(type,x)=>{
  const before=new Set(units);
  if(!spawnSelectedHero(type,lane,x))throw Error('spawn failed');
  const unit=units.find(u=>!before.has(u)&&u.heroType===type);
  if(!unit)throw Error('unit missing');
  unit.x=x;
  return unit;
 };
 const target=spawn('af37_kilicli_asker',boss.x-.055);
 target.hp=target.maxHp=1000;
 const member=spawn('af37_cuce_savasci',boss.x-.10);
 member.team='enemy';member.hp=member.maxHp-15;qaOwner.set(member,{team:'B',seat:2});
 const commander=af332B.enemy,old=commander.hero;
 commander.hero='alayna';
 try {
  af327DealDamage(boss,25,{team:'ally',kind:'spell'});
  const bossStart=boss.hp,memberStart=member.hp,hitStart=target.hp;
  boss._afp355Hits=0;member._afp355Hits=0;
  const hitHp=[];
  for(let i=0;i<4;i++){af323ApplyHit(boss,target,3);hitHp.push(target.hp);}
  const afterBoss=target.hp;
  for(let i=0;i<4;i++)af323ApplyHit(member,target,3);
  return {bossStart,bossAfter:boss.hp,memberStart,memberAfter:member.hp,hitStart,afterBoss,hitHp,
    afterMember:target.hp,bossProc:boss._afp355Hits,memberProc:member._afp355Hits,commander:commander.hero,
    marked:!!window.h10OwnQA,heals:qaBossHeals.slice()};
 } finally {commander.hero=old;}
}
''')
swap("window.__h10Probe={\n specialSetup:", "window.__h10Probe={\n commanderProbe:qaCommanderProbe,\n specialSetup:")
swap("key=next(k for k in patches if k.startswith",'''if os.getenv('QA_HEAL_LEGACY')!='1':
 old=b"const baseResult=afp355PreviousOnHit.apply(this,arguments);"
 patches[old]=old+b"if(window.h10OwnQA&&u===qaNeutralBoss)return baseResult;"
key=next(k for k in patches if k.startswith''')
swap("   if os.getenv('QA_SPECIAL_SIDE'):",'''   if os.getenv('QA_CONTROL_HEAL')=='1':
    result=p.evaluate('window.__h10Probe.commanderProbe()')
    result.update(width=width,pageErrors=errors)
    (out/'COMMANDER.json').write_text(json.dumps(result,indent=2)+'\\n')
    p.screenshot(path=str(out/'hits.png'))
    assert not errors and all(a>b for a,b in zip([result['hitStart']]+result['hitHp'],result['hitHp']))
    assert result['afterMember']<result['afterBoss'] and result['memberAfter']>result['memberStart'] and result['memberProc']==4,result
    if end_variant=='solo':
     assert result['bossAfter']==result['bossStart']+8 and result['bossProc']==4 and not result['marked'],result
    else:
     assert result['bossAfter']==result['bossStart'] and result['bossProc']==0 and result['marked'],result
    relay.stdin.write('end\\n');relay.stdin.flush();assert relay.wait(timeout=10)==0
    b.close()
    sys.exit(0)
   if os.getenv('QA_SPECIAL_SIDE'):''')
(here/'browser.py').write_text(s)
