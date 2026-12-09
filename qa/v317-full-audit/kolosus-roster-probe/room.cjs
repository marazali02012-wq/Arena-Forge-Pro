'use strict';
// Fixture only. id must come from authenticated transport, never a gameplay payload.
function createFourSeatRoom(){
  const roster=new Map(), teams=['A','B','A','B']; let phase='lobby', serial=0;
  const no=code=>({ok:false,code});
  const ok=p=>({ok:true,seat:p.seat,team:p.team,generation:p.generation,phase});
  const lookup=(id,g)=>{
    const p=roster.get(id);
    return !p?no('unknown_player'):p.generation!==g?no('stale_generation'):{ok:true,p};
  };
  return {
    join(id){
      if(typeof id!=='string'||!id.length||id.length>128||id!==id.trim())return no('invalid_player');
      const old=roster.get(id);if(old)return no(old.connected?'already_connected':'reconnect_required');
      if(roster.size===4)return no('room_full');
      const p={seat:roster.size+1,team:teams[roster.size],generation:++serial,connected:true,ready:false};
      roster.set(id,p);return ok(p);
    },
    ready(id,g){
      const r=lookup(id,g);if(!r.ok)return r;const p=r.p;
      if(!p.connected)return no('disconnected');
      if(phase!=='lobby')return no('not_lobby');
      p.ready=true;
      if(roster.size===4&&[...roster.values()].every(x=>x.connected&&x.ready))phase='started';
      return ok(p);
    },
    disconnect(id,g){
      const r=lookup(id,g);if(!r.ok)return r;const p=r.p;
      if(!p.connected)return no('disconnected');
      p.connected=false;if(phase==='lobby')p.ready=false;return {ok:true,phase};
    },
    reconnect(id,g){
      const r=lookup(id,g);if(!r.ok)return r;const p=r.p;
      if(p.connected)return no('already_connected');
      p.generation=++serial;p.connected=true;return ok(p);
    },
    checkConnection(id,g){
      const r=lookup(id,g);
      if(!r.ok)return r;
      const {seat,team,connected}=r.p;
      return connected?{ok:true,seat,team}:no('disconnected');
    },
    snapshot(){
      return {phase,players:[...roster].map(([id,{seat,team,connected,ready}])=>({id,seat,team,connected,ready}))};
    }
  };
}
module.exports={createFourSeatRoom};
