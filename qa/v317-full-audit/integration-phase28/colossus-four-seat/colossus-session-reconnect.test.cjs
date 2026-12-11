'use strict';
// Real session, adapter and room; only asset-dependent combat components replaced by
// deterministic test doubles. This verifies transport bookkeeping, not game physics.
const {test}=require('node:test'),a=require('node:assert/strict');
const fs=require('node:fs'),vm=require('node:vm');
const M01='af37_kilicli_asker',ids=['a','b','c','d'],sockets=['s1','s2','s3','s4'];
const deck=Array(12).fill(M01);
function load(){
 class SeatResources {
  #users=new Map();
  setup(id){this.#users.set(id,{hand:[{id:'card-'+id,type:M01}],gold:2,owner:id});}
  state(id){return structuredClone(this.#users.get(id));}
 }
 class Deployment {state(){return [];}play(id,req){return {id,cardId:req.cardId};}advanceField(field){return {objective:field.objectiveState()};}}
 class FieldPilot {objectiveState(){return {hp:100,maxHp:100,result:null};}timeout(){return 'draw';}}
 const doubles={'./colossus-resources.cjs':{loadRules:()=>({SeatResources,ids:[M01]})},'./colossus-deploy.cjs':{loadDeployment:()=>({Deployment})},'./colossus-field.cjs':{loadField:()=>({FieldPilot})}};
 const m={exports:{}};
 vm.runInThisContext('(function(require,module){'+fs.readFileSync(require.resolve('./colossus-session.cjs'),'utf8')+'\n})')(name=>Object.hasOwn(doubles,name)?doubles[name]:require(name),m);
 const {Session}=m.exports.loadSession('test-double');
 return new Session({roomId:'session',userIds:ids,rosters:Object.fromEntries(ids.map(id=>[id,[M01]])),statsFor:()=>({}),seed:42});
}
const setup=(s,x)=>s.receive(x,{type:'setup',data:{deck}});
const prepared=()=>{const s=load();sockets.forEach((x,i)=>s.connect(x,ids[i],0));sockets.forEach(x=>s.receive(x,{type:'ready'}));return s;};
const started=()=>{const s=prepared();sockets.forEach(x=>setup(s,x));return s;};
const resume=(s,x,id,cursor)=>s.connect(x,id,cursor,{replaceExisting:true});
const snaps=frames=>frames.filter(x=>x.frame.type==='pilot_snapshot');
const seats=frames=>snaps(frames).map(x=>x.socket).sort();
test('overlap evicts old snapshot recipient and keeps private resources and command sequence',()=>{
 const s=started();s.receive('s4',{type:'command',sequence:1,data:{cardId:'card-d'}});s.tick();
 const out=resume(s,'new4','d',0);
 a.deepEqual(seats(out),['new4']);a.equal(snaps(out)[0].frame.own.owner,'d');
 a.deepEqual(seats(s.snapshots()),['new4','s1','s2','s3']);
 a.throws(()=>s.receive('s4',{type:'ready'}),/not_connected/);s.disconnect('s4');
 a.deepEqual(seats(s.tick()),['new4','s1','s2','s3']);
 a.equal(s.receive('new4',{type:'command',sequence:2,data:{cardId:'card-d'}})[0].frame.event.seat,4);
 a.equal(new Set(snaps(s.snapshots()).map(x=>x.frame.fingerprint)).size,1);
});
test('rejoin completing ready barrier emits initial snapshot to all four exactly once',()=>{
 const s=prepared();setup(s,'s4');s.disconnect('s4');sockets.slice(0,3).forEach(x=>setup(s,x));
 a.equal(s.phase(),'waiting');const out=s.connect('new4','d',0);
 a.equal(out.filter(x=>x.frame.type==='battle_start').length,4);a.deepEqual(seats(out),['new4','s1','s2','s3']);
 a.ok(snaps(out).every(x=>x.frame.shared.tick===0));
 a.equal(new Set(snaps(out).map(x=>x.frame.fingerprint)).size,1);
});
test('invalid resume leaves existing recipients unchanged, ordinary duplicate rejected',()=>{
 const s=started();a.throws(()=>resume(s,'new4','d',1),/invalid_replay_cursor/);
 a.throws(()=>s.connect('new4','d',0),/already_connected/);a.deepEqual(seats(s.snapshots()),sockets);
});
test('completed match returns immutable result to reconnect without adding recipient',()=>{
 const s=started();for(let i=0;i<4500;i++)s.tick();
 a.equal(s.phase(),'ended');const out=resume(s,'new4','d',0);
 a.deepEqual(seats(out),['new4']);a.deepEqual(out.find(x=>x.frame.type==='battle_end').frame.result,{winner:'draw',reason:'time_limit'});
 a.deepEqual(seats(s.snapshots()),sockets);a.throws(()=>s.receive('new4',{type:'ready'}),/not_connected/);
});
