"""Exercise team healing in the native fight loop without equipping a live player."""
from pathlib import Path
here=Path(__file__).resolve().parent
s=(here.parent/'kolosus-basic-parity'/'browser.py').read_text()
def swap(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b)

swap("window.__h10Probe={\n basicSetup:",'''let qaSupport=null;
window.__h10Probe={
 supportSetup:({method,side})=>{
  const boss=qaNeutralBoss,l=boss.lane,team=side==='A'?'ally':'enemy',d=side==='A'?-1:1;
  function card(type,x,team,slot){
   const prev=new Set(units);
   if(!spawnSelectedHero(type,l,.35))throw Error('support fixture spawn failed');
   const u=units.find(u=>!prev.has(u)&&u.heroType===type);
   if(!u)throw Error('support unit absent');
   u.x=x;u.lane=l;u.team=team;u.speed=0;u.cd=999;
   if(slot)qaOwner.set(u,{team:side,seat:slot});
   return u;
  }
  const healer=method==='card'?card('af37_isik_sifacisi',boss.x+d*.045,team,side==='A'?1:2):null;
  const friend=card('af37_kilicli_asker',boss.x+d*.13,team,side==='A'?3:4);
  const opponent=card('af37_kilicli_asker',boss.x-d*.12,team==='ally'?'enemy':'ally',0);
  af327DealDamage(boss,196,{team:'ally',kind:'spell'});
  friend.hp=friend.maxHp*.55;opponent.hp=opponent.maxHp*.55;
  boss.cd=999;boss._afpBossNextAbilityAt=elapsed+99;
  for(const side of [af327S,af327E])if(side)side.think=99;
  const init={boss:boss.hp,friend:friend.hp,opponent:opponent.hp,friendMax:friend.maxHp,t:elapsed};
  qaSupport={healer,friend,opponent,boss,init};
  if(healer){
   const plan=AF285_DEFS[healer.heroType].plan(healer)?.t;
   init.target=plan===boss?'boss':plan===friend?'friend':'other';
  }else{
   const state=team==='ally'?af327S:af327E;
   const sp=AF332_SPELLS.te_circle;
   state.abil[0]={...state.abil[0],sp,lv:1,cd:0};
   init.accepted=af327Cast(0,l,boss.x,state);
   if(!init.accepted)throw Error('native cast rejected');
  }
  return init;
 },
 supportRead:()=>{
  const f=qaSupport;return {t:elapsed,boss:f.boss.hp,friend:f.friend.hp,opponent:f.opponent.hp,
    casts:f.healer?f.healer._af285N||0:null,heals:qaBossHeals.slice()};
 },
 basicSetup:''')
swap("key=next(k for k in patches if k.startswith",'''if os.getenv('QA_SUPPORT_LEGACY')!='1':
 patches.update({
  b"return units.filter(v=>v!==u&&v.team===u.team&&v.lane===u.lane&&v.hp>0&&!v.isBarrier&&!v.isCommander&&":
  b"return units.filter(v=>v!==u&&!(window.h10OwnQA&&v===qaNeutralBoss)&&v.team===u.team&&v.lane===u.lane&&v.hp>0&&!v.isBarrier&&!v.isCommander&&",
  b"const sp=ev.sp,lane=ev.lane,side=ev.side||af327S,list=units.filter(e=>e.team===team&&e.hp>0&&e.lane===lane);":
  b"const sp=ev.sp,lane=ev.lane,side=ev.side||af327S,list=units.filter(e=>!(window.h10OwnQA&&e===qaNeutralBoss&&team===side.team)&&e.team===team&&e.hp>0&&e.lane===lane);",
 })
key=next(k for k in patches if k.startswith''')
swap("   if os.getenv('QA_BASIC_SIDE'):",'''   if os.getenv('QA_SUPPORT_METHOD'):
    method=os.environ['QA_SUPPORT_METHOD'];side=os.environ.get('QA_SUPPORT_SIDE','B')
    setup=p.evaluate('o=>window.__h10Probe.supportSetup(o)',dict(method=method,side=side))
    p.screenshot(path=str(out/'injured.png'))
    duration=3.2 if method=='card' else 1.1
    deadline=time.monotonic()+20;visual=False
    while True:
     end=p.evaluate('window.__h10Probe.supportRead()')
     if not visual and (end['boss']>setup['boss'] or end['friend']>setup['friend']):
      p.screenshot(path=str(out/'cast.png'));visual=True
     if end['t']-setup['t']>=duration:break
     assert time.monotonic()<deadline,'support clock stalled'
     p.wait_for_timeout(60)
    row=dict(side=side,method=method,width=width,setup=setup,end=end,pageErrors=errors)
    (out/'SUPPORT.json').write_text(json.dumps(row,indent=2)+'\\n')
    assert not errors and end['opponent']==setup['opponent'],row
    if end_variant=='solo':
     assert end['boss']>setup['boss'],row
    else:
     assert setup['boss']==end['boss'] and not end['heals'] and end['friend']>setup['friend'],row
     if method=='card':assert setup['target']=='friend' and end['casts']==1,row
    relay.stdin.write('end\\n');relay.stdin.flush();assert relay.wait(timeout=10)==0
    b.close()
    sys.exit(0)
   if os.getenv('QA_BASIC_SIDE'):''')
(here/'browser.py').write_text(s)
