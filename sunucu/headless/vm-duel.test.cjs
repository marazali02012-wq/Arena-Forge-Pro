// duel/referee.test.cjs, same assertions, with the VM referee pack instead of Chromium.
const {openDuel}=require('../duel/referee.cjs'),assert=require('node:assert/strict');
const vmh=require('./browser.cjs');
const PIN='35ebb6a9a465aabe3f062fb00fbceb32c11d3098cb1a628bd27c5ec83798403b';
require('node:test')('VM two-seat referee computes terminal state without client verdicts',{skip:!process.env.AFP_DUEL_PACK},async t=>{
 const pack=vmh.readPack(process.env.AFP_DUEL_PACK,PIN);
 const b=await vmh.chromium(pack).launch();
 t.after(()=>b.close());
 for(const mode of (process.env.TEST_MODES||'arena secret dark flag').split(' ')){
  const runs=[];
  for(let k=0;k<2;k++){
   const d=await openDuel(b,vmh.packSource(pack),{mode,id:'test',seed:4321});
   const base={matchId:'test',type:'play',lane:1,x:.35,seq:1};
   assert.equal(await d.play(1,{...base,type:'result',winnerSeat:1}),false);
   let stat=await d.step(60);
   for(const i of [1,2]){
     const {own}=await d.view(i);let ok=false;
     for(const cardId of own.hand){
       const cmd={...base,cardId,side:'enemy',power:999999};
       if(await d.play(i,cmd)){assert.equal(await d.play(i,cmd),false);ok=true;break}
     }
     assert(ok,mode+' seat '+i+' '+JSON.stringify(own.hand));
   }
   for(let i=0;i<18&&!stat.verdict;i++)stat=await d.step(200);
   console.log(mode,k,stat.elapsed,stat.verdict,stat.damage);
   assert([0,1,2].includes(stat.verdict?.winnerSeat));
   assert.deepEqual((await d.step()).verdict,stat.verdict);
   runs.push(JSON.stringify([stat,await d.view(1),await d.view(2)]));
   await d.close();
  }
  assert.equal(runs[0],runs[1],mode+' not repeatable');
 }
});
