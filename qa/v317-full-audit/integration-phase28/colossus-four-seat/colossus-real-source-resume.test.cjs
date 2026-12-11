'use strict';
// Isolated M01 pilot on a hash-approved full HTML source. No browser/UI, live
// authentication, wallet, or complete four-player game-engine claim.
const {test}=require('node:test'),a=require('node:assert/strict');
const {Session,ids,MAX_TICKS}=require('./colossus-session.cjs').loadSession(process.env.EXACT_HTML);
const users=['a','b','c','d'],sockets=['s1','s2','s3','s4'],type='af37_kilicli_asker';
const deck=[type,...ids.filter(x=>x!==type).slice(0,11)],stats={hp:100,atk:20,speed:.012,mass:100,power:20,period:1,level:1};
const fresh=()=>new Session({roomId:'real-source-resume',userIds:users,rosters:Object.fromEntries(users.map(x=>[x,ids])),statsFor:()=>stats,seed:12345});
const ready=()=>{const s=fresh();sockets.forEach((x,i)=>s.connect(x,users[i],0));sockets.forEach(x=>s.receive(x,{type:'ready'}));return s;};
const setup=(s,x)=>s.receive(x,{type:'setup',data:{deck}});
const started=()=>{const s=ready();sockets.forEach(x=>setup(s,x));return s;};
const snap=frames=>frames.filter(x=>x.frame.type==='pilot_snapshot');
const recipients=frames=>snap(frames).map(x=>x.socket).sort();
const read=(s,x)=>snap(s.snapshots()).find(e=>e.socket===x).frame;
const play=(s,x,card,sequence=1)=>s.receive(x,{type:'command',sequence,data:{type:'play',cardId:card.id,lane:1,x:.2}});
const resume=(s,x,id,cursor)=>s.connect(x,id,cursor,{replaceExisting:true});
function actor(s){for(const x of sockets){const r=read(s,x).own,c=r.hand.find(y=>y.type===type&&y.cost<=r.gold);if(c)return [x,c];}a.fail('no opening M01');}
test('real-source boss pilot resumes overlapping connection, keeps same tick and terminal for all four seats',()=>{
 const s=started(),[x,card]=actor(s);play(s,x,card);
 for(let i=0;i<20;i++)s.tick();
 const old=sockets.find(y=>y!==x),user=users[sockets.indexOf(old)],before=read(s,old);
 const out=resume(s,'replacement',user,0);
 a.deepEqual(recipients(out),['replacement']);
 a.equal(snap(out)[0].frame.fingerprint,before.fingerprint);a.deepEqual(snap(out)[0].frame.own,before.own);
 a.equal(out.filter(e=>e.socket===old&&e.frame.type==='connection_replaced').length,1);
 a.deepEqual(out.filter(e=>e.socket==='replacement'&&e.frame.type==='replay').flatMap(e=>e.frame.events.map(v=>v.serverSequence)),[1]);
 a.throws(()=>s.receive(old,{type:'ready'}),/not_connected/);a.deepEqual(s.disconnect(old),[]);
 const expected=sockets.filter(y=>y!==old).concat('replacement').sort();
 let end,damaged=false;
 for(let i=20;i<MAX_TICKS&&s.phase()==='started';i++){
  end=s.tick();a.deepEqual(recipients(end),expected);
  a.equal(new Set(snap(end).map(e=>e.frame.fingerprint)).size,1);
  const objective=snap(end)[0].frame.shared.objective;damaged||=objective.hp<objective.maxHp;
 }
 a.equal(s.phase(),'ended');a.ok(damaged);const result=read(s,x).shared.result;a.notEqual(result.winner,'draw');
 const terminals=end.filter(e=>e.frame.type==='battle_end');a.equal(terminals.length,4);a.ok(terminals.every(e=>JSON.stringify(e.frame.result)===JSON.stringify(result)));
 const after=resume(s,'readback',user,0);a.deepEqual(after.map(e=>e.frame.type),['pilot_snapshot','battle_end']);a.deepEqual(after[1].frame.result,result);
 a.deepEqual(recipients(s.snapshots()),expected);a.throws(()=>s.receive('readback',{type:'ready'}),/not_connected/);
});
test('real-source setup reconnect starts only once and sends identical initial state to all four',()=>{
 const s=ready();setup(s,'s4');s.disconnect('s4');sockets.slice(0,3).forEach(x=>setup(s,x));a.equal(s.phase(),'waiting');
 const out=s.connect('replacement','d',0);a.equal(out.filter(e=>e.frame.type==='battle_start').length,4);a.deepEqual(recipients(out),['replacement','s1','s2','s3']);
 a.equal(new Set(snap(out).map(e=>e.frame.fingerprint)).size,1);a.ok(snap(out).every(e=>e.frame.shared.tick===0));
 a.equal(snap(s.tick())[0].frame.shared.tick,1);
});
test('invalid resume leaves genuine resource state and active sockets intact',()=>{
 const s=started(),[x,card]=actor(s);play(s,x,card);const before=s.snapshots();
 a.throws(()=>resume(s,'replacement','d',2),/invalid_replay_cursor/);a.deepEqual(s.snapshots(),before);
 a.throws(()=>s.connect('duplicate','d',1),/already_connected/);a.deepEqual(s.snapshots(),before);
});
