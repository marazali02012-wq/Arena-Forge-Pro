'use strict';
// Actual extracted relay, finish, and rejoin functions; fake transport/time and final verdict persistence.
function need(x,m){if(!x)throw Error(m);}
function block(s,a,b){const i=s.indexOf(a),j=s.indexOf(b,i+1);need(i>=0&&j>i,'extract '+a);return s.slice(i,j);}
function undo(s,e){for(const [a,b] of [...e].reverse()){need(s.split(b).length===2,'reverse');s=s.replace(b,a);}return s;}
async function audit(original,wire,objective){
 const full=wire(original);need(full.edits.length>=40,'unexpected edit count');
 const after=undo(full.source,full.edits.slice(40)),before=undo(after,full.edits.slice(37,40));
 new Function(full.source);need(undo(full.source,full.edits)===original,'exact reverse');
 function fixture(src,mode){
  const log=[],outcomes=[],ws1={userId:'u1',roomId:'r',readyState:1,terminate(){this.readyState=3;}},ws2={userId:'u2',roomId:null,readyState:3,terminate(){this.readyState=3;}};
  const p={timer:{},outbox:[],since:1000};
  const room={id:'r',modeId:mode,...(mode==='colossus'?{tournamentId:'t'}:{}),status:'started',rejoinCapable:true,clients:new Map([['u1',{seat:1,socket:ws1}],['u2',{seat:2,socket:ws2}]]),sockets:[ws1,ws2],results:new Map(),setups:new Map([['u1',{}],['u2',{}]]),seats:{1:'u1',2:'u2'},seatOfUser:{u1:1,u2:2},lastActionAt:new Map(),concedeFrom:0,actionSeq:0,pending:new Map([['u2',p]]),startAtMs:0,seed:1};
  const activeRooms=new Map([['r',room]]);let now=1000;
  const deps={activeRooms,WebSocket:{OPEN:1},send:(ws,type,payload)=>{if(ws.readyState===1)log.push({uid:ws.userId,type,payload});},Date:{now:()=>now},clearRoomTimers:r=>{r.pending.clear();},finalizeVerdict:async(r,x)=>{outcomes.push(x);r.verdict={kind:x.kind};},setTimeout:()=>({unref(){}}),clearTimeout:()=>{},FINISHED_ROOM_TTL_MS:60000,REJOIN_GRACE_MS:25000,MAX_OUTBOX:300,ACTIONS_PER_SECOND:12,RESULT_WAIT_MS:8000,PROTOCOL_VERSION:1,BUILD_ID:'qa',authenticate:async token=>({id:token}),otherSeat:n=>3-n,sendFinalVerdict:(r,ws)=>log.push({uid:ws.userId,type:'verdict',payload:r.verdict}),cleanAction:(t,p)=>p,cleanNet:()=>null,ktRouting:null,ktObjectiveCheck:objective,console:{error:()=>{}}};
  const fn=new Function(...Object.keys(deps),block(src,'function finishRoom(','async function finalizeVerdict(')+'\n'+block(src,'function settleResults(','async function authenticate')+'\n'+block(src,'async function handleMessage',"wss.on('connection'")+'\nreturn {handleMessage,rejoinRoom,relayAction};')(...Object.values(deps));
  const action=async(type='playCard')=>{now+=100;await fn.handleMessage(ws1,{type:'action',actionType:type,payload:{lane:1}});};
  const rejoin=async()=>{const ws={readyState:1,terminate(){this.readyState=3;}};await fn.rejoinRoom(ws,{protocolVersion:1,buildId:'qa',roomId:'r',accessToken:'u2'});return ws;};
  return {room,p,log,outcomes,action,rejoin,fn,ws2};
 }
 async function run(src,mode,k){
  const f=fixture(src,mode);let err=null;
  if(k==='after_final'){
   f.room.finalSnapshotSeq=1;
   await f.action();
   await f.action('concede');
  }
  else if(k==='repeated_concede'){for(let i=0;i<305;i++)await f.action('concede');}
  else {const count=k==='overflow'?301:k==='exact_limit'?300:3;for(let i=0;i<count;i++)await f.action();}
  const count=f.p.outbox.length,seq=f.room.actionSeq,status=f.room.status;
  try{await f.rejoin();}catch(e){err=e.message;}
  return {count,seq,status,err,verdict:f.outcomes[0]||null,verdictCount:f.outcomes.length,replayed:f.log.filter(x=>x.uid==='u2'&&x.type==='battle_action').map(x=>x.payload.seq),verdictDelivered:f.log.some(x=>x.uid==='u2'&&x.type==='verdict'),rejected:f.log.filter(x=>x.type==='action_rejected').map(x=>x.payload.code),conceded:f.room.concedeFrom};
 }
 const checks=[];
 for(const mode of ['arena','colossus'])for(const k of ['normal','exact_limit','overflow','repeated_concede','after_final']){
  const a=await run(before,mode,k),z=await run(after,mode,k);
  if(k==='overflow'){need(a.status==='started'&&a.replayed.length===300&&a.seq===301,'RED overflow');need(z.status==='finished'&&z.verdictCount===1&&z.verdict.kind==='disputed'&&z.verdict.reason==='rejoin_action_overflow'&&z.replayed.length===0&&z.verdictDelivered&&!z.err,'overflow handling');}
  else if(k==='repeated_concede'){need(a.seq===305&&a.count===300,'RED repeat');need(z.seq===1&&z.count===1&&z.replayed.length===1&&z.status==='started'&&z.verdictCount===0,'repeat gate');}
  else if(k==='after_final'){need(a.seq===2&&a.replayed.length===2,'RED actions after final');need(z.seq===0&&z.count===0&&z.replayed.length===0&&z.conceded===0&&z.rejected.length===2&&z.rejected.every(x=>x==='battle_finalized'),'final action gate');}
  else need(JSON.stringify(a)===JSON.stringify(z)&&z.replayed.length===z.count&&z.replayed.every((x,i)=>x===i+1),'normal ordering');
  checks.push({mode,case:k,old:{status:a.status,seq:a.seq,replayed:a.replayed.length},new:{status:z.status,seq:z.seq,replayed:z.replayed.length,verdict:z.verdict,verdictDelivered:z.verdictDelivered}});
 }
 return {checks,edits:40,syntax:true,reverse:true};
}
module.exports={audit};
if(require.main===module){const fs=require('node:fs'),crypto=require('node:crypto'),bytes=fs.readFileSync(process.argv[2]);need(crypto.createHash('sha1').update('blob '+bytes.length+'\0').update(bytes).digest('hex')==='324d891a17a559e8013bcda0c88279010cd46fa1','wrong source');audit(bytes.toString('utf8'),require('./wire-server.cjs').wire,require('./objective-check.cjs')).then(x=>console.log(JSON.stringify(x,null,2))).catch(e=>{console.error(e);process.exitCode=1;});}
