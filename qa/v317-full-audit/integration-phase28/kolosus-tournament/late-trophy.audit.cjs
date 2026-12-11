'use strict';
function need(x,m){if(!x)throw Error(m);}
function undo(s,e){for(const [a,b] of [...e].reverse()){need(s.split(b).length===2,'reverse');s=s.replace(b,a);}return s;}
function block(s,a,b){const i=s.indexOf(a),j=s.indexOf(b,i+1);need(i>=0&&j>i,'extract');return s.slice(i,j);}
async function audit(original,wire){
 const full=wire(original);need(full.edits.length>=45,'missing late receipt edits');
 const after=undo(full.source,full.edits.slice(45)),before=undo(after,full.edits.slice(41,45));
 new Function(after);need(undo(full.source,full.edits)===original,'exact reverse');
 async function run(src,k){
  let now=1000,serial=0;const timers=new Map(),messages=[],calls=[],db=[],rewards=[];
  const ws1={userId:'u1',readyState:1},ws2={userId:'u2',readyState:1};
  const winnerSeat=k==='draw'?0:k==='seat2'?2:1;
  const winner=winnerSeat===2?'u2':'u1',loser=winnerSeat===2?'u1':'u2';
  const receipt={ok:true,applied:false,duplicate:true,winner:{user_id:winner,after:120,delta:winnerSeat?20:0},loser:{user_id:loser,after:90,delta:winnerSeat?-10:0}};
  const room={id:'match-qa',modeId:k==='tournament'?'colossus':'arena',status:'finished',finishedUntil:31000,startAtMs:1,seats:{1:'u1',2:'u2'},seatOfUser:{u1:1,u2:2},clients:new Map([['u1',{seat:1,socket:ws1}],['u2',{seat:2,socket:ws2}]]),sockets:[ws1,ws2],results:new Map([['u1',{seat:1,resultId:'r1:match-qa'}],['u2',{seat:2,resultId:'r1:match-qa'}]])};
  const activeRooms=new Map([[room.id,room]]);
  const adminClient={rpc:async(name,args)=>{
   need(name==='afp_trophy_candidate_read_receipt','unexpected mutation');calls.push(args);
   need(args.p_match_id===room.id&&args.p_winner===winner&&args.p_loser===loser&&args.p_draw===(winnerSeat===0),'bad receipt args');
   if(k==='timeout')return new Promise(()=>{});
   if(k==='missing'||(k==='second_attempt'&&calls.length===1))return {data:null,error:null};
   if(k==='denied')return {error:{message:'denied'}};
   if(k==='malformed')return {data:{...receipt,winner:{...receipt.winner,user_id:loser}}};
   if(k==='removed'){activeRooms.delete(room.id);return {data:receipt};}
   if(k==='expired'){now=room.finishedUntil;return {data:receipt};}
   if(k==='rejoined'){const next={userId:'u2',readyState:1,newSocket:true};ws2.readyState=3;room.clients.set('u2',{seat:2,socket:next});room.sockets[1]=next;}
   return {data:receipt,error:null};
  }};
  const setTimeout=(fn,ms)=>{const t={id:++serial,unref(){}};timers.set(t.id,{t,at:now+ms,fn});return t;};
  const clearTimeout=t=>{if(t)timers.delete(t.id);};
  const deps={activeRooms,adminClient,Date:{now:()=>now},setTimeout,clearTimeout,otherSeat:n=>3-n,
   send:(ws,type,payload)=>{if(ws.readyState===1)messages.push({uid:ws.userId,type,newSocket:!!ws.newSocket,payload:JSON.parse(JSON.stringify(payload))});},
   finalStateProblem:()=>null,markSuspect:()=>{},rewardDecision:()=>k==='tournament'?{1:false,2:false,block:'tournament_rewards_pending'}:{1:true,2:true,block:null},
   TROPHY_AUTHORITY_ENABLED:k!=='disabled',readSettlement:async()=>k==='success'?{...receipt,applied:true,duplicate:false}:k==='early_error'?{ok:false,reason:'rpc_error'}:{ok:false,reason:'settle_unavailable'},
   suspectLog:[],rewardLog:[],logStore:{addReward:(...x)=>rewards.push(x),addSuspect:()=>{}},outcomeFor:(w,s)=>w===0?'draw':w===s?'win':'loss',dbUpdate:(r,x)=>db.push(x)};
  function FakeDate(...args){return new Date(...args);}FakeDate.now=()=>now;deps.Date=FakeDate;
  const fn=new Function(...Object.keys(deps),block(src,src.includes('async function readLateTrophyReceipt(')?'async function readLateTrophyReceipt(':'function sendFinalVerdict(','function finishRoom(')+'\n'+block(src,'async function finalizeVerdict(','function settleResults(')+'\nreturn finalizeVerdict;')(...Object.values(deps));
  let done=false,error;const p=fn(room,{kind:k==='disputed'?'disputed':'consensus',winnerSeat,reason:'timeout'},1000).then(()=>{done=true;},e=>{error=e;done=true;});
  for(let i=0;i<100&&!done;i++){
   for(let j=0;j<30;j++)await Promise.resolve();
   if(done)break;
   const first=[...timers.values()].sort((a,b)=>a.at-b.at||a.t.id-b.t.id)[0];if(first){now=first.at;timers.delete(first.t.id);first.fn();}
  }
  need(done&&!error,'fixture unresolved '+k+' '+error);await p;
  const initial=messages.filter(x=>x.type==='battle_result'),late=messages.filter(x=>x.type==='trophy_update'&&x.payload.duplicate===true);
  return {initial:initial.length,pending:initial[0]?.payload.trophyPending,late:late.length,lateNew:late.some(x=>x.newSocket),lateAllDuplicate:late.every(x=>x.payload.applied===false&&x.payload.duplicate===true),cached:!!room.verdict?.[1]?.payload?.trophy,calls:calls.length,rewards:rewards.length,db:db.length,initialReward:initial[0]?.payload.rewardsEnabled,timers:timers.size};
 }
 const checks=[];
 for(const k of ['late','second_attempt','draw','seat2','rejoined','missing','denied','malformed','timeout','removed','expired','success','early_error','disabled','tournament','disputed']){
  const a=await run(before,k),z=await run(after,k);let ok=z.timers===0&&z.db===1;
  if(['late','second_attempt','draw','seat2','rejoined'].includes(k))ok=ok&&a.late===0&&z.pending===true&&z.late===2&&z.cached&&z.lateAllDuplicate&&z.rewards===0&&z.initialReward===false&&z.initial===2&&z.calls===(k==='second_attempt'?2:1)&&(k!=='rejoined'||z.lateNew);
  else if(['missing','denied','malformed','timeout','removed','expired'].includes(k))ok=ok&&z.pending===true&&z.late===0&&!z.cached&&z.rewards===0&&z.calls<=2&&z.calls>=1;
  else ok=ok&&JSON.stringify(a)===JSON.stringify(z);
  need(ok,'FAIL '+k+' '+JSON.stringify({a,z}));checks.push({case:k,before:a,after:z});
 }
 return {checks,edits:45,syntax:true,reverse:true};
}
module.exports={audit};
if(require.main===module){const fs=require('node:fs'),crypto=require('node:crypto'),bytes=fs.readFileSync(process.argv[2]);need(crypto.createHash('sha1').update('blob '+bytes.length+'\0').update(bytes).digest('hex')==='324d891a17a559e8013bcda0c88279010cd46fa1','wrong source');audit(bytes.toString('utf8'),require('./wire-server.cjs').wire).then(x=>console.log(JSON.stringify(x,null,2))).catch(e=>{console.error(e);process.exitCode=1;});}
