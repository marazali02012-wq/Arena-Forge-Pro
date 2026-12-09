'use strict';
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict'),{test}=require('node:test');
const old=fs.readFileSync(process.env.AFP_BASE,'utf8'),src=fs.readFileSync(process.env.AFP_HTML,'utf8');
const part=(s,a,b)=>{const i=s.indexOf(a),j=s.indexOf(b,i+1);assert(i>=0&&j>i);return s.slice(i,j);};
function run(s){
 const calls=[],c={window:{},elapsed:0,playing:true,gameMode:'duel',units:[],onlineCtx:()=>({modeId:'colossus',authority:true}),clamp:(n,a,b)=>Math.max(a,Math.min(b,n)),showBattleEvent:m=>calls.push(['event',m]),af327DealDamage:(u,n,o)=>{calls.push(['damage',u.id,n,o]);u.hp=Math.max(0,u.hp-n);},endGame:(...args)=>calls.push(['end',...args])};vm.createContext(c);
 vm.runInContext(part(s,' function newColossusState(){',' function initColossusContext('),c);c.window.__AFPColossusState=c.newColossusState();
 vm.runInContext(part(s,s.includes(' function afpColossusObjectiveStep(')?' function afpColossusObjectiveStep(':' function colossusStep(){',' const tickWithColossus=tick;'),c);
 return {c,calls};
}
const json=x=>JSON.parse(JSON.stringify(x));
function legacySeat(s,seat,mode='colossus'){
 const calls=[],api={},c={api,window:{__AFPOnlineContext:{}},oldStart:(...a)=>{calls.push(a);return {ok:true}},newColossusState:()=>({hp:1000}),showNotice:()=>{}};vm.createContext(c);vm.runInContext(part(s,'  api.startOnlineBattle=function(modeId,seed,opponent,matchId,seat){','  const oldCreate=api.createOnlineSnapshot;'),c);
 return {calls,c,start:()=>api.startOnlineBattle(mode,1,{},'match',seat)};
}
test('legacy two-seat client rejects third/fourth and invalid seats before mutating any game state',()=>{
 for(const seat of [0,3,4,undefined,NaN,1.5]){const a=legacySeat(src,seat);assert.throws(a.start,/Kolosus motoru/);assert.equal(a.calls.length,0);assert.deepEqual(json(a.c.window.__AFPOnlineContext),{});}
});
test('existing first and second seats and other modes preserve start results',()=>{for(const seat of [1,2]){const a=legacySeat(src,seat),r=a.start();assert.equal(a.calls.length,1);assert.equal(r.modeId,'colossus');assert.equal(a.c.window.__AFPOnlineContext.seat,seat);}const a=legacySeat(src,2,'arena');assert.equal(a.start().ok,true);assert.equal(a.calls[0][0],'arena');});
test('exact old/new objective parity over 3600 clock frames, both teams, capture, damage, reset, score',()=>{
 const a=run(old),b=run(src);let seed=317;const random=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);let captures=new Set(),resets=0,damages=0;
 for(let i=1;i<=3600;i++){
  const team=i%1000<650?'ally':'enemy';const units=Array.from({length:10},(_,j)=>({id:j,team:j<8?team:team==='ally'?'enemy':'ally',x:.26+random()*.48,lane:j%3,hp:100+random()*100,mass:.5+random()*3}));
  for(const f of [a,b]){f.c.elapsed=i*.05;f.c.units=json(units);f.c.colossusStep();}
  assert.deepEqual(json(b.c.window.__AFPColossusState),json(a.c.window.__AFPColossusState));assert.deepEqual(json(b.calls),json(a.calls));assert.deepEqual(json(b.c.units),json(a.c.units));
  captures.add(b.c.window.__AFPColossusState.owner);resets+=b.calls.filter(x=>x[0]==='event').length;damages+=b.calls.filter(x=>x[0]==='damage').length;a.calls.length=b.calls.length=0;
 }
 assert(captures.has('ally')&&captures.has('enemy')&&resets>0&&damages>0,{captures:[...captures],resets,damages});console.log({frames:3600,captures:[...captures],resets,damages});
});
test('objective step leaves nonauthority, other modes, stopped games untouched',()=>{const f=run(src);f.c.elapsed=10;for(const set of [{onlineCtx:()=>({modeId:'colossus',authority:false})},{onlineCtx:()=>({modeId:'arena',authority:true})},{onlineCtx:()=>({modeId:'colossus',authority:true}),playing:false}]){Object.assign(f.c,set);f.c.colossusStep();assert.equal(f.c.window.__AFPColossusState.lastElapsed,0);}});
