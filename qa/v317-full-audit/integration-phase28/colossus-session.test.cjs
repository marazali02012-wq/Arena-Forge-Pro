'use strict';
const {test}=require('node:test'),a=require('node:assert/strict');
const {Session,ids,MAX_TICKS}=require('./colossus-session.cjs').loadSession(process.env.EXACT_HTML);
const users=['a','b','c','d'],socks=['s1','s2','s3','s4'],type='af37_kilicli_asker';
const deck=[type,...ids.filter(x=>x!==type).slice(0,11)],stats={hp:100,atk:20,speed:.08,mass:100,power:20,period:1,level:1};
function fresh(unitStats=stats){return new Session({roomId:'session-fixture',userIds:users,rosters:Object.fromEntries(users.map(u=>[u,ids])),statsFor:()=>unitStats,seed:12345});}
function fixture(unitStats){const s=fresh(unitStats);socks.forEach((sock,i)=>s.connect(sock,users[i]));socks.forEach(sock=>s.receive(sock,{type:'ready'}));socks.forEach(sock=>s.receive(sock,{type:'setup',data:{deck}}));return s;}
const read=(s,sock)=>s.snapshots().find(e=>e.socket===sock).frame;
const play=(s,sock,c,seq=1,lane=1)=>s.receive(sock,{type:'command',sequence:seq,data:{type:'play',cardId:c.id,lane,x:.2}});
function m01(s){for(const sock of socks){const c=read(s,sock).own.hand.find(c=>c.type===type&&c.cost<=read(s,sock).own.gold);if(c)return [sock,c];}throw Error('fixture lacks M01');}
test('four connections and setup gate, snapshots start together',()=>{const s=fresh();socks.slice(0,3).forEach((x,i)=>s.connect(x,users[i]));a.throws(()=>s.tick(),/not_started/);s.connect(socks[3],users[3]);socks.forEach(x=>s.receive(x,{type:'ready'}));socks.slice(0,3).forEach(x=>s.receive(x,{type:'setup',data:{deck}}));a.throws(()=>s.tick(),/not_started/);const f=s.receive(socks[3],{type:'setup',data:{deck}});a.equal(f.filter(x=>x.frame.type==='battle_start').length,4);a.equal(f.filter(x=>x.frame.type==='pilot_snapshot').length,4);a.equal(s.phase(),'started');});
test('unsupported affordable card never charges or poisons field',()=>{const s=fixture(),[sock,c]=m01(s);const pre=read(s,sock),other=pre.own.hand.find(x=>x.type!==type&&x.cost<=pre.own.gold);a(other);a.throws(()=>play(s,sock,other),/invalid_command/);a.deepEqual(read(s,sock),pre);play(s,sock,c);a.equal(s.tick().filter(x=>x.frame.type==='pilot_snapshot').length,4);});
test('four canonical fingerprints and private owner resources, replay gets current state',()=>{const s=fixture(),[sock,c]=m01(s);play(s,sock,c);const v=s.tick();a.equal(new Set(v.map(x=>x.frame.fingerprint)).size,1);a(v.every(x=>!('otherResources' in x.frame)));a.equal(read(s,sock).own.gold,2-c.cost);const drop=socks.find(x=>x!==sock),id=users[socks.indexOf(drop)];s.disconnect(drop);for(let i=0;i<100;i++)s.tick();const out=s.connect('rejoin',id,0);const replay=out.filter(x=>x.socket==='rejoin'&&x.frame.type==='replay');a.equal(replay.flatMap(x=>x.frame.events).length,1);const snap=out.find(x=>x.frame.type==='pilot_snapshot').frame;a.equal(snap.shared.tick,101);a.equal(snap.fingerprint,read(s,sock).fingerprint);a.throws(()=>s.receive(drop,{type:'ready'}),/not_connected/);});
test('client cannot tick or finish, duplicate command never spawns again',()=>{const s=fixture(),[sock,c]=m01(s);play(s,sock,c);const before=read(s,sock);a.throws(()=>play(s,sock,c),/invalid_sequence/);for(const t of ['tick','finish','battle_end','snapshot'])a.throws(()=>s.receive(sock,{type:t,winner:'A'}),/unsupported_message/);a.deepEqual(read(s,sock),before);});
test('180-second natural empty field draw, exactly one terminal per connected seat',()=>{const s=fixture();let out;for(let i=0;i<MAX_TICKS;i++){out=s.tick();if(i<MAX_TICKS-1)a.equal(s.phase(),'started');}a.equal(s.phase(),'ended');const terminal=out.filter(x=>x.frame.type==='battle_end');a.equal(terminal.length,4);a(terminal.every(x=>x.frame.result.winner==='draw'&&x.frame.result.reason==='time_limit'));a.equal(read(s,'s1').shared.tick,4500);a.throws(()=>s.tick(),/not_started/);a.throws(()=>s.receive('s1',{type:'command',sequence:1,data:{}}),/ended/);});
test('two independently constructed pilots match every tick under same commands',()=>{const a1=fixture(),b=fixture(),[sock,c]=m01(a1);play(a1,sock,c);play(b,sock,c);for(let i=0;i<700;i++){const x=a1.tick(),y=b.tick();a.deepEqual(x,y);if(a1.phase()==='ended')break;}});
test('a disconnected seat recovers the immutable boss result without reentering combat',()=>{
 const s=fixture({...stats,speed:.012});
 const [actor,card]=m01(s);
 play(s,actor,card);
 const departed=socks.find(sock=>sock!==actor),userId=users[socks.indexOf(departed)];
 s.disconnect(departed);
 let frames,lowestBossHp=Infinity;
 while(s.phase()==='started'){
  frames=s.tick();
  lowestBossHp=Math.min(lowestBossHp,read(s,actor).shared.objective.hp);
 }
 const snapshot=read(s,actor);
 const outcome=snapshot.shared.result;
 a(lowestBossHp<snapshot.shared.objective.maxHp);
 a.notEqual(outcome.winner,'draw');
 a.equal(frames.filter(x=>x.frame.type==='battle_end').length,3);
 const recovery=s.connect('returning',userId,0);
 a.deepEqual(recovery.map(x=>x.frame.type),['pilot_snapshot','battle_end']);
 a.equal(recovery[0].frame.fingerprint,snapshot.fingerprint);
 a.deepEqual(recovery[1].frame.result,outcome);
 a.throws(()=>s.receive('returning',{type:'ready'}),/not_connected/);
 recovery[0].frame.shared.objective.hp=0;
 recovery[0].frame.shared.result.winner='draw';
 recovery[1].frame.result.winner='draw';
 a.deepEqual(s.connect('retry',userId,0).map(x=>x.frame.result??x.frame.fingerprint),[snapshot.fingerprint,outcome]);
});
