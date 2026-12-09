'use strict';
// Read-only isolated view relay. Publish is called by the trusted engine, not by sockets.
function createSeatViews(room){
 let current=null;
 const no=code=>({ok:false,code}),int=(x,min,max)=>Number.isSafeInteger(x)&&x>=min&&x<=max;
 function publish(raw,beforeCommit=()=>{}){
  if(room.snapshot().phase!=='started')return no('not_started');
  if(!int(raw?.revision,1,Number.MAX_SAFE_INTEGER)||raw.revision!==(current?.revision??0)+1)return no('bad_revision');
  if(!int(raw.deployed,0,Number.MAX_SAFE_INTEGER)||!Array.isArray(raw.units)||raw.units.length>128||
     !Array.isArray(raw.seats)||raw.seats.length!==4)return no('bad_frame');
  const seen=new Set(),units=[],seats=[];
  for(const u of raw.units){
   if(!int(u?.id,1,Number.MAX_SAFE_INTEGER)||!int(u.lane,0,2)||seen.has(u.id))return no('bad_frame');
   seen.add(u.id);units.push({id:u.id,lane:u.lane});
  }
  for(const p of raw.seats){
   if(!Number.isFinite(p?.energy)||p.energy<0||p.energy>12||!Array.isArray(p.hand)||p.hand.length>12||
      [...p.hand].some(id=>!int(id,1,12))||new Set(p.hand).size!==p.hand.length)return no('bad_frame');
   seats.push({energy:p.energy,hand:[...p.hand]});
  }
  const prepared={revision:raw.revision,deployed:raw.deployed,units,seats};
  beforeCommit();
  current=prepared;
  return {ok:true,revision:current.revision};
 }
 function read(id,generation){
  const member=room.checkConnection(id,generation);
  if(!member.ok)return member;
  if(!current)return no('not_ready');
  const {seat,team}=member,p=current.seats[seat-1];
  return {ok:true,view:{revision:current.revision,field:{deployed:current.deployed,units:current.units.map(u=>({...u}))},
    player:{seat,team,energy:p.energy,hand:[...p.hand]}}};
 }
 return {publish,read};
}
module.exports={createSeatViews};
