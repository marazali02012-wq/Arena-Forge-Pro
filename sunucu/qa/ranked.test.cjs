const assert=require('node:assert/strict'),{checkTerminal,validReceipt}=require('../ranked.cjs');
require('node:test')('ranked outcomes require terminal evidence and correctly bound receipt',()=>{
 const room={id:'m',modeId:'arena',maxHp:{a:100,e:200},lastState:{elapsed:180,a:[60],e:[80]},
   terminal:{matchId:'m',winnerSeat:1,resultReason:'timeout',resultId:'r'},results:[{resultId:'r',reason:'timeout'},{resultId:'r',reason:'timeout'}]};
 assert.equal(checkTerminal(room,1,'timeout'),null);
 room.lastState.e=[160];assert.equal(checkTerminal(room,1,'timeout'),'health_winner_mismatch');
 room.terminal=null;assert(checkTerminal(room,1,'timeout'));
 assert(checkTerminal(room,1,'concede'));room.concedeFrom=2;assert.equal(checkTerminal(room,1,'concede'),null);
 const r={ok:true,applied:true,winner:{user_id:'a',after:20,delta:20},loser:{user_id:'b',after:0,delta:-3}};
 assert(validReceipt(r,'a','b',false));assert(!validReceipt(r,'b','a',false));assert(!validReceipt(r,'a','b',true));
});
