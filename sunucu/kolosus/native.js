// Insert into the battle closure. The referee runs only on a trusted process.
window.afpFourSeat=function(referee,matchId,seed){
 const api=window.AFPOnlineBattleInternal;
 const commander=api.commanderSnapshot();
 api.startOnlineBattle('colossus',seed,commander,matchId,referee?1:2);
 cancelAnimationFrame(af316Raf);
 const context=window.__AFPOnlineContext;
 function read(){
   return {gold,energyCap,goldClock,energyLockTimer,hand:battleHandSlots,queue:battleDeckQueue,
    discard:battleDiscardPile,draws:[...af264AllyDraws],drawCount:battleDrawCount};
 }
 function load(s){
   ({gold,energyCap,goldClock,energyLockTimer,hand:battleHandSlots,queue:battleDeckQueue,
     discard:battleDiscardPile,drawCount:battleDrawCount}=s);
   af264AllyDraws.splice(0,af264AllyDraws.length,...s.draws);
 }
 if(!referee){
   let socket,seq=0,finished=false;
   const send=(cardId,lane,x)=>socket.send(JSON.stringify({type:'play',matchId,seq:seq+1,cardId,lane,x}));
   AFP_LocalMatchAdapter.send=cmd=>{
     if(cmd.type!=='playCard'||finished||socket.readyState!==1)return {ok:false};
     send(cmd.cardId,cmd.lane,cmd.x??.3);
     return {ok:true};
   };
   function connect(url){
     socket=new WebSocket(url);
     socket.onmessage=e=>{
       const m=JSON.parse(e.data);
       
       if(m.matchId!==matchId||finished)return;
       if(m.type==='play_rejected'){window.rejected=m.seq;return}
       if(m.type==='lobby'){if(!m.roster.players[m.seat-1].ready)socket.send(JSON.stringify({type:'ready',matchId}));return}
       const {snapshot,own}=m.state;
       snapshot.snapshotSeq=m.revision;
       if(!api.applyOnlineSnapshot(snapshot,m.revision))return;
       context.fourSeat=m.seat;
       seq=m.lastSeq;
       gold=own.gold;energyCap=own.cap;battleHandSlots=own.hand;
       elapsed=snapshot.elapsed;
       renderBattleRoster();updateHUD();draw(.04);
       const boss=window.__AFPColossusState;
       window.fourState={connected:m.roster.players.map(p=>p.connected),seat:m.seat,seq,revision:m.revision,hp:boss.hp,score:boss.score,
        units:units.map(u=>[u.uid,u.hp]),result:m.result,elapsed};
       if(m.result){
         finished=true;
         const won=m.result.winner==='draw'?null:m.result.winner===m.team;
         endGame(won,'Kolosus',{suppressRewards:true,__onlineAuthoritative:true,__colossusFinal:true});
       }
     };
   }
   return {connect,drop:()=>socket.close(),play(lane){
     window.rejected=null;
     const id=battleHandSlots.find(cardId=>af330ValidateAllyPlay({cardId,lane,x:.38}).ok);
     if(!id)return false;
     return AFP_LocalMatchAdapter.send({type:'playCard',cardId:id,lane,x:.38}).ok;
   }};
 }
 draw=()=>{}; // The trusted referee never renders frames.
 const seats=[null,read()];
 for(let i=2;i<=4;i++){buildBattleDeck();seats[i]=read()}
 load(seats[1]);
 let verdict=null,snapshot,damage=0,targets=0;
 const end=endGame;
 endGame=function(outcome,text,opts){
   if(opts?.__colossusFinal){
     verdict??={winner:outcome===null?'draw':outcome?'A':'B'};
     return;
   }
   return end.apply(this,arguments);
 };
 // Native tick owns seat one's resource clock. Apply the same rules to the other seats.
 function advance(n){
   for(let k=0;k<n&&!verdict;k++){
     const before=elapsed,prior=new Map(units.map(u=>[u,u.hp]));
     tick(last+100);cancelAnimationFrame(af316Raf);
     for(const u of units){
       if(prior.get(u)>u.hp)damage++;
       if(u._afTgt&&u._afTgt.team!==u.team)targets++;
     }
     const dt=elapsed-before;
     seats[1]=read();
     for(let i=2;i<=4;i++){
       load(seats[i]);goldClock+=dt;
       const interval=ENERGY_REGEN_SECONDS/af377EnergyRate();
       if(!battleHandSlots.some(id=>battleCardMap[id]&&energyCost(battleCardMap[id].type)<=gold)&&gold>=energyCap){
         energyLockTimer+=dt;
         if(energyLockTimer>=AF333_TIMING.energy.lockSec){
           energyCap=Math.min(MAX_BATTLE_ENERGY,energyCap+1);gold=Math.min(energyCap,gold+1);energyLockTimer=0;
         }
       }else energyLockTimer=0;
       if(goldClock>=interval){gold=Math.min(energyCap,gold+Math.floor(goldClock/interval));goldClock%=interval}
       energyCap=Math.max(energyCap,af36CapSchedule());af36FillAllyHand();seats[i]=read();
     }
     load(seats[1]);
   }
   snapshot=api.createOnlineSnapshot();
   return {damage,targets,elapsed,verdict,hp:snapshot.colossus?.hp};
 }
 function play(seat,{cardId,lane,x,side}){
   if(verdict)return false;
   load(seats[seat]);
   try{
     const localX=side==='ally'?x:1-x;
     const cmd={type:'playCard',side:'ally',cardId,lane,x:localX};
     const v=af330ValidateAllyPlay(cmd);
     if(!v.ok)return false;
     if(side==='ally')return af330Command(cmd).ok;
     const type=v.card.type,cost=af334CardCost(type,'ally');
     const r=api.applyRemoteCommandRaw({type:'playCard',payload:{heroType:type,lane,x:localX,
       cost,energyAfter:gold-cost,energyCapAfter:energyCap,level:heroLevel(type)}});
     if(r.ok){gold-=cost;cycleBattleCard(cardId)}
     return r.ok;
   }finally{seats[seat]=read();load(seats[1]);snapshot=api.createOnlineSnapshot()}
 }
 function viewFor(i){
   const s=seats[i],v=structuredClone(snapshot);
   // The native receiver mirrors the remote board. Pre-mirror the left team's view.
   if(i<=2){
     const flip=u=>{u.team=u.team==='ally'?'enemy':'ally';u.x=1-u.x;u.speed=-u.speed;u.facingDir=-u.facingDir};
     v.units.forEach(flip);
     [v.allyPortalHp,v.enemyPortalHp]=[v.enemyPortalHp,v.allyPortalHp];
     const b=v.colossus;
     b.x=1-b.x;b.control=-b.control;b.owner=b.owner==='ally'?'enemy':b.owner==='enemy'?'ally':null;
     [b.score.ally,b.score.enemy]=[b.score.enemy,b.score.ally];
   }
   v.enemyEnergy=s.gold;v.enemyEnergyCap=s.energyCap;
   return {snapshot:v,own:{hand:s.hand,gold:s.gold,cap:s.energyCap}};
 }
 return {start:()=>advance(0),advance,play,viewFor,verdict:()=>verdict};
};
