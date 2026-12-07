from pathlib import Path
import hashlib,sys
s=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(s).hexdigest()=='4bfdb27aaf2c4daf420a9ccfdca078368d1282ceea5f438ca4cbb463b3b588cd'
def rep(a,b):
 global s
 a,b=a.encode(),b.encode()
 assert s.count(a)==1,(a,s.count(a))
 s=s.replace(a,b)
rep("function af329BuildDeck(rng){", """function afHeroicFairBot(){
 const n=window.__AFPOnlineContext;
 return !(n?.active&&!n.localBot)&&(gameMode==='flag'||(gameMode==='duel'&&(af35MatchKind==='ranked'||window.__AFPDisguisedArena)));
}
function afHeroicFairDraft(){
 const cups=afEffCups();
 return PREP_HERO_TYPES.filter(t=>{
  const h=HERO_INFO[t];if(!h||AF3406_RETIRED_CARD_IDS.has(t))return false;
  const lo={Platin:1500,Efsanevi:600,Epik:150}[h.rarity]||0;
  return cups>=lo;
 });
}
function af329BuildDeck(rng){""")
rep("const pool=(window.__AFPDisguisedMatchActive ? (selected.length>=8?selected:af372BotPool(rng)) : (selected.length>=8?selected:PREP_HERO_TYPES.filter(t=>HERO_INFO[t]))).slice();",
    "const pool=(afHeroicFairBot()?afHeroicFairDraft():(selected.length>=8?selected:PREP_HERO_TYPES.filter(t=>HERO_INFO[t]))).slice();")
rep("foe:{energy:gold,cap:energyCap,portals:allyTowerHP.slice(),portalMax:allyTowerMax},",
    "foe:{portals:allyTowerHP.slice(),portalMax:allyTowerMax},")
rep("role:u.heroType?af329Role(u.heroType):'minion',atk:u.atk,", 
    "role:u.heroType?af329Role(u.heroType):'minion',atk:u.atk,") # visible roles; no private deck access
# Use level bracket already determined at match start. Opponent draw must not copy the player's per-card upgrades.
old=b'af329.pve?af329.lv:heroLevel(card.type)'
assert s.count(old)==3
s=s.replace(old,b'(af329.pve||afHeroicFairBot())?af329.lv:heroLevel(card.type)')
rep("if(def.defScore>floor+(af329.plan==='defensive'?0:af329.plan==='aggressive'?7:3)){mode='defend';target=def;}}",
    """if((afHeroicFairBot()&&def.atPortal>0&&def.threat>def.force*1.15)||def.defScore>floor+(af329.plan==='defensive'?0:af329.plan==='aggressive'?7:3)){mode='defend';target=def;}}""")
rep("if(af329.diff!=='easy')s+=af281CounterCard(c,target,top);",
    """if(af329.diff!=='easy')s+=af281CounterCard(c,target,top);
  if(afHeroicFairBot()&&mode==='defend'&&target.atPortal>0&&target.mine.length===0){
   // A body first: ranged support without a front line should stay behind the defensive recruit.
   if(r==='tank'||r==='bruiser')s+=2.2;
   if(r==='support')s-=1.4;
  }""")
rep("if(rangedBack&&af264RearCard(card.type))score+=3.2;",
    "if(rangedBack&&af264RearCard(card.type))score+=3.2;") # retain existing counter roles
rep("const minDeployGap=af329.diff==='easy'?7.5:af329.diff==='hard'?5.8:6.5; if(elapsed<4.0)return;",
    """const fair=afHeroicFairBot();
 const minDeployGap=af329.diff==='easy'?7.5:af329.diff==='hard'?5.8:6.5;
 if(!fair&&elapsed<4)return;""")
rep("const playable=af329.hand.some(c=>energyCost(c.type)<=enemyEnergy),atCap=enemyEnergy>=enemyEnergyCap;",
    "const playable=af329.hand.some(c=>af334CardCost(c.type,'enemy')<=enemyEnergy),atCap=enemyEnergy>=enemyEnergyCap;")
rep("if(af329.lockT>=6){enemyEnergyCap=", "if(af329.lockT>=(fair?AF333_TIMING.energy.lockSec:6)){enemyEnergyCap=")
rep(""" if(elapsed-af329.lastDeployAt<minDeployGap)return;
 const D=AF329_DIFF[af329.diff];af329.think=D.think[0]+af329.rng()*(D.think[1]-D.think[0]);
 const cmd=af329Decide(af329View());if(!cmd)return;
 let r=AFP_LocalMatchAdapter.send(Object.assign({side:'enemy'},cmd));if(!r.ok)r.reason=r.msg;
 if(!r.ok&&r.reason==='yer yok')for(const x of [.6,.75,.9]){if(Math.abs(x-cmd.x)<.02)continue;r=af329Command(Object.assign({},cmd,{x}));if(r.ok){cmd.x=x;break;}}""",""" const gap=elapsed-af329.lastDeployAt;
 if(gap<(fair?.85:minDeployGap))return;
 const D=AF329_DIFF[af329.diff];af329.think=D.think[0]+af329.rng()*(D.think[1]-D.think[0]);
 const cmd=af329Decide(af329View());if(!cmd)return;
 // Brief counter-response when a visible push threatens a portal; otherwise hold and regroup.
 if(fair&&gap<(cmd.mode==='defend'?1.15:2.35))return;
 let r=AFP_LocalMatchAdapter.send(Object.assign({side:'enemy'},cmd));if(!r.ok)r.reason=r.msg;
 if(!r.ok&&r.reason==='yer yok')for(const x of [.6,.75,.9]){if(Math.abs(x-cmd.x)<.02)continue;r=AFP_LocalMatchAdapter.send(Object.assign({side:'enemy'},cmd,{x}));if(r.ok){cmd.x=x;break;}}""")
