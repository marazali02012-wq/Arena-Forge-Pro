'use strict';
function need(x,m){if(!x)throw Error(m);}
function cut(s,a,b){const i=s.indexOf(a),j=s.indexOf(b,i+1);need(i>=0&&j>i,'extract '+a);return s.slice(i,j);}
async function audit(original,wire,wireJournal,wireDurableJournal,wireRear,wireProfiles){
 const base=wireRear(original,wire,wireJournal,wireDurableJournal),full=wireProfiles(original,wire,wireJournal,wireDurableJournal,wireRear);
 need(full.edits.length===55,'edit count');new Function(full.source);
 let back=full.source;for(const [a,b] of [...full.edits].reverse()){need(back.split(b).length===2,'reverse');back=back.replace(b,a);}need(back===original,'reverse original');
 async function run(src,k){
  let now=10000,resolve,pendingTimer;const calls=[],sent=[],aborts=[],db=[],ws1={userId:'u1',roomId:'m',readyState:1},ws2={userId:'u2',roomId:'m',readyState:1};
  const room={id:'m',modeId:k==='arena'?'arena':'colossus',status:'ready',recordId:'r',clients:new Map([['u1',{seat:1,socket:ws1}],['u2',{seat:2,socket:ws2}]]),sockets:[ws1,ws2],setups:new Map([['u1',{}]]),seatOfUser:{u1:1,u2:2},seats:{1:'u1',2:'u2'}};
  if(k!=='arena')room.tournamentId='t';const activeRooms=new Map([['m',room]]);
  const adminClient={rpc:async(name,args)=>{calls.push({name,args});if(k==='timeout')return new Promise(()=>{});if(k==='disconnect'){room.status='aborted';ws2.readyState=3;}if(k==='replaced'){activeRooms.set('m',{});}if(k==='throw')throw Error('network');return k==='missing'?{error:{message:'trusted_profile_missing'}}:k==='bad_hash'?{data:'bad'}:{data:'a'.repeat(64)};}};
  const deps={activeRooms,adminClient,Date:{now:()=>now},crypto:{randomBytes:()=>({readUInt32BE:()=>42})},WebSocket:{OPEN:1},BATTLE_MODES:new Set(['arena']),KT_ENABLED:true,cleanCommander:()=>({hero:'h'}),markStarted:async()=>{calls.push('markStarted');if(k==='db_failure')throw Error('db');},markRoomAborted:(r,x)=>{r.status='aborted';aborts.push(x);},dbUpdate:(r,x)=>db.push(x),send:(ws,type,payload)=>sent.push({type,payload}),otherSeat:n=>3-n,ktJournal:{begin:()=>({ok:true})},setTimeout:(fn,ms)=>{need(ms===2500,'timeout budget');pendingTimer=fn;return 1;},clearTimeout:()=>{pendingTimer=null;},console:{error:()=>{}}};
  const fn=new Function(...Object.keys(deps),cut(src,'async function handleMessage(',"wss.on('connection'")+'\nreturn handleMessage;')(...Object.values(deps));
  const p=fn(ws2,{type:'battle_setup',commander:{}});for(let i=0;i<12;i++)await Promise.resolve();if(k==='timeout'){need(pendingTimer,'missing timer');pendingTimer();}await p;
  return {status:room.status,hash:room.ktStartProfileHash,started:sent.filter(x=>x.type==='battle_start').length,calls,aborts,db,timer:!!pendingTimer};
 }
 const checks=[];
 for(const k of ['success','missing','bad_hash','throw','timeout','disconnect','replaced','db_failure','arena']){
  const z=await run(full.source,k);need(!z.timer,'leaked timer '+k);
  if(k==='success')need(z.status==='started'&&z.started===2&&z.hash==='a'.repeat(64)&&z.calls[0].name==='afp_kt_candidate_capture_profiles'&&z.calls[1]==='markStarted','success');
  else if(k==='arena'){const a=await run(base.source,k);need(JSON.stringify(a)===JSON.stringify(z)&&z.started===2,'arena');}
  else{need(z.started===0,'false start '+k);if(k!=='db_failure')need(!z.calls.includes('markStarted'),'premature mark '+k);}
  checks.push(k);
 }
 return {checks,edits:55,scope:'actual extracted setup handler, simulated RPC and sockets, no real game start'};
}
module.exports={audit};
if(require.main===module){const fs=require('node:fs'),crypto=require('node:crypto'),bytes=fs.readFileSync(process.argv[2]);need(crypto.createHash('sha1').update('blob '+bytes.length+'\0').update(bytes).digest('hex')==='324d891a17a559e8013bcda0c88279010cd46fa1','wrong source');audit(bytes.toString('utf8'),require('./wire-server.cjs').wire,require('./journal-wire.cjs').wireJournal,require('./journal-storage-wire.cjs').wireDurableJournal,require('./rear-intent-wire.cjs').wireRear,require('./profile-start-wire.cjs').wireProfiles).then(r=>console.log(JSON.stringify(r,null,2))).catch(e=>{console.error(e);process.exitCode=1;});}
