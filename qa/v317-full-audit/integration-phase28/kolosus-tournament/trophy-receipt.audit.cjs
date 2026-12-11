'use strict';
// Pinned private relay input; isolated RPC transport fixtures, no live data.
function need(x,m){if(!x)throw Error(m);}
function undo(s,e){for(const [a,b] of [...e].reverse()){need(s.split(b).length===2,'reverse');s=s.replace(b,a);}return s;}
async function audit(original,wire){
 const full=wire(original);need(full.edits.length>=41,'missing receipt recovery');
 const after=undo(full.source,full.edits.slice(41)),before=undo(after,full.edits.slice(40,41));
 new Function(after);need(undo(full.source,full.edits)===original,'exact reverse');
 async function run(src,k){
  const calls=[],timers=[],room={id:'match-qa',seats:{1:'u1',2:'u2'},startAtMs:1000};
  const seat=k==='draw'?0:k==='seat2'?2:1,winner=room.seats[seat||1],loser=room.seats[seat===2?1:2];
  const receipt={ok:true,applied:false,duplicate:true,winner:{user_id:winner,after:120,delta:seat===0?0:20},loser:{user_id:loser,after:90,delta:seat===0?0:-10}};
  const adminClient={rpc:async(name,args)=>{
   calls.push({name,args});
   if(name==='afp_trophy_settle'){
    if(k==='success')return {data:{...receipt,applied:true,duplicate:false},error:null};
    if(k==='refused')return {data:{ok:false,reason:'ayni_rakip_siniri'},error:null};
    if(k==='throws')throw Error('lost response');
    if(k==='settle_timeout')return new Promise(()=>{});
    return {data:null,error:{message:'lost response'}};
   }
   need(name==='afp_trophy_candidate_read_receipt','unexpected RPC');
   need(args.p_match_id===room.id&&args.p_winner===winner&&args.p_loser===loser&&args.p_draw===(seat===0),'wrong lookup');
   if(k==='missing')return {data:null,error:null};
   if(k==='denied')return {data:null,error:{message:'denied'}};
   if(k==='malformed')return {data:{...receipt,winner:{...receipt.winner,user_id:loser}},error:null};
   if(k==='nonduplicate')return {data:{...receipt,applied:true,duplicate:false},error:null};
   if(k==='wrong_delta')return {data:{...receipt,loser:{...receipt.loser,delta:10}},error:null};
   if(k==='lookup_timeout')return new Promise(()=>{});
   return {data:receipt,error:null};
  }};
  const i=src.indexOf('async function settleAuthoritativeTrophies('),j=src.indexOf('function sendFinalVerdict(',i);need(i>=0&&j>i,'extract');
  const fn=new Function('adminClient','otherSeat','TROPHY_SETTLEMENT_TIMEOUT_MS','setTimeout','clearTimeout','console',src.slice(i,j)+'\nreturn readSettlement;')(adminClient,x=>3-x,6500,(cb,ms)=>{const t={cb,ms,cleared:false};timers.push(t);return t;},t=>{if(t)t.cleared=true;},{warn(){}});
  const promise=fn(room,seat,100000);
  for(let i=0;i<30;i++)await Promise.resolve();
  if(['lookup_timeout','settle_timeout'].includes(k)){need(timers.length===1&&timers[0].ms===6500,'budget');if(!timers[0].cleared)timers[0].cb();}
  const result=await promise;need(calls.filter(x=>x.name==='afp_trophy_settle').length===1,'mutation repeated');
  return {result,calls:calls.map(x=>x.name),timerCleared:timers.every(t=>t.cleared)};
 }
 const cases=[];
 for(const k of ['lost_reply','throws','draw','seat2','missing','denied','malformed','nonduplicate','wrong_delta','refused','success','lookup_timeout','settle_timeout']){
  const a=await run(before,k),z=await run(after,k);
  need(z.timerCleared,'timer leak');
  if(['lost_reply','throws','draw','seat2'].includes(k))need(!a.result.ok&&z.result.ok&&z.result.duplicate===true&&z.result.applied===false&&z.calls.length===2,'recovery '+k);
  else if(['success','refused','settle_timeout'].includes(k))need(JSON.stringify(a)===JSON.stringify(z),'regression '+k);
  else need(!z.result.ok&&z.calls.length===2,'fail closed '+k);
  cases.push({case:k,before:a,after:z});
 }
 return {cases,edits:41,syntax:true,reverse:true};
}
module.exports={audit};
if(require.main===module){const fs=require('node:fs'),crypto=require('node:crypto'),bytes=fs.readFileSync(process.argv[2]);need(crypto.createHash('sha1').update('blob '+bytes.length+'\0').update(bytes).digest('hex')==='324d891a17a559e8013bcda0c88279010cd46fa1','wrong private source');audit(bytes.toString('utf8'),require('./wire-server.cjs').wire).then(x=>console.log(JSON.stringify(x,null,2))).catch(e=>{console.error(e);process.exitCode=1;});}
