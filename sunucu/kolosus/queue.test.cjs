const {createQueue}=require('./queue.cjs');
const {createSession}=require('./session.cjs');
const assert=require('node:assert/strict');
class Peer extends require('node:events').EventEmitter{
 readyState=1;
 send(raw){this.last=JSON.parse(raw)}
 close(){this.readyState=3;this.emit('close')}
}
require('node:test')('match only four distinct online accounts and reserve rejoin seat',()=>{
 let matches=0;
 const q=createQueue((id,ids)=>{
   matches++;assert.deepEqual(ids,['a','b','c','d']);
   return createSession(id,{},{});
 });
 const req={modeId:'colossus',partySize:4};
 const join=(id,matchId)=>{const peer=new Peer();assert(q.route(id,peer,{...req,matchId}));return peer};
 assert.equal(q.route('a',new Peer(),{...req,partySize:2}),false);
 assert.equal(q.route('a',new Peer(),{...req,modeId:'arena'}),false);
 join('a');join('left').close();join('b');
 assert.equal(join('a').readyState,3);
 const c=join('c');assert.equal(matches,0);assert.equal(c.last.queueSize,3);
 join('d');assert.equal(matches,1);assert.equal(c.last.seat,3);
 const id=c.last.matchId;
 c.close();assert.equal(join('other',id).readyState,3);
 assert.equal(join('c',id).last.seat,3);
});