rep("if(af327Cast(slot,target.l,wx,side)){side.save=null;return;}",
    """if(afHeroicFairBot()&&side.team==='enemy'&&af329){
   // Use the same command log, cooldown, targeting and mana checks as the player.
   if(AFP_LocalMatchAdapter.send({side:'enemy',type:'castAbility',slot,lane:target.l,x:wx}).ok){side.save=null;return;}
  }else if(af327Cast(slot,target.l,wx,side)){side.save=null;return;}""")
rep("}else if(id==='arena'&&disguise&&window.AFPOnlineBattleInternal", "}else if(id==='arena'&&window.AFPOnlineBattleInternal")
rep("""$('enemyPlayerName').textContent='RAKİP · '+(dz&&dz.name?String(dz.name).slice(0,18).toLocaleUpperCase('tr-TR')+' · ':'')+AF332_HEROES[ehero].name.toLocaleUpperCase('tr-TR');} /* v3.60.71: rakip etiketinde BOT yazmaz; otomatik eşleşen rakip çevrim içi rakiple aynı biçimde görünür */""",
    """$('enemyPlayerName').textContent=(window.__AFPMatchOpponent==='bot'?'BOT · ':'RAKİP · ')+AF332_HEROES[ehero].name.toLocaleUpperCase('tr-TR');} /* Yerel bot kimliği gerçek oyuncu gibi gizlenmez. */""")
rep(" const alive=lanes.filter(L=>L.myPortal>0),viable=lanes.filter(L=>L.foePortal>0&&L.myPortal>0);",
    """ const flagMode=afHeroicFairBot()&&gameMode==='flag'&&af36Run.flags;
 const alive=flagMode?lanes:lanes.filter(L=>L.myPortal>0),viable=flagMode?lanes:lanes.filter(L=>L.foePortal>0&&L.myPortal>0);""")
rep(" if(!target){\n  const pool=(viable.length?viable:alive).map(L=>{",
    """ if(flagMode){
  const flags=af36Run.flags;
  const scored=lanes.map(L=>{
   const inCenter=u=>Math.abs(u.x-.5)<=AF36_FLAG_ZONE;
   const ours=L.mine.filter(inCenter).length,theirs=L.foes.filter(inCenter).length;
   const arriving=L.mine.filter(u=>u.x>.5&&u.x<.71).length;
   const owner=flags.owner[L.l],cap=flags.cap[L.l]||0;
   // Neutral banners and exposed enemy banners can be seized quickly. Reinforce our
   // threatened banner rather than chasing a unit already past the capture point.
   const pressure=owner==='enemy'?16:owner==='ally'?(theirs>ours?20:-24):24;
   const support=theirs||owner==='enemy'?Math.min(3,ours)*4:-ours*4;
   const score=pressure+support-(theirs*8)+Math.max(0,-cap)*(owner!==null?4:30)-arriving*6+(L.l!==af329.lastLane?5:0);
   return {L,score,contested:theirs>0};
  }).sort((a,b)=>b.score-a.score||a.L.l-b.L.l);
  target=scored[0].L;mode=scored[0].contested?'defend':'attack';urgent=true;
 }
 if(!target){
  const pool=(viable.length?viable:alive).map(L=>{""")
rep("if(r==='support')s+=(target.hurt?3.2:target.mine.length>=2?1.8:-1.2)+(target.foes.length?1.2:0);",
    """if(r==='support')s+=(target.hurt?3.2:target.mine.length>=2?1.8:-1.2)+(target.foes.length?1.2:0);
  if(flagMode&&target.mine.length<2){
   if(r==='skirmisher'||r==='bruiser')s+=2.3;
   if(r==='support')s-=2;
   s+=(2-c.cost)*.75;
  }""")
rep(" if(af264RearCard(card.type)){\n  const back=target.foes",
    """ if(flagMode)x=card.role==='ranged'||card.role==='support'?.70:.63;
 if(!flagMode&&af264RearCard(card.type)){
  const back=target.foes""")
rep("think:1.2,lockT:0,lastDeployAt:-99,plan:", "think:afHeroicFairBot()?.66+rng()*.24:1.2,lockT:0,lastDeployAt:-99,plan:")
Path(sys.argv[2]).write_bytes(s)
