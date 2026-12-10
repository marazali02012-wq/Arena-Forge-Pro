window.qaArt=(()=>{
 function stop(){if(af316Raf)cancelAnimationFrame(af316Raf)}
 function unit(type,team,lane,x,uid){const st=heroStats(type);return {uid,heroType:type,team,lane,x,hp:3000,maxHp:3000,atk:st.atk,cd:.22,attackPeriod:st.period,isRoster:true,speed:0,power:st.power,mass:st.mass,dots:{},showLabelUntil:0,spawnedAt:-20,facingDir:team==='ally'?1:-1,_af285R:10.2}}
 return {
  start(types){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;try{startGame('arena')}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false}stop();for(const type of types){try{AFNewMinions.preload(type,true);af321Ready(type)}catch(_){}}},
  ready(){draw(0);stop();return window.__AFPBattleSceneArtReady===true},
  inspect(type,pair=false){
   stop();elapsed=12;last=performance.now();lastPresentedFrame=last;af285ResetBattleEffects();AFX.clear();fallenUnits=[];shots=[];af323Shots=[];af323Resolved=[];combatTexts=[];
   af330SeedRng(8434);let seed=8434;Math.random=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
   if(!HERO_INFO[type])throw Error('missing '+type);units=[];
   for(let lane=0;lane<3;lane++)if(!pair||lane===1)for(const team of ['ally','enemy'])units.push(unit(type,team,lane,team==='ally'?.36:.65,150+lane*2+(team==='enemy'?1:0)));
   const alive=units.map(u=>{const r=af320Resolve(u),x=laneX(u.x),rig=AF321.RIGS[r.kind];return {team:u.team,lane:u.lane,kind:r.kind,cls:r.cls,px:af320BodyPx(r,u.lane),x,y:laneY(u.lane,x),rig:rig?{body:rig.body,flip:rig.f}:null}});
   draw(0);stop();return {name:HERO_INFO[type].name,W,H,cw:canvas.width,ch:canvas.height,mode:af321Mode,custom:AFNewMinions.has(type),glError:AF321.diag.glError??null,err:window.__afLastDrawError??null,alive,vis:units.map(u=>u._vis&&[u._vis.x,u._vis.y,u._vis.px]),png:canvas.toDataURL('image/png')};
  }
 };
})();
