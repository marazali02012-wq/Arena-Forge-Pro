const {openDuel,compile}=require('./referee.cjs'),assert=require('node:assert/strict');
require('node:test')('native two-seat referee computes terminal state without client verdicts',async t=>{
 const html=compile(process.env.AFP_FOUR_HTML);
 const b=await require('playwright').chromium.launch({executablePath:process.env.CHROMIUM,args:['--disable-gpu']});
 t.after(()=>b.close());
 for(const mode of (process.env.TEST_MODES||'arena secret dark flag').split(' ')){
  const d=await openDuel(b,html,{mode,id:'test',seed:4321});
  const base={matchId:'test',type:'play',lane:1,x:.35,seq:1};
  assert.equal(await d.play(1,{...base,type:'result',winnerSeat:1}),false);
  let stat=await d.step(60);
  for(const i of [1,2]){
    const {own}=await d.view(i);let ok=false;
    for(const cardId of own.hand){
      const cmd={...base,cardId,side:'enemy',power:999999};
      if(await d.play(i,cmd)){
        assert.equal(await d.play(i,cmd),false);ok=true;break;
      }
    }
    assert(ok,mode+' seat '+i+' '+JSON.stringify(own.hand));
  }
  for(let i=0;i<18&&!stat.verdict;i++)stat=await d.step(200);
  console.log(mode,stat.elapsed,stat.verdict,stat.damage);
  assert([0,1,2].includes(stat.verdict?.winnerSeat));
  assert.deepEqual((await d.step()).verdict,stat.verdict);
  await d.close();
 }
});
