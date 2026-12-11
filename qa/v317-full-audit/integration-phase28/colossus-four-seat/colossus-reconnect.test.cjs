'use strict';
const {test}=require('node:test'),a=require('node:assert/strict');
const {ColossusAdapter}=require('./colossus-adapter.cjs');
const users=['a','b','c','d'],sockets=['s1','s2','s3','s4'];
const make=(journalLimit=2048)=>new ColossusAdapter({roomId:'r',userIds:users,journalLimit,validateSetup:d=>d?.deck?.length===12?{deck:d.deck}:null,validateCommand:d=>d?.type==='play'?{type:'play'}:null});
const ready=s=>{sockets.forEach((x,i)=>s.connect(x,users[i]));sockets.forEach(x=>s.receive(x,{type:'ready'}));};
const setup=s=>sockets.forEach(x=>s.receive(x,{type:'setup',data:{deck:Array(12).fill('card')}}));
const play=(s,x,sequence)=>s.receive(x,{type:'command',sequence,data:{type:'play'}});
const start=(limit)=>{const s=make(limit);ready(s);setup(s);return s;};
const frame=(f,type,socket)=>f.find(x=>x.frame.type===type&&(!socket||x.socket===socket))?.frame;
const resume=(s,x,id,cursor)=>s.connect(x,id,cursor,{replaceExisting:true});
test('authenticated overlap resumes same seat, fences old command and late close',()=>{
 const s=start();play(s,'s4',1);play(s,'s1',1);
 const out=resume(s,'new4','d',0);
 a.deepEqual(frame(out,'rejoined','new4').player,{seat:4,team:'B',epoch:2,online:true,ready:true,configured:true,lastSeq:1});
 a.deepEqual(frame(out,'replay','new4').events.map(x=>x.serverSequence),[1,2]);
 a.equal(frame(out,'replay_end','new4').through,2);
 a.ok(frame(out,'connection_replaced','s4'));
 a.ok(!out.some(x=>x.socket==='s4'&&x.frame.type!=='connection_replaced'));
 a.throws(()=>play(s,'s4',2),/not_connected/);a.deepEqual(s.disconnect('s4'),[]);
 a.throws(()=>play(s,'new4',1),/invalid_sequence/);
 const next=play(s,'new4',2);a.equal(next.length,4);a.equal(next[0].frame.event.serverSequence,3);a.equal(next[0].frame.event.seat,4);a.ok(!next.some(x=>x.socket==='s4'));
});
test('ordinary duplicate and invalid identity/cursor cannot evict active seat',()=>{
 const s=start();play(s,'s4',1);
 a.throws(()=>s.connect('dup','d',1),/already_connected/);
 a.throws(()=>resume(s,'s3','d',1),/invalid_socket/);
 a.throws(()=>resume(s,'evil','other',1),/not_member/);
 for(const c of [-1,2,undefined,1.5])a.throws(()=>resume(s,'new','d',c),/invalid_replay_cursor/);
 a.equal(play(s,'s4',2).length,4);
});
test('expired replay refuses replacement without evicting original socket',()=>{
 const s=start(1);play(s,'s4',1);play(s,'s4',2);
 a.throws(()=>resume(s,'new','d',0),/replay_history_unavailable/);
 a.equal(play(s,'s4',3).length,4);
 a.equal(frame(resume(s,'new','d',2),'rejoined').player.lastSeq,3);
});
test('normal disconnect and reconnect unchanged, post-result overlap returns result only',()=>{
 const s=start();play(s,'s4',1);s.disconnect('s4');
 a.equal(frame(s.connect('new','d',0),'rejoined').player.epoch,2);
 const result={winner:'A',reason:'control_target'};a.equal(s.finish(result).length,4);
 const out=resume(s,'newer','d',0);
 a.deepEqual(frame(out,'battle_end','newer').result,result);
 a.equal(out.length,1);a.throws(()=>play(s,'newer',2),/not_connected/);
 a.deepEqual(s.finish(result),[]);
});
test('waiting-room duplicate stays rejected, setup replacement does not restart',()=>{
 const s=make();s.connect('s1','a');a.throws(()=>resume(s,'new','a',0),/already_connected/);
 const t=make();ready(t);const out=resume(t,'new','d',0);
 a.equal(frame(out,'rejoined').state.phase,'setup');a.ok(!frame(out,'battle_start'));
 sockets.slice(0,3).forEach(x=>t.receive(x,{type:'setup',data:{deck:Array(12).fill('card')}}));
 const end=t.receive('new',{type:'setup',data:{deck:Array(12).fill('card')}});a.equal(end.filter(x=>x.frame.type==='battle_start').length,4);
});
