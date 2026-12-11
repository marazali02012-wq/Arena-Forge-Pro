'use strict';
// Private pinned relay source input only; no private source or keys in this repo.
function need(ok,why){if(!ok)throw Error(why);}
function block(src,a,b){const i=src.indexOf(a),j=src.indexOf(b,i+1);need(i>=0&&j>i,'extract '+a);return src.slice(i,j);}
function undo(src,edits){for(const [a,b] of [...edits].reverse()){need(src.split(b).length===2,'reverse anchor');src=src.replace(b,a);}return src;}
async function audit(original,wire,latest=false){
 const result=wire(original);need(result.edits.length>=31,'missing edits');
 const pinned=undo(result.source,result.edits.slice(31)),before=undo(pinned,result.edits.slice(27,31)),after=latest?result.source:pinned;
 new Function(after);need(undo(result.source,result.edits)===original,'exact reverse');
 async function run(src,kind,mode){
  const log=[],old={userId:'u1',roomId:'r',readyState:kind==='finished_replace'?2:3,terminate(){this.readyState=3;log.push('old_terminated');}},peer={userId:'u2',roomId:'r',readyState:1},replacement={readyState:1,terminate(){this.readyState=3;}};
  const room={id:'r',modeId:mode,status:kind==='finished_replace'?'finished':'started',finishedUntil:50000,rejoinCapable:true,clients:new Map([['u1',{seat:1,socket:old}],['u2',{seat:2,socket:peer}]]),seats:{1:'u1',2:'u2'},seatOfUser:{u1:1,u2:2},sockets:[old,peer],results:new Map(),setups:new Map([['u1',{}],['u2',{}]]),pending:new Map(),actionSeq:4,startAtMs:1000,seed:1,lastActionAt:new Map()};
  const activeRooms=new Map([['r',room]]);
  if(['normal_rejoin','closed_during_auth'].includes(kind)){room.pending.set('u1',{timer:{},outbox:[{seq:1},{seq:2}]});old.roomId=null;}
  if(kind==='half_open')old.readyState=1;
  if(['stale_close','stale_action','stale_leave'].includes(kind)){room.clients.set('u1',{seat:1,socket:replacement});room.sockets[0]=replacement;old.readyState=1;}
  let authResolve,authStarted;const auth=new Promise(r=>authResolve=r),waiting=new Promise(r=>authStarted=r);
  const deps={activeRooms,REJOIN_GRACE_MS:30000,PROTOCOL_VERSION:1,BUILD_ID:'qa',WebSocket:{OPEN:1},authenticate:()=>{authStarted();return auth;},send:(ws,type)=>log.push(type+':'+(ws===replacement?'new':ws.userId)),sendFinalVerdict:(room,ws)=>log.push('verdict:'+(ws===replacement?'new':ws.userId)),clearTimeout:()=>log.push('timer_cleared'),setTimeout:()=>({unref(){}}),Date:{now:()=>2000},otherSeat:i=>3-i,settleResults:()=>log.push('settle'),finishRoom:(r,x)=>{r.status='finished';log.push('finish:'+x.kind);},markRoomAborted:r=>{r.status='aborted';},clearRoomTimers:()=>{},MAX_OUTBOX:32,ktRouting:null,removeFromQueue:()=>{},cleanAction:()=>({}),cleanNet:()=>null,ACTIONS_PER_SECOND:10,relayAction:()=>log.push('external_relay')};
  const fn=new Function(...Object.keys(deps),block(src,'function removeFromRoom','async function authenticate')+'\n'+block(src,'async function handleMessage',"wss.on('connection'")+'\nreturn {rejoinRoom,removeFromRoom,handleMessage};')(...Object.values(deps));
  let err=null;try{
   if(kind==='stale_close'||kind==='ordinary_close')fn.removeFromRoom(old,{immediate:true});
   else if(kind==='stale_action')await fn.handleMessage(old,{type:'action',actionType:'concede',payload:{}});
   else if(kind==='stale_leave')await fn.handleMessage(old,{type:'leave'});
   else {const p=fn.rejoinRoom(replacement,{protocolVersion:1,buildId:'qa',roomId:'r',accessToken:'token'});await waiting;if(kind==='closed_during_auth')replacement.readyState=3;authResolve({id:'u1'});await p;if(kind==='finished_replace')fn.removeFromRoom(old);}
  }catch(e){err=e.message;}
  return {err,status:room.status,owner:room.clients.get('u1')?.socket===replacement?'new':room.clients.get('u1')?.socket===old?'old':'none',pending:room.pending.has('u1'),oldRoom:old.roomId,actionSeq:room.actionSeq,concedeFrom:room.concedeFrom??null,log};
 }
 const checks=[];
 for(const mode of ['colossus','arena'])for(const k of ['closed_during_auth','finished_replace','stale_close','stale_action','stale_leave','normal_rejoin','half_open','ordinary_close']){
  const a=await run(before,k,mode),z=await run(after,k,mode);let pass;
  if(k==='closed_during_auth')pass=a.owner==='new'&&!a.pending&&z.owner==='old'&&z.pending&&z.err==='rejoin_socket_closed';
  else if(k==='finished_replace')pass=a.owner==='none'&&z.owner==='new'&&z.oldRoom===null;
  else if(k==='stale_close')pass=a.owner==='none'&&z.owner==='new'&&z.status==='started';
  else if(k==='stale_action')pass=a.concedeFrom===1&&z.concedeFrom===null&&z.err==='stale_room_socket';
  else if(k==='stale_leave')pass=a.owner==='none'&&z.owner==='new'&&z.err==='stale_room_socket';
  else pass=JSON.stringify(a)===JSON.stringify(z);
  need(pass,'FAIL '+mode+' '+k+' '+JSON.stringify({a,z}));checks.push({mode,case:k,before:a,after:z,pass});
 }
 return {edits:31,syntax:true,reverse:true,checks};
}
module.exports={audit};
if(require.main===module){
 const fs=require('node:fs'),crypto=require('node:crypto'),{wire}=require('./wire-server.cjs'),bytes=fs.readFileSync(process.argv[2]);
 need(crypto.createHash('sha1').update('blob '+bytes.length+'\0').update(bytes).digest('hex')==='324d891a17a559e8013bcda0c88279010cd46fa1','wrong private server source');
 audit(bytes.toString('utf8'),wire).then(x=>console.log(JSON.stringify(x,null,2))).catch(e=>{console.error(e);process.exitCode=1;});
}
