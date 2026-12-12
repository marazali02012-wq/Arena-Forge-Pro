const vm=require('node:vm'),assert=require('node:assert/strict');
const html=require('node:fs').readFileSync(process.env.AFP_PACKAGE_HTML,'utf8');
const source=html.slice(html.indexOf('window.afpFourSeat=function('),html.indexOf('window.AFPOnlineBattleInternal={'));
require('node:test')('on interrupted 2v2 match, return command ownership to non-network modes exactly once',()=>{
 let calls=0;
 const previous=()=>42,end=()=>{calls++};
 const ctx={AFPOnlineBattleInternal:{commanderSnapshot:()=>({userId:'current'}),startOnlineBattle:(m,s,c)=>assert(!c.userId)},
  cancelAnimationFrame(){},af316Raf:0,AFP_LocalMatchAdapter:{send:previous},endGame:end,__AFPOnlineContext:{}};
 ctx.window=ctx;vm.runInNewContext(source,ctx);
 const session=ctx.afpFourSeat(false,'match',42);
 assert.notEqual(ctx.AFP_LocalMatchAdapter.send,previous);
 session.abort();session.abort();
 assert.equal(ctx.AFP_LocalMatchAdapter.send,previous);
 assert.equal(ctx.endGame,end);assert.equal(calls,1);
});
