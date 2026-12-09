'use strict';

// Isolated match-core candidate. Only the trusted game simulation may call
// applyServerFrame. Nothing here opens a queue, awards loot or validates packets.
function createMatchState(room,{maxHp}={}){
  if(!Number.isSafeInteger(maxHp)||maxHp<=0)throw new RangeError('positive integer maxHp required');
  if(!room||typeof room.snapshot!=='function')throw new TypeError('room snapshot required');
  let phase='waiting',tick=0,bossHp=maxHp,defeatedAtTick=null,seats=[];
  const no=code=>({ok:false,code});
  function read(){
    return {phase,tick,bossHp,maxHp,defeatedAtTick,seats:seats.map(p=>({...p}))};
  }
  function start(){
    if(phase!=='waiting')return no('already_started');
    const state=room.snapshot(),p=state.players;
    if(state.phase!=='started'||!Array.isArray(p)||p.length!==4||
       p.some(x=>!x.connected||!x.ready))return no('room_not_started');
    const numbers=new Set(p.map(x=>x.seat));
    if(numbers.size!==4||[1,2,3,4].some(x=>!numbers.has(x))||
      p.filter(x=>x.team==='A').length!==2||p.filter(x=>x.team==='B').length!==2)return no('invalid_roster');
    seats=p.map(({seat,team})=>({seat,team})).sort((a,b)=>a.seat-b.seat);
    phase='active';
    return {ok:true,...read()};
  }
  function applyServerFrame(nextTick,hits){
    if(phase!=='active')return no('not_active');
    if(!Number.isSafeInteger(nextTick)||nextTick!==tick+1)return no('invalid_tick');
    if(!Array.isArray(hits))return no('invalid_frame');
    let nextHp=bossHp;
    for(const h of hits){
      if(!h||!seats.some(p=>p.seat===h.seat)||!Number.isSafeInteger(h.damage)||h.damage<=0)return no('invalid_hit');
      nextHp=Math.max(0,nextHp-h.damage);
    }
    bossHp=nextHp;tick=nextTick;
    if(bossHp===0){phase='boss_defeated';defeatedAtTick=tick;}
    return {ok:true,...read()};
  }
  return {start,read,applyServerFrame};
}

module.exports={createMatchState};
