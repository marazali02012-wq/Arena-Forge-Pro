(() => {
  'use strict';
  if (location.hostname !== '127.0.0.1') return;

  let active=null;
  const inPilot=()=>active?.started&&!active.result&&window.__AFPOnlineContext?.matchId===active.roomId;
  const originalCommand=af330CommandRaw;
  af330CommandRaw=function(cmd){
    if (inPilot()) return {ok:false,code:'unsupported_pilot_command'};
    return originalCommand.apply(this,arguments);
  };
  const originalChooseLane=chooseLane;
  chooseLane=function(lane,source,requestedX,resolvedXs){
    if (!inPilot()) return originalChooseLane.apply(this,arguments);
    if (source!=='drag' || !Number.isFinite(requestedX)) return false;
    try {
      active.wire.client.play(selectedBattleCardId,lane,requestedX);
      selectedBattleCardId=null;
      selectedBattleSlot=null;
      selectedBattleType=null;
      return true;
    } catch { return false; }
  };

  const opposite=team=>team==='ally'?'enemy':team==='enemy'?'ally':null;
  function project(view){
    const o=view.objective;
    return {
      matchId:view.roomId,snapshotSeq:view.tick+1,elapsed:view.tick*.04,
      allyPortalHp:enemyHP,enemyPortalHp:allyTowerHP,
      enemyEnergy:view.own.gold,enemyEnergyCap:view.own.energyCap,
      units:view.units.map(u=>{
        const id=/^spawn-(\d+)-(\d+)$/.exec(u.unitId);
        if (!id) throw Error('bad_unit_id');
        return {uid:Number(id[1])*64+Number(id[2])+1,type:u.heroType,
          x:1-u.x,lane:u.lane,hp:u.hp,maxHp:u.maxHp,team:opposite(u.team),
          isRoster:true,level:u.level,facingDir:u.team==='ally'?-1:1,
          cd:u.cd,_af290WindEnd:u.windEnd};
      }),
      colossus:{...o,x:1-o.x,control:-o.control,owner:opposite(o.owner),
        score:{ally:o.score.enemy,enemy:o.score.ally}}
    };
  }

  function render(match,view){
    if (!match.started){
      const engine=window.AFPOnlineBattleInternal;
      const opponent={...engine.commanderSnapshot(),netRev:75,userId:null};
      engine.startOnlineBattle('colossus',match.seed,opponent,view.roomId,2);
      match.started=true;
      window.__AFPOnlineContext.teamSeat=view.seat;
      battleDeckQueue=[];battleDiscardPile=[];af264AllyDraws.length=0;
    }
    if (view.tick!==match.lastTick || view.sequence!==match.lastSequence){
      const next=view.own.hand.map(card=>card.id);
      const handChanged=JSON.stringify(next)!==JSON.stringify(battleHandSlots);
      battleCardMap=Object.fromEntries(view.own.hand.map((card,i)=>[card.id,{...card,slotIndex:i}]));
      battleHandSlots=next;
      const snapshot=project(view);
      // A command can replace state at the current tick without advancing the clock.
      snapshot.snapshotSeq=++match.frame;
      window.AFPOnlineBattleInternal.applyOnlineSnapshot(snapshot);
      const boss=window.__AFPColossusState;
      if (boss.hp<boss.maxHp)match.bossDamaged=true;
      if (handChanged) renderBattleRoster();
      match.lastTick=view.tick;
      match.lastSequence=view.sequence;
    }
    if (view.result&&!match.result){
      match.result=view.result;
      window.AFPOnlineBattleInternal.finishAuthoritativeResult(view.result.outcome,
        'Kolosus takım maçı tamamlandı.',{state:'confirmed',reason:'objective'});
    }
  }

  window.AFPColossusGameViewQA=Object.freeze({
    start({endpoint,token,roomId,seat,seed,deck}){
      const target=new URL(endpoint);
      if (active || playing || target.protocol!=='ws:' || target.hostname!=='127.0.0.1')
        throw Error('four_seat_qa_only');
      const match={started:false,result:null,roomId,seed,frame:0,error:null,rejoins:0,terminalFrames:0};
      const wire=new window.AFPColossusTeamWireQA({endpoint,token,roomId,seat,onEvent(f){
        if (f.type==='matched') wire.client.ready();
        if (f.type==='state'&&f.state.phase==='setup'&&!match.configured){
          match.configured=true;
          wire.client.setup(deck);
        }
        if (f.type==='rejoined')match.rejoins++;
        if (f.type==='battle_end')match.terminalFrames++;
        if (f.type==='wire_error'||f.type==='command_rejected')match.error=f.code||f.type;
        if (f.type==='wire_close'&&match.started&&!match.result&&!match.error)
          setTimeout(()=>wire.connect({resume:true}),200);
        const view=wire.client.view();
        if (view&&!match.result) render(match,view);
      }});
      match.wire=wire;
      active=match;
      wire.connect();
    },
    status(){
      if(!active) return null;
      const view=active.wire.client.view();
      return {view,error:active.error,rejoins:active.rejoins,terminalFrames:active.terminalFrames,bossDamaged:!!active.bossDamaged,playing,
        engineUnits:units.map(u=>({heroType:u.heroType,team:u.team,lane:u.lane,x:u.x,hp:u.hp}))};
    }
  });
})();
