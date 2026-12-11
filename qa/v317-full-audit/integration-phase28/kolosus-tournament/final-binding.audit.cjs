'use strict';
function need(x,msg){if(!x)throw Error(msg);}
function block(s,a,b){const i=s.indexOf(a),j=s.indexOf(b,i+1);need(i>=0&&j>i,'extract '+a);return s.slice(i,j);}
function undo(s,e){for(const [a,b] of [...e].reverse()){need(s.split(b).length===2,'reverse');s=s.replace(b,a);}return s;}
async function audit(original,wire,ktObjectiveCheck,latest=false){
 const full=wire(original);need(full.edits.length>=34,'missing final binding edits');
 const pinned=undo(full.source,full.edits.slice(34)),before=undo(pinned,full.edits.slice(31,34)),after=latest?full.source:pinned;
 new Function(after);need(undo(full.source,full.edits)===original,'reverse');
 const checks=[];
 function fixture(src,tournament=true){
  const log=[],ws1={userId:'u1',roomId:'r',readyState:1},ws2={userId:'u2',roomId:'r',readyState:1};
  const room={id:'r',modeId:tournament?'colossus':'arena',...(tournament?{tournamentId:'t'}:{}),status:'started',clients:new Map([['u1',{seat:1,socket:ws1}],['u2',{seat:2,socket:ws2}]]),sockets:[ws1,ws2],results:new Map(),seats:{1:'u1',2:'u2'},lastClientSnapshotSeq:0,snapshotSeq:0,lastStateAt:0,lastDigest:null,concedeFrom:0,suspect:null};
  const deps={activeRooms:new Map([['r',room]]),WebSocket:{OPEN:1},send:(ws,type,payload)=>log.push({uid:ws.userId,type,payload}),Date:{now:()=>180000},cleanState:x=>x,ktObjectiveCheck,markSuspect:(r,seat,why)=>{r.suspect=r.suspect||why;},inspectState:()=>{},STATES_PER_SECOND:10,RESULT_WAIT_MS:5000,setTimeout:()=>({unref(){}}),otherSeat:n=>3-n,finishRoom:(r,x)=>{r.status='finished';r.outcome=x;},ktRouting:null};
  const fn=new Function(...Object.keys(deps),block(src,'function finalDigest(','function cleanState(')+'\n'+block(src,'function settleResults(','function removeFromRoom(')+'\n'+block(src,'async function handleMessage',"wss.on('connection'")+'\nreturn {handleMessage,finalDigest};')(...Object.values(deps));
  const state={matchId:'r',seat:1,snapshotSeq:10,elapsed:180,units:[],allyPortalHp:[39819],enemyPortalHp:[39819],colossus:{hp:500,maxHp:1000,control:55,owner:'ally',x:.5,score:{ally:72,enemy:40},pulse:12,phase:3}};
  const hash=fn.finalDigest(state,tournament);state.final={matchId:'r',resultId:'r1:r',decidedBySeat:1,winnerSeat:1,resultReason:'objective',finalSnapshotSeq:10,finalStateHash:hash};
  const sendState=async(edit=()=>{})=>{const v=JSON.parse(JSON.stringify(state));edit(v);await fn.handleMessage(ws1,{type:'battle_state',state:v});};
  const report=async(seat,edit={})=>fn.handleMessage(seat===1?ws1:ws2,{type:'battle_result',matchId:'r',resultId:'r1:r',result:seat===1?'win':'loss',winnerSeat:1,resultReason:'objective',finalSnapshotSeq:10,finalStateHash:hash,...edit});
  return {room,log,sendState,report,hash};
 }
 async function run(src,k,tournament=true){
  const f=fixture(src,tournament),r=f.room;
  if(k==='premature'){await f.report(1);}
  else if(k==='bad_final_seq')await f.sendState(s=>s.final.finalSnapshotSeq=9);
  else if(k==='bad_final_match')await f.sendState(s=>s.final.matchId='foreign');
  else if(k==='bad_final_hash')await f.sendState(s=>s.final.finalStateHash='00000000');
  else if(['concede1','concede2','fake_concede','concede_wrong_seat'].includes(k)){
   const loser=k==='concede1'?1:2,winner=3-loser;
   if(k!=='fake_concede')r.concedeFrom=loser;
   if(winner===1&&k==='concede2')await f.sendState(s=>s.final.resultReason='opponent-concede');
   await f.report(loser,{result:'loss',winnerSeat:winner,resultReason:k==='concede_wrong_seat'?'opponent-concede':'concede',finalSnapshotSeq:0,finalStateHash:''});
   await f.report(winner,{result:'win',winnerSeat:winner,resultReason:'opponent-concede',finalSnapshotSeq:10,finalStateHash:f.hash});
  }else{
   await f.sendState();
   const mutations={stale:{finalSnapshotSeq:9},foreign:{matchId:'foreign'},wrong_id:{resultId:'arbitrary'},wrong_winner:{result:'loss',winnerSeat:2},wrong_hash:{finalStateHash:'00000000'},missing_seq:{finalSnapshotSeq:undefined},valid:{}};
   if(k==='mixed'){r.concedeFrom=2;await f.report(1,{resultReason:'opponent-concede'});await f.report(2);}
   else if(k==='retry'){await f.report(1,{finalSnapshotSeq:9});await f.report(1);await f.report(2);}
   else {await f.report(1,mutations[k]);await f.report(2,['stale','foreign','wrong_id','missing_seq'].includes(k)?mutations[k]:{});}
  }
  return {status:r.status,results:r.results.size,finalSeq:r.finalSnapshotSeq??null,outcome:r.outcome??null,suspect:r.suspect,rejected:f.log.filter(x=>x.type==='action_rejected').map(x=>x.payload.code)};
 }
 for(const k of ['premature','bad_final_seq','bad_final_match','bad_final_hash','stale','foreign','wrong_id','wrong_winner','wrong_hash','missing_seq','mixed','fake_concede','concede_wrong_seat','concede1','concede2','retry','valid']){
  const a=await run(before,k),z=await run(after,k);
  let ok;
  if(['concede1','concede2','retry','valid'].includes(k))ok=z.outcome?.kind==='consensus'&&z.outcome.winnerSeat===(k==='concede1'?2:1);
  else if(k==='mixed')ok=z.outcome?.kind==='disputed'&&z.outcome.reason==='colossus_reason_mismatch';
  else if(k.startsWith('bad_final'))ok=z.finalSeq===null&&z.suspect==='colossus_final_metadata_invalid'&&a.finalSeq===10;
  else if(k==='premature'||k==='fake_concede')ok=z.results===0;
  else ok=z.status==='started'&&z.results<2&&z.rejected.includes('colossus_result_unbound');
  need(ok,'FAIL '+k+' '+JSON.stringify({a,z}));checks.push({case:k,before:a,after:z});
 }
 for(const k of ['valid','stale','foreign','wrong_id','wrong_hash','missing_seq','premature']){
  const a=await run(before,k,false),z=await run(after,k,false);need(JSON.stringify(a)===JSON.stringify(z),'Arena changed '+k);checks.push({case:'ordinary_'+k,unchanged:true});
 }
 return {checks,syntax:true,reverse:true};
}
module.exports={audit};
if(require.main===module){
 const fs=require('node:fs'),crypto=require('node:crypto'),bytes=fs.readFileSync(process.argv[2]);
 need(crypto.createHash('sha1').update('blob '+bytes.length+'\0').update(bytes).digest('hex')==='324d891a17a559e8013bcda0c88279010cd46fa1','wrong private source');
 audit(bytes.toString('utf8'),require('./wire-server.cjs').wire,require('./objective-check.cjs')).then(x=>console.log(JSON.stringify(x,null,2))).catch(e=>{console.error(e);process.exitCode=1;});
}
