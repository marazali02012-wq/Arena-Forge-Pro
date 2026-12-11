'use strict';
// Run the exact final relay source with deterministic clock and mocked transport.
// No real battle, physical device, or live server credentials.
function need(x,msg){if(!x)throw Error(msg);}
function block(s,a,b){const i=s.indexOf(a),j=s.indexOf(b,i+1);need(i>=0&&j>i,'extract '+a);return s.slice(i,j);}
function undo(s,e){for(const [a,b] of [...e].reverse()){need(s.split(b).length===2,'reverse');s=s.replace(b,a);}return s;}
async function audit(original,wire,objective){
 const full=wire(original);need(full.edits.length>=37,'missing grace edits');
 const after=undo(full.source,full.edits.slice(37)),before=undo(after,full.edits.slice(34,37));
 new Function(after);need(undo(full.source,full.edits)===original,'reverse exact');
 function fixture(src,mode){
  let now=180000,serial=0;const timers=new Map(),log=[];
  const setTimeout=(fn,ms)=>{const timer={id:++serial,unref(){}};timers.set(timer.id,{timer,at:now+ms,fn});return timer;};
  const clearTimeout=t=>{if(t)timers.delete(t.id);};
  function advance(ms){const end=now+ms;for(;;){const first=[...timers.values()].filter(x=>x.at<=end).sort((a,b)=>a.at-b.at||a.timer.id-b.timer.id)[0];if(!first)break;now=first.at;timers.delete(first.timer.id);first.fn();}now=end;}
  const ws1={userId:'u1',roomId:'r',readyState:1,terminate(){this.readyState=3;}},ws2={userId:'u2',roomId:'r',readyState:1,terminate(){this.readyState=3;}};
  const room={id:'r',modeId:mode,...(mode==='colossus'?{tournamentId:'t'}:{}),status:'started',rejoinCapable:true,clients:new Map([['u1',{seat:1,socket:ws1}],['u2',{seat:2,socket:ws2}]]),sockets:[ws1,ws2],results:new Map(),setups:new Map([['u1',{}],['u2',{}]]),seats:{1:'u1',2:'u2'},seatOfUser:{u1:1,u2:2},lastClientSnapshotSeq:0,snapshotSeq:0,lastStateAt:0,lastDigest:null,concedeFrom:0,suspect:null,actionSeq:0,seed:1,startAtMs:0,pending:new Map()};
  const activeRooms=new Map([['r',room]]),outcomes=[];
  const deps={activeRooms,WebSocket:{OPEN:1},send:(ws,type,payload)=>{if(ws.readyState===1)log.push({uid:ws.userId,type,payload});},Date:{now:()=>now},cleanState:x=>x,ktObjectiveCheck:objective,markSuspect:(r,seat,why)=>{r.suspect=r.suspect||why;},inspectState:()=>{},STATES_PER_SECOND:10,RESULT_WAIT_MS:8000,REJOIN_GRACE_MS:25000,MAX_OUTBOX:300,PROTOCOL_VERSION:1,BUILD_ID:'qa',authenticate:async token=>({id:token}),setTimeout,clearTimeout,otherSeat:n=>3-n,finishRoom:(r,x)=>{if(r.status!=='started')return;r.status='finished';r.outcome=x;outcomes.push(x);if(r.resultTimer){clearTimeout(r.resultTimer);r.resultTimer=null;}for(const p of r.pending.values())clearTimeout(p.timer);r.pending.clear();r.finishedUntil=now+60000;},sendFinalVerdict:()=>{},markRoomAborted:r=>{r.status='aborted';},clearRoomTimers:()=>{},ktRouting:null,removeFromQueue:()=>{}};
  const fn=new Function(...Object.keys(deps),block(src,'function finalDigest(','function cleanState(')+'\n'+block(src,'function settleResults(','async function authenticate')+'\n'+block(src,'async function handleMessage',"wss.on('connection'")+'\nreturn {handleMessage,finalDigest,rejoinRoom,removeFromRoom};')(...Object.values(deps));
  const state={matchId:'r',seat:1,snapshotSeq:10,elapsed:180,units:[],allyPortalHp:[39819],enemyPortalHp:[39819],colossus:{hp:500,maxHp:1000,control:55,owner:'ally',x:.5,score:{ally:72,enemy:40},pulse:12,phase:3}};
  const hash=fn.finalDigest(state,mode==='colossus'),reason=mode==='colossus'?'objective':'timeout';state.final={matchId:'r',resultId:'r1:r',decidedBySeat:1,winnerSeat:1,resultReason:reason,finalSnapshotSeq:10,finalStateHash:hash};
  const sendState=()=>fn.handleMessage(room.clients.get('u1').socket,{type:'battle_state',state});
  const report=(seat,edit={})=>fn.handleMessage(room.clients.get('u'+seat).socket,{type:'battle_result',matchId:'r',resultId:'r1:r',result:seat===1?'win':'loss',winnerSeat:1,resultReason:reason,finalSnapshotSeq:10,finalStateHash:hash,...edit});
  const disconnect=seat=>{const ws=room.clients.get('u'+seat).socket;ws.readyState=3;fn.removeFromRoom(ws);return ws;};
  const rejoin=async seat=>{const ws={readyState:1,terminate(){this.readyState=3;}};await fn.rejoinRoom(ws,{protocolVersion:1,buildId:'qa',roomId:'r',accessToken:'u'+seat});return ws;};
  return {room,advance,sendState,report,disconnect,rejoin,outcomes,log,timers,fn};
 }
 async function run(src,mode,k){
  const f=fixture(src,mode),r=f.room;
  await f.sendState();
  if(k==='no_drop'){await f.report(1);f.advance(7999);const pre=r.status;f.advance(1);return {pre,end:r.status,outcome:r.outcome?.kind,reason:r.outcome?.reason,count:f.outcomes.length};}
  if(k==='both_reports'){await f.report(1);await f.report(2);f.advance(30000);return {end:r.status,outcome:r.outcome?.kind,count:f.outcomes.length};}
  if(k==='before_report')f.disconnect(2);
  await f.report(1);
  if(k==='after_report'||k==='expire'||k==='both_drop'||k==='rejoin_no_report'||k==='stale_packet'){f.advance(3000);f.disconnect(2);}
  if(k==='reporter_drop'){f.advance(1000);f.disconnect(1);}
  if(k==='both_drop')f.disconnect(1);
  f.advance(9000);
  const at9=r.status;
  if(k==='expire'||k==='both_drop'){f.advance(25000);return {at9,end:r.status,outcome:r.outcome?.kind,reason:r.outcome?.reason,count:f.outcomes.length};}
  if(r.status==='finished')return {at9,end:r.status,outcome:r.outcome?.kind,reason:r.outcome?.reason,count:f.outcomes.length};
  const seat=k==='reporter_drop'?1:2;
  const ws=await f.rejoin(seat);
  const replay=f.log.filter(x=>x.uid==='u'+seat&&x.type==='battle_state').length;
  if(k==='rejoin_no_report'){f.advance(7999);const pre=r.status;f.advance(1);return {at9,pre,end:r.status,outcome:r.outcome?.kind,count:f.outcomes.length};}
  if(k==='stale_packet'){await f.report(2,{finalSnapshotSeq:9});need(r.results.size===(mode==='colossus'?1:2),'stale result gate');}
  if(r.status==='started')await f.report(2);
  f.advance(30000);return {at9,end:r.status,outcome:r.outcome?.kind,count:f.outcomes.length,replay,rejoined:ws.userId};
 }
 const checks=[];
 for(const mode of ['colossus','arena'])for(const k of ['before_report','after_report','reporter_drop','expire','both_drop','rejoin_no_report','stale_packet','no_drop','both_reports']){
  const a=await run(before,mode,k),z=await run(after,mode,k);
  let ok=z.count===1&&z.end==='finished';
  if(k==='no_drop')ok=ok&&z.pre==='started'&&z.outcome==='disputed'&&JSON.stringify(a)===JSON.stringify(z);
  else if(k==='both_reports')ok=ok&&z.outcome==='consensus'&&JSON.stringify(a)===JSON.stringify(z);
  else {ok=ok&&a.at9==='finished'&&z.at9==='started';if(k==='expire')ok=ok&&z.outcome==='forfeit';else if(k==='both_drop')ok=ok&&z.outcome==='disputed'&&z.reason==='both_disconnected';else if(k==='rejoin_no_report')ok=ok&&z.pre==='started'&&z.outcome==='disputed';else ok=ok&&z.outcome==='consensus';}
  need(ok,'FAIL '+mode+' '+k+' '+JSON.stringify({a,z}));checks.push({mode,case:k,before:a,after:z});
 }
 return {checks,edits:37,syntax:true,reverse:true};
}
module.exports={audit};
if(require.main===module){const fs=require('node:fs'),crypto=require('node:crypto'),bytes=fs.readFileSync(process.argv[2]);need(crypto.createHash('sha1').update('blob '+bytes.length+'\0').update(bytes).digest('hex')==='324d891a17a559e8013bcda0c88279010cd46fa1','wrong source');audit(bytes.toString('utf8'),require('./wire-server.cjs').wire,require('./objective-check.cjs')).then(r=>console.log(JSON.stringify(r,null,2))).catch(e=>{console.error(e);process.exitCode=1;});}
