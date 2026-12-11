'use strict';
// Isolated diagnostic candidate. Never write the frozen HTML or verified receipts.
const fs=require('node:fs'), crypto=require('node:crypto'), vm=require('node:vm'), a=require('node:assert/strict');
const SHA='80796b2f86ad073f2c23bc89f34491804bd0152e46c4d9590aaa6f8933eb130d';
function prepare(raw){
 a.equal(crypto.createHash('sha256').update(raw).digest('hex'),SHA);
 const html=raw.toString('utf8'),start=html.indexOf('var AFPReplay=(function(){'),end=html.indexOf('window.AFPReplay=Object.freeze',start);
 a.ok(start>=0&&end>start);const original=html.slice(start,end);
 a.ok(html.includes("const result=oldStart.call(this,'arena',seed,opponent,matchId,seat);"));
 a.ok(html.includes('AFPReplay.begin({modeId,seed:ctx.seed,opponentCommander:oc,matchId,seat:onlineSeat})'));
 let candidate=original;const edits=[];
 function edit(x,y){a.equal(candidate.split(x).length,2,x);candidate=candidate.replace(x,y);edits.push([x,y]);}
 edit('  return ((a>>>0).toString(16).padStart(8,\'0\')+(b>>>0).toString(16).padStart(8,\'0\'));',`  // Objective state is gameplay, not presentation. Never certify an Arena digest as Kolosus.
  const c=window.__AFPOnlineContext,o=window.__AFPColossusState;
  if(c?.modeId==='colossus'){
   if(!o||!o.score)throw Error('missing_colossus_objective');
   mix(['colossus',r(o.hp,1000000),r(o.maxHp,1000000),r(o.control,1000000),o.owner||'',r(o.x,1000000),r(o.score.ally,1000000),r(o.score.enemy,1000000),o.pulse,o.phase,r(o.lastElapsed,1000000),r(o.lastPulseAt,1000000)].join('|'));
  }
  return ((a>>>0).toString(16).padStart(8,'0')+(b>>>0).toString(16).padStart(8,'0'));`);
 edit('  const dts=dec(exp.dt);if(dts.length!==exp.n)throw new Error(\'kare süresi sayısı uyuşmuyor\');',`  const dts=dec(exp.dt);if(dts.length!==exp.n)throw new Error('kare süresi sayısı uyuşmuyor');
  if(exp.mode==='colossus'){
   if(exp.seat!==1||exp.bad||!Number.isInteger(exp.seed)||exp.seed<=0||exp.seed>0xffffffff||!Number.isInteger(exp.n)||exp.n<1||exp.n>MAX_FRAMES||dts.some(d=>!Number.isInteger(d)||d<=0||d>100000)||enc(dts)!==exp.dt)throw Error('invalid_colossus_frames');
   if(!exp.fin||!['win','loss','draw'].includes(exp.fin.v)||exp.fin.f!==exp.n||!Array.isArray(exp.cmds)||exp.cmds.length>4000||!Array.isArray(exp.ck))throw Error('invalid_colossus_replay');
   if(exp.cmds.some((x,i)=>!Array.isArray(x)||x.length!==3||!Number.isInteger(x[0])||x[0]<0||x[0]>exp.n||(i&&x[0]<exp.cmds[i-1][0])||!['L','R'].includes(x[1])||!x[2]||typeof x[2]!=='object'))throw Error('invalid_colossus_commands');
   if(exp.ck.length!==Math.floor(exp.n/CK_EVERY)||exp.ck.some((x,i)=>!Array.isArray(x)||x[0]!==CK_EVERY*(i+1)||typeof x[1]!=='string'))throw Error('invalid_colossus_checkpoints');
  }`);
 edit('matchedFinal:!!exp.fin&&fin.hash===exp.fin.hash,expectedFin:exp.fin||null',`matchedFinal:!!exp.fin&&fin.hash===exp.fin.hash&&(exp.mode!=='colossus'||(!!rp.fin&&rp.i===exp.n&&ci===cmds.length&&fin.v===exp.fin.v&&errs.length===0&&rp.mism.length===0)),expectedFin:exp.fin||null`);
 let back=candidate;for(const [x,y] of [...edits].reverse()){a.equal(back.split(y).length,2);back=back.replace(y,x);}a.equal(back,original);new Function(candidate);
 return {original,candidate,edits:edits.length};
}
function fixture(src,mode='colossus'){
 const env={elapsed:0,gold:5,energyCap:5,enemyEnergy:5,enemyEnergyCap:5,enemySharedHP:39819,allySharedHP:39819,baseHP:39819,units:[],W:740,H:360,DPR:1,gameSpeed:1,playing:true,battlePaused:false,af316Raf:0,
  document:{querySelector:()=>({content:'qa'})},localStorage:{getItem:()=>''},btoa:s=>Buffer.from(s,'binary').toString('base64'),atob:s=>Buffer.from(s,'base64').toString('binary'),setTimeout, cancelAnimationFrame:()=>{},CustomEvent:class{},
  window:{innerWidth:740,innerHeight:360,requestAnimationFrame:()=>0,dispatchEvent:()=>{},__AFPOnlineContext:{modeId:mode},__AFPColossusState:{hp:1000,maxHp:1000,control:0,owner:null,x:.5,score:{ally:0,enemy:0},pulse:0,phase:1,lastElapsed:0,lastPulseAt:0}}};
 env.window.AFPOnlineBattleInternal={startOnlineBattle(m){env.window.__AFPOnlineContext.modeId=m;env.playing=true;env.elapsed=0;},applyRemoteCommand(c){if(c.type==='throw')throw Error('remote failure');}};
 env.af330Command=c=>{if(c.type==='throw')throw Error('local failure');};
 vm.createContext(env);vm.runInContext(src+'\nthis.api=AFPReplay;',env);
 const api=env.api;
 env.tick=()=>{env.elapsed+=api.tickDt(.016);if(env.finishAt&&env.elapsed>=env.finishAt){api.onEnd(env.win,'objective');env.playing=false;}};
 const make=()=>({v:1,mode,seat:1,seed:1,matchId:'qa',n:1,dt:Buffer.from([128,125]).toString('base64'),cmds:[],ck:[],bad:null,fin:{f:1,v:'win',hash:''},vp:{W:740,H:360}});
 return {env,api,make};
}
async function audit(raw){
 const {original,candidate,edits}=prepare(raw),checks=[];
 const old=fixture(original),next=fixture(candidate);
 const oh=old.api.digest(),nh=next.api.digest();
 for(const [name,change] of [['score',o=>o.score.ally=50],['control',o=>o.control=55],['owner',o=>o.owner='ally'],['pulse',o=>o.pulse=2],['hp',o=>o.hp=10],['phase',o=>o.phase=3],['pulse_clock',o=>o.lastPulseAt=5]]){
  const x=fixture(original),y=fixture(candidate);change(x.env.window.__AFPColossusState);change(y.env.window.__AFPColossusState);a.equal(x.api.digest(),oh);a.notEqual(y.api.digest(),nh);checks.push('digest_'+name);
 }
 a.equal(fixture(original,'arena').api.digest(),fixture(candidate,'arena').api.digest());checks.push('arena_digest_unchanged');
 async function run(src,kind){const f=fixture(src),e=f.make();f.env.elapsed=.016;e.fin.hash=f.api.digest();f.env.elapsed=0;
  if(kind==='valid'||kind==='wrong_winner'||kind==='command_error'){f.env.finishAt=.016;f.env.win=kind!=='wrong_winner';}
  if(kind==='command_error')e.cmds=[[0,'L',{type:'throw'}]];
  if(kind==='bad_seat')e.seat=2;
  if(kind==='bad_record')e.bad='resized';
  if(kind==='bad_dt')e.dt=Buffer.from([128,125,128]).toString('base64');
  if(kind==='bad_command_frame')e.cmds=[[2,'R',{type:'playCard'}]];
  if(kind==='bad_checkpoint')e.ck=[[1,'forged']];
  if(kind==='bad_final_frame')e.fin.f=2;
  try{return await f.api.run(e);}catch(error){return {rejected:String(error.message)};}}
 for(const k of ['valid','exhausted','wrong_winner','command_error','bad_seat','bad_record','bad_dt','bad_command_frame','bad_checkpoint','bad_final_frame']){
  const x=await run(original,k),y=await run(candidate,k);
  a.equal(x.matchedFinal,true,k+' RED');if(k==='valid')a.equal(y.matchedFinal,true);else a.ok(y.rejected||y.matchedFinal===false,k);checks.push(k);
 }
 return {sha:SHA,edits,checks,scope:'Actual extracted AFPReplay; synthetic tick/command fixture. No independent combat verification, no HTML change.'};
}
module.exports={prepare,audit};
if(require.main===module)audit(fs.readFileSync(process.argv[2])).then(r=>console.log(JSON.stringify(r,null,2))).catch(e=>{console.error(e);process.exitCode=1;});
