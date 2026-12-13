'use strict';
// Diagnostic only: trace the exact Duet host's terminal calls with controlled dependencies.
// This is NOT a real battle or PostgreSQL test. Never connects to an external service.
const fs=require('node:fs'),assert=require('node:assert/strict'),{test}=require('node:test'),{createHash}=require('node:crypto');
const raw=fs.readFileSync(process.env.AFP_HOST,'utf8');
const b=Buffer.from(raw);assert.equal(createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex'),'cc80bb00c486b5cc691dfbcb6074dda68606a223','upstream changed: re-audit');
async function trace(mode,useJournal){
 let tick;const calls=[],messages=[];
 const verdict={winnerSeat:1,captures:{1:2,2:1}},browser={launch:async()=>({close:async()=>{}})};
 const module={exports:{}},deps={
 './referee.cjs':{compile:()=>'',openDuel:async()=>({step:async()=>({verdict}),view:async i=>({seat:i,snapshot:{elapsed:56.8}}),play:async()=>true})},
 '../kolosus/profiles.cjs':{gearSlots:()=>[],loadProfiles:async()=>[{},{}]},
 'node:crypto':{randomUUID:()=>'room',randomInt:()=>1,createHash},playwright:{chromium:browser},
 '../headless/rng-split.cjs':{initFor:()=>()=>{}},'../headless/browser.cjs':{readPack:()=>({mode:'arena'}),packSource:()=>'',chromium:()=>browser}};
 new Function('require','module','console','setInterval','clearInterval',raw)(k=>{if(!(k in deps))throw Error(k);return deps[k]},module,{error(){},warn(){}},fn=>{tick=fn;return 1},()=>{tick=null});
 const admin={from:()=>({select:()=>({in:async()=>({data:['a','b'].map(user_id=>({user_id,server_managed:true}))})})}),rpc:async(name,args)=>{calls.push({name,args});return {data:2}}};
 const host=module.exports.factory({AFP_REFEREE_ENGINE:'vm'},admin);
 if(useJournal)await host.restore({load:async()=>[],open:async(...args)=>calls.push({name:'journal.open',args}),step:async(...args)=>calls.push({name:'journal.step',args}),finish:async(...args)=>{calls.push({name:'journal.finish',args});return 2},abort:async()=>{throw Error('unexpected abort')}});
 const ws=()=>({nativeDuel:true,readyState:1,bufferedAmount:0,once(){},send(s){messages.push(JSON.parse(s))},close(){this.readyState=3}});
 await host.start(mode,['a','b'].map(id=>({ws:ws(),user:{id},trophies:100})));
 assert.ok(tick);await tick();for(let i=0;i<20;i++)await Promise.resolve();
 assert.equal(messages.filter(m=>m.type==='battle_result').length,2);
 return calls;
}
for(const mode of ['arena','flag'])for(const journal of [false,true])test(mode+' '+(journal?'journal':'direct')+': document current terminal contract',async()=>{
 const calls=await trace(mode,journal);
 assert.deepEqual(calls.map(x=>x.name),journal?['journal.open','journal.step','journal.finish']:['afp_native_finish']);
 const terminal=calls.at(-1);
 if(journal)assert.deepEqual(terminal.args,['room',1,[2,1]]);
 else assert.deepEqual(terminal.args,{p_room:'room',p_mode:mode,p_users:['a','b'],p_winner:1,p_stage:mode==='arena'?[100,100]:[0,0],p_captures:[2,1]});
 console.log(JSON.stringify({mode,journal,terminal,fixtureElapsed:56.8,explicitDurationForwarded:false}));
});
