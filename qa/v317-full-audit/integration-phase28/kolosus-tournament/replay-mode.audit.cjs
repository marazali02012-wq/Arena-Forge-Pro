'use strict';
// Exact frozen client, extracted original startup and recorder; isolated engine/UI mocks.
const fs=require('node:fs'),crypto=require('node:crypto'),vm=require('node:vm'),a=require('node:assert/strict');
const SHA='80796b2f86ad073f2c23bc89f34491804bd0152e46c4d9590aaa6f8933eb130d';
function prepare(raw){
 a.equal(crypto.createHash('sha256').update(raw).digest('hex'),SHA);
 const original=raw.toString('utf8');let candidate=original;const edits=[];
 function edit(from,to){a.equal(candidate.split(from).length,2,'unique anchor');candidate=candidate.replace(from,to);edits.push([from,to]);}
 edit('startOnlineBattle:function(modeId,seed,opponentCommander,matchId,seat){','startOnlineBattle:function(modeId,seed,opponentCommander,matchId,seat,deferReplay=false){');
 edit('if(onlineSeat===1){try{AFPReplay.begin({modeId,seed:ctx.seed,opponentCommander:oc,matchId,seat:onlineSeat});}catch(_){}}','if(onlineSeat===1&&!deferReplay){try{AFPReplay.begin({modeId,seed:ctx.seed,opponentCommander:oc,matchId,seat:onlineSeat});}catch(_){}}');
 edit("const result=oldStart.call(this,'arena',seed,opponent,matchId,seat);","const result=oldStart.call(this,'arena',seed,opponent,matchId,seat,modeId==='colossus');");
 edit("if(modeId==='colossus'){window.__AFPColossusState=newColossusState();try{showNotice('KRİSTAL KOLOS SINAVI · MERKEZİ KONTROL ET');}catch(_){}}", "if(modeId==='colossus'){window.__AFPColossusState=newColossusState();if(c.authority){try{AFPReplay.begin({modeId:'colossus',seed:c.seed,opponentCommander:opponent,matchId,seat:c.seat});}catch(_){}}try{showNotice('KRİSTAL KOLOS SINAVI · MERKEZİ KONTROL ET');}catch(_){}}");
 let back=candidate;for(const [from,to] of [...edits].reverse()){a.equal(back.split(to).length,2);back=back.replace(to,from);}a.equal(back,original);
 return {original,candidate,edits};
}
function cut(s,start,end){const i=s.indexOf(start),j=s.indexOf(end,i+start.length);a.ok(i>=0&&j>i,start);return s.slice(i,j);}
function fixture(s,opt={}){
 const calls=[],begins=[],events=[];
 const env={elapsed:0,gold:5,energyCap:5,enemyEnergy:5,enemyEnergyCap:5,enemySharedHP:39819,allySharedHP:39819,baseHP:39819,units:[],W:740,H:360,DPR:1,gameSpeed:1,playing:false,gameMode:'',battlePaused:false,af316Raf:0,af35ForcedKind:null,af35ForcedDiff:null,af327S:{type:'hero'},af330Match:{},AF332_HEROES:{hero:{spells:['a','b']}},AF332_SPELLS:{a:{},b:{}},$:()=>null,endGame:()=>{},showNotice:()=>{},document:{querySelector:()=>({content:'qa'})},localStorage:{getItem:()=>'{"qa":true}'},btoa:s=>Buffer.from(s,'binary').toString('base64'),atob:s=>Buffer.from(s,'base64').toString('binary'),setTimeout,cancelAnimationFrame:()=>{},CustomEvent:class{constructor(type){this.type=type;}},Date,window:{innerWidth:740,innerHeight:360,requestAnimationFrame:()=>0,dispatchEvent:e=>events.push(e.type)}};
 env.window.startGame=mode=>{calls.push(mode);if(opt.throwStart)throw Error('engine failed');env.elapsed=0;env.playing=true;env.gameMode=mode;};
 env.window.AFP36={start:mode=>{calls.push(mode);env.elapsed=0;env.playing=true;env.gameMode=mode;return {ok:true}}};
 vm.createContext(env);
 vm.runInContext(cut(s,'var AFPReplay=(function(){','window.AFPReplay=Object.freeze')+'\nthis.replay=AFPReplay;',env);
 const begin=env.replay.begin;env.replay.begin=info=>{begins.push({mode:info.modeId,objective:!!env.window.__AFPColossusState,ctx:env.window.__AFPOnlineContext?.modeId});return begin(info);};
 const base=cut(s,'startOnlineBattle:function(','  createOnlineSnapshot:function()');
 const init=cut(s,'function newColossusState(){',' function initColossusContext(');
 const wrapper=cut(s,'  const api=window.AFPOnlineBattleInternal,oldStart=api.startOnlineBattle;','  const oldCreate=api.createOnlineSnapshot;');
 vm.runInContext('window.AFPOnlineBattleInternal={'+base+'applyRemoteCommander:()=>'+(!opt.rejectCommander)+'};\n'+init+'\n'+wrapper,env);
 const opponent={hero:'hero',abilities:[{id:'a'},{id:'b'}],netRev:75,userId:'other'};
 const start=(mode,seat=1)=>env.window.AFPOnlineBattleInternal.startOnlineBattle(mode,123,opponent,'qa-match',seat);
 function finish(){env.elapsed+=env.replay.tickDt(.016);env.replay.onEnd(true,'qa');return env.replay.export();}
 env.tick=()=>{env.elapsed+=env.replay.tickDt(.016);env.replay.onEnd(true,'qa');env.playing=false;};
 return {env,opponent,start,finish,calls,begins,events};
}
async function audit(raw){const {original,candidate,edits}=prepare(raw),checks=[];
 for(const mode of ['arena','secret','dark','flag','lhs','colossus'])for(const seat of [1,2]){
  const x=fixture(original),y=fixture(candidate),old=x.start(mode,seat),next=y.start(mode,seat);a.deepEqual(JSON.parse(JSON.stringify(old)),JSON.parse(JSON.stringify(next)));a.deepEqual(x.calls,y.calls);
  const ox=x.finish(),ny=y.finish();if(seat===2){a.equal(ox,null);a.equal(ny,null);a.equal(y.begins.length,0);}else if(mode==='colossus'){a.equal(ox.mode,'arena');a.equal(ny.mode,'colossus');a.equal(ny.seed,123);a.equal(ny.matchId,'qa-match');a.equal(ny.n,1);a.deepEqual(y.begins,[{mode:'colossus',objective:true,ctx:'colossus'}]);a.deepEqual(x.begins,[{mode:'arena',objective:false,ctx:'arena'}]);}else{a.deepEqual(JSON.parse(JSON.stringify(ox)),JSON.parse(JSON.stringify(ny)));a.deepEqual(x.begins,y.begins);}
  checks.push(mode+'_seat'+seat);
 }
 for(const opt of [{throwStart:true},{rejectCommander:true}]){const y=fixture(candidate,opt);a.throws(()=>y.start('colossus'));a.equal(y.begins.length,0);a.equal(y.env.replay.active(),false);checks.push(Object.keys(opt)[0]);}
 {const y=fixture(candidate);y.start('colossus');const rec=y.finish();const before=y.env.replay.last();const r=await y.env.replay.run(rec);a.equal(r.matchedFinal,true);a.equal(y.env.replay.active(),false);a.equal(y.env.replay.last(),before);a.equal(y.env.window.__AFPOnlineContext.modeId,'colossus');a.equal(y.events.length,1);checks.push('replay_no_new_record');}
 // Compose the previously tested replay closure with the four startup edits.
 {const p=require('./replay-prerequisites.cjs').prepare(raw);a.equal(candidate.split(p.original).length,2);const combined=candidate.replace(p.original,p.candidate);const y=fixture(combined);y.start('colossus');const rec=y.finish();a.equal(rec.mode,'colossus');const valid=await y.env.replay.run(rec);a.equal(valid.matchedFinal,true);const wrong=JSON.parse(JSON.stringify(rec));wrong.fin.v='loss';const rejected=await y.env.replay.run(wrong);a.equal(rejected.matchedFinal,false);checks.push('combined_terminal_valid','combined_wrong_winner_rejected');}
 return {sha:SHA,edits:edits.length,checks,scope:'Exact extracted base and wrapper and AFPReplay; mocked battle/UI. No physical or natural online match.'};
}
module.exports={prepare,audit};
if(require.main===module)audit(fs.readFileSync(process.argv[2])).then(r=>console.log(JSON.stringify(r,null,2))).catch(e=>{console.error(e);process.exitCode=1;});
