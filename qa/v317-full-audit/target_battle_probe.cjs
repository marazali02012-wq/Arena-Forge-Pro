'use strict';

// Paired captures on the actual target paths of the combined G05–G08 candidate.
const cases = [
  [740, 1, 'g05'], [800, 0, 'g06'], [800, 2, 'g07'],
  [740, 1, 'g08-echo'], [800, 1, 'g08-guild']
];
const denseCases = [[740, 0, 'dense'], [800, 2, 'dense']];
const depthCases = [[800, 1, 'depth']];
const begin = `function modeFor(scenario){return scenario==='g08-echo'?'echo':scenario==='g08-guild'||scenario==='depth'?'boss':'arena';}`;
const setup = `
 let numberRows=[];
 let depth=false,bodyLayers=[],queued=[];
 const originalPush=AF321.push;
 AF321.push=function(K,...args){if(depth)queued.push(K.name);return originalPush.call(this,K,...args);};
 const originalAtlas=afpColossusDrawAtlasV36074;
 afpColossusDrawAtlasV36074=function(...args){
   const drawn=originalAtlas.apply(this,args);
   if(depth&&drawn)bodyLayers.push('Taş Kolosus');
   return drawn;
 };
 const numberSlot=af310UpperDamageSlot;
 af310UpperDamageSlot=function(text,base,used,size,...args){
   const placed=numberSlot.call(this,text,base,used,size,...args);
   if(/^[+−-]\\d+$/.test(text.text)){
     const half=ctx.measureText(text.text).width*.5+2;
     const overlaps=(l,t,r,b)=>placed&&placed.x+half>l&&placed.x-half<r&&placed.y+2>t&&placed.y-size-2<b;
     const health=afV320HealthRects.some(({l,t,r,b})=>overlaps(l,t,r,b));
     const heads=actors.some(u=>{
       const v=u._vis,st=u._af321;
       if(!v||u.hp<=0||!st?.K||!st.V)return false;
       const h=st.K.rig.hd,[lx,ly]=AF321.apply(st.M,AF321.BONES.HEAD*6,h[0],h[1]);
       const x=st.V[0]*lx+st.V[4],y=st.V[3]*ly+st.V[5];
       return overlaps(x-v.px*.16,y-v.px*.17,x+v.px*.16,y+v.px*.17);
     });
     numberRows.push({shown:!!placed,health,heads});
   }
   return placed;
 };
 function setupTargets(lane, scenario){
   function single(id,team,x){
     const s=heroStats(id);
     if(!(s?.hp>0))throw Error('missing roster stats: '+id);
     const u={heroType:id,team,lane,x,hp:s.hp,maxHp:s.hp,speed:s.speed*(team==='ally'?1:-1),
       atk:s.atk,mass:s.mass,power:s.power,cd:.5,attackPeriod:s.period,phase:.2,
       facingDir:team==='ally'?1:-1,level:s.level,isRoster:true,spawnedAt:elapsed};
     units.push(u);af264Start(u);actors.push(u);return u;
   }
   const edge=scenario.startsWith('g08');
   if(scenario==='depth'){
     depth=true;
     const rear=single('af37_agir_zirhli','ally',.45),front=single('af37_kilicli_asker','ally',.525);
     window.__AFPColossusPvEContext={active:true,stage:1};
     if(!af36ForceBoss())throw Error('solo Colossus boss not spawned');
     const boss=units.find(u=>u.isBoss&&u.team==='enemy');
     if(!boss||!['idle','walk','hurt','attack'].every(afpColossusAtlasImageV36074))throw Error('Colossus battle art unavailable');
     boss.x=.56;boss.lane=lane;boss.speed=0;actors.push(boss);front._afTgt=boss;
     rear.speed=0;front.speed=0;rear._af285R=front._af285R=Infinity;
     return;
   }
   if(scenario==='dense'){
     for(const team of ['ally','enemy'])for(let i=0;i<8;i++){
       const u=single('af37_agir_zirhli',team,(team==='ally'?.73:.81)+i*.007);
       u._af285R=Infinity;u.speed=0;u.cd=.2+i*.04;
     }
     return;
   }
   const id=scenario==='g05'?'afn_toprak_yarici':scenario==='g06'?'af37_orman_okcu':
     scenario==='g07'?'afn_gece_yirticisi':'af37_kilicli_asker';
   window.AFNewMinions.preload(id,true);
   const u=single(id,'ally',edge?.995:scenario==='g05'?.44:.25);
   const v=single('af37_agir_zirhli','enemy',edge?.967:scenario==='g05'?.54:.59);
   v._af285R=Infinity;
   if(scenario!=='g05'&&scenario!=='g06')u._af285R=Infinity;
   if(edge){
     v.speed=0;u.speed=0;u.hp=1;
     if(scenario==='g08-echo'&&af203Run)af203Run.waiting=true;
     if(scenario==='g08-guild')window.__AFPGuildRaidBattleContext={active:true,bossSpawned:true,nextWaveAt:Infinity};
     if(af285Dmg(v,u,v.atk,true)<=0||u.hp>0)throw Error('portal-edge hit failed');
   }
 }
 const flush=AF321.flush;
 let queuedGripFallbacks=0;
 function drawTargetTick(scenario){
   numberRows=[];
   if(scenario==='depth'){
     bodyLayers=[];queued=[];
     if(!AF321.hasGL())throw Error('G03 software WebGL test context unavailable');
     af321Mode='gl';
     AF321.flush=function(...args){const result=flush.call(this,...args);if(result)bodyLayers.push(...queued.splice(0));return result;};
   }
   if(scenario==='g06'&&actors.some(u=>u.heroType==='af37_orman_okcu'&&
       ((u._af290WindEnd>elapsed&&u._af290WindEnd>u._af290WindAt)||u._af285S===1||u._af285S===2))){
     if(!AF321.hasGL())throw Error('G06 software WebGL test context unavailable');
     af321Mode='gl';
     AF321.flush=function(...args){if(AF321.queueLength()){queuedGripFallbacks++;return false;}return flush.call(this,...args);};
   }
 }
`;
module.exports = { cases, denseCases, depthCases, begin, setup };
