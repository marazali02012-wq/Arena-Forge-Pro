const assert=require('node:assert/strict'),vm=require('node:vm');
const html=require('node:fs').readFileSync(process.argv[2],'utf8');
const start=html.indexOf('window.afWarmArenaEntry=function');
assert(start>0);
const src=html.slice(start,html.indexOf('\n};',start)+3);
for(const scenario of ['normal','cancel','hidden','earlyMatch','noIdle','failure']){
 const queue=[],events=[],cards=['basic','basic','afn_donuk_mizrakci','other'];
 const ctx={document:{hidden:false},playing:false,profile:{af333:{sel:0,decks:[{cards}]}},
   HERO_INFO:Object.fromEntries(cards.map(k=>[k,1])),
   requestAnimationFrame:f=>queue.push(f),setTimeout:f=>queue.push(f),
   af366PrewarmArena:id=>events.push(id),AF321:{hasGL(){if(scenario==='failure')throw Error();events.push('GL')}},
   afBattleGhostImage:t=>events.push(t),AFX:{warmCore(i){events.push(i);return i<2}},
   AFNewMinions:{has:t=>t!=='basic',preload:(t,b)=>events.push([t,b])}};
 ctx.window=ctx;
 if(scenario!=='noIdle')ctx.requestIdleCallback=f=>queue.push(f);
 vm.runInNewContext(src,ctx);
 let current=true;
 ctx.afWarmArenaEntry(()=>current);
 assert.equal(events.length,0);
 queue.shift()();
 if(scenario==='cancel')current=false;
 if(scenario==='hidden')ctx.document.hidden=true;
 if(scenario==='earlyMatch')ctx.playing=true;
 for(let i=0;i<32&&queue.length;i++)queue.shift()();
 assert.equal(queue.length,0);
 assert.deepEqual(events,scenario==='failure'?['duel']:['normal','noIdle'].includes(scenario)?
   ['duel','GL','basic',['afn_donuk_mizrakci',true],['other',false],0,1,2]:[]);
 console.log(scenario,'PASS');
}
