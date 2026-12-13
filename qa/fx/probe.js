window.fxInit=()=>{
 resize(true);window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;window.__afSeed=326;
 startGame('arena');cancelAnimationFrame(af316Raf);
 return [Object.keys(AF332_SPELLS),PREP_HERO_TYPES,['fire','slam','drain','lightning','roots','berserk','poison','stalk']];
};
window.fxRun=(kind,ids,mode="arena")=>{
 const sheet=document.createElement('canvas');sheet.width=960;sheet.height=ids.length*88;
 const g=sheet.getContext('2d'),rows=[];
 for(const [i,id] of ids.entries()){
  playing=true;battlePaused=false;gameMode=mode;gameSpeed=1;elapsed=10;af330State=326;
  af285ResetBattleEffects();af323Shots=[];af323Resolved=[];shots=[];particles=[];combatTexts=[];fallenUnits=[];AFX.clear();
  allySharedHP=allyTowerMax;enemySharedHP=TOWER_MAX_HP;af332B={ally:null,enemy:null};
  const sid=kind?'ru_lava':id;
  const make=t=>af332MakeSide(t,AF332_SPELLS[sid].hero,12,t==='enemy'?{abil:2,lv:12}:null,[sid],{[sid]:1});
  af327S=make('ally');af327E=make('enemy');af327E.fx=af327S.fx;af327S.abil[0].cd=af327E.abil[0].cd=0;
  af327E.think=af327E.laneThink=1e6;
  let uid=100;
  function unit(team,x,lane=1,type='af37_kilicli_asker'){
   const h=heroStats(type);
   return {uid:uid++,team,heroType:type,lane,x,hp:500,maxHp:700,level:1,isRoster:true,speed:0,cd:1e5,
    attackPeriod:h.period,mass:h.mass,power:h.power,atk:h.atk,phase:0,dots:{},spawnedAt:1,showLabelUntil:0,
    facingDir:team==='ally'?1:-1,_af285R:Infinity};
  }
  const u=unit('ally',.42,1,kind===1?id:undefined),v=unit('enemy',.52),far=unit('enemy',.79),other=unit('enemy',.52,0);
  units=[u,v,far,other,unit('ally',.36)];
  const frame=(j,x=.5)=>{
   draw(.016);
   const w=kind===0?W*.79:240;
   g.drawImage(canvas,Math.max(0,Math.min(W-w,laneX(x)-w/2))*canvas.width/W,(laneY(1,laneX(x))-61)*canvas.height/H,w*canvas.width/W,88*canvas.height/H,j*240,i*88,240,88);
  };
  const row=[id];rows.push(row);
  if(!kind){
   draw(.016);af327S.armed=0;
   if(af327HandleTap(laneX(.47),-1))throw Error('off-field');
   const tx=laneX(id==='al_clone'?.05:.47);
   af327HandleTap(tx,laneY(1,tx));
   const ev=af327S.events[0];if(!ev||ev.lane!==1||ev.sp.id!==id)throw Error('tap '+id);
   const step=t=>{const dt=t-elapsed;elapsed=t;af327TickSide(af327S,dt);af327TickSide(af327E,dt)};
   frame(0);step(ev.t1-.02);frame(1);step(ev.t1+.06);frame(2);step(ev.t1+.29);frame(3);
   row.push(ev.done,ev.dealt,...[u,v,far,other].map(a=>a.hp));
   if(other.hp!==500||!ev.done)throw Error('lane '+id);
   if(id==='al_clone'&&units.find(a=>a.isBarrier)?.x!==.14)throw Error('placement');
   af327S.abil[0].cd=0;
   if(!af327Cast(0,1,.47,af327S)||!af327Cast(0,1,.53,af327E))throw Error('pair '+id);
   step(elapsed+.12);draw(.016);step(elapsed+.4);draw(.016);
   for(let j=0;j<40;j++)step(elapsed+.5);
   draw(.016);if(af327S.fx.length||af327S.events.length||af327E.events.length)throw Error('cleanup '+id);row.push(af327S.fx.length,af327S.events.length,af327E.events.length);
  }else if(kind===1){
   v.x=u.x+Math.min(.17,unitAttackRange(u)*.9);draw(.016);
   const ok=attack(u,v);elapsed+=.06;af323UpdateShots();frame(0);
   const pending=['mage','afn_el_arabali_topcu','af37_orman_okcu','af37_savas_muhendisi'].includes(id) ? af323Shots.find(s=>s.u===u) : null;
   if(pending){
    elapsed=pending.t1-.001;af323UpdateShots();
    if(v.hp!==500||!af323Shots.includes(pending))throw Error('early '+id);
    elapsed=pending.t1;
   }else elapsed+=.27;
   af323UpdateShots();frame(1);
   if(pending&&(af323Shots.includes(pending)||v.hp>=500))throw Error('late '+id);
   row.push(ok!==false,v.hp,pending?.kind||null);
   u._af285R=0;v.x=.50;far.x=.55;
   if(['af37_alev_muhafizi','af37_dovus_ustasi','af37_kilicli_asker','af37_iskelet_savasci'].includes(id)){
    v.x=.44;v._afTgt=u;units[4].x=.415;
   }
   if(id==='af37_nekromanci')AF285_SOULS.push({team:'enemy',lane:1,x:.5,until:13,claimed:false});
   if(id==='afn_sedef_pervane')far.heroType='mage';
   units[4].hp=250;
   if(id==='af37_iskelet_savasci'){u.hp=0;u.killedBy='enemy';af285Death(u)}
   af285Step(.11);
   row.push(!!af285Def(u),!!(u._af285C||u._af285DeathDone));
   for(let j=0;j<45&&!u._af285C?.done&&!u._af285DeathDone;j++){elapsed+=.04;af285Step(.04)}
   frame(2);u.hp=0;u.killedBy="enemy";af285Death(u);AFX.death(u);units=units.filter(a=>a!==u);elapsed+=.09;frame(3);
  }else{
   Object.assign(v,{isBoss:true,_afpBossArtKey:'test',_afpBossAbility:id,_afpBossNextAbilityAt:9});
   frame(0);af36BossSpecialAttackTick();frame(1);elapsed+=.1;frame(2);elapsed+=.18;frame(3);row.push(u.hp);
  }
  g.fillStyle='white';g.fillText(id,2,i*88+11);
  if(window.__afDrawErrors)throw Error('draw '+id);
 }
 return {rows,pic:sheet.toDataURL('image/jpeg',.9)};
};
