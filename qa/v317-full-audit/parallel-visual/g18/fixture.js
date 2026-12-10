window.qaG18=(()=>{
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf)};
 const make=(type,team,lane,x)=>{
  const st=heroStats(type);
  return {uid:702,heroType:type,team,lane,x,hp:3000,maxHp:3000,atk:st.atk,cd:.22,attackPeriod:st.period,isRoster:true,speed:0,power:st.power,mass:st.mass,dots:{},showLabelUntil:0,spawnedAt:-20,facingDir:team==='ally'?1:-1,_af285R:10.2};
 };
 let events=[],originalText=ctx.fillText, originalHero=drawHero;
 ctx.fillText=function(s,x,y,...rest){if(['ÜST','ORTA','ALT','ÖN SINIR'].includes(s))events.push([s,x,y]); return originalText.call(this,s,x,y,...rest)};
 drawHero=function(u){if(u.uid===702)events.push(['body',u.team,u.lane]);return originalHero(u)};
 function fixedRng(){let seed=8434;Math.random=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296)}
 function coords(x,y){const r=canvas.getBoundingClientRect();return {clientX:r.left+r.width*x/W,clientY:r.top+r.height*y/H}}
 return {
  start(force){fixedRng();window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;
   try{startGame('arena')}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false}stop();
   if(force){window.__AF321_FORCE_2D=true;af321Mode='2d'}
  },
  ready(){draw(0);stop();return window.__AFPBattleSceneArtReady===true},
  setup(team,lane,active){
   stop();elapsed=12;last=performance.now();lastPresentedFrame=last;af285ResetBattleEffects();AFX.clear();fallenUnits=[];shots=[];af323Shots=[];af323Resolved=[];combatTexts=[];
   af330SeedRng(8434);fixedRng();
   const id=battleHandSlots[0],type='archer'; if(!battleCardMap[id])throw Error('missing card');
   battleCardMap[id].type=type;gold=10;updateHUD();renderBattleRoster();
   const at=laneX(.035)+46;
   units=team?[make('af37_tas_devi',team,lane,(at-W*.08)/(W*.84))]:[];
   const selectedX=laneX(.31);
   afBattleDragState=active?{moved:true,preview:false,cardId:id,type,...coords(selectedX,laneY(lane,selectedX)),ghostUnits:[]}:null;
   const samples=[];
   for(let i=0;i<3;i++)for(const pct of [.12,.31,.50,.57,.78]){
    const x=laneX(pct), dto={type,cardId:id,...coords(x,laneY(i,x))};
    samples.push(afBattleResolveGhostPlacement(dto));
   }
   for(const [x,y] of [[0,0],[W/2,H-1]]) samples.push(afBattleResolveGhostPlacement({type,cardId:id,...coords(x,y)}));
   events=[];draw(0);stop();
   return {W,H,width:canvas.width,height:canvas.height,card:[id,type,af334CardCost(type,'ally'),gold],mode:af321Mode,hasGL:AF321.hasGL(),glError:AF321.diag.glError??null,events:events.slice(),samples,hand:battleHandSlots.slice(),energy:document.querySelector('#gold').textContent,portal:[allySharedHP,enemySharedHP],err:window.__afLastDrawError??null};
  },
  release(legal){
   const d=afBattleDragState, before={gold,deployed:matchStats.deployed||0,count:units.length};
   if(!d)throw Error('drag missing');d.pointerId=37;
   const pt=legal?coords(laneX(.31),laneY(2,laneX(.31))):coords(0,0);
   afBattleDragFinish({pointerId:37,...pt},false);stop();
   return {before,after:{gold,deployed:matchStats.deployed||0,count:units.length,ended:!afBattleDragState,unit:units.length>before.count?[units.at(-1).heroType,units.at(-1).lane,units.at(-1).x]:null}};
  },
  pixels(){return canvas.toDataURL()}
 };
})();
