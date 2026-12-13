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
require('node:test')('full referee capacity: the next four wait without an error and start when a room is released',()=>{
 let reserved=0,releases=[];
 const createMatch=(id,ids,release)=>{
   if(reserved>=1)throw Error('referee_capacity');
   reserved++;releases.push(()=>{reserved--;release()});
   return createSession(id,{},{});
 };
 createMatch.status=()=>({capacity:1,reserved,blocked:0});
 const q=createQueue(createMatch);
 const req={modeId:'colossus',partySize:4};
 const join=id=>{const peer=new Peer();assert(q.route(id,peer,req));return peer};
 const first=['a','b','c','d'].map(join);
 assert.equal(reserved,1);assert(first.every(p=>p.readyState===1&&p.last.seat));
 const next=['e','f','g','h'].map(join);
 // Queued, not refused: same sockets stay open with queue_waiting.
 assert(next.every(p=>p.readyState===1&&p.last.type==='queue_waiting'&&p.last.queueSize===4));
 assert(q.waitingForRoom('e'));assert(!q.waitingForRoom('a'));
 releases[0]();
 return new Promise(r=>setImmediate(r)).then(()=>{
   assert.equal(reserved,1);
   assert(next.every(p=>p.readyState===1&&p.last.seat));
   assert(!q.waitingForRoom('e'));
 });
});
