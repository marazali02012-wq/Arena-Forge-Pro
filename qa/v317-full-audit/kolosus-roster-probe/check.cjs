'use strict';
const assert=require('node:assert/strict');
const {createFourSeatRoom}=require('./room.cjs');
const perms=a=>a.length?a.flatMap((x,i)=>perms(a.filter((_,j)=>j!==i)).map(p=>[x,...p])):[[]];
let count=0;
for(const joined of perms(['a','b','c','d']))for(const readied of perms(['a','b','c','d'])){
  const r=createFourSeatRoom(), taken=new Map(joined.map(id=>[id,r.join(id)]));
  assert.equal(new Set([...taken.values()].map(x=>x.seat)).size,4);
  assert.equal(r.join('a').code,'already_connected');
  assert.equal(r.join('e').code,'room_full');
  readied.forEach((id,i)=>assert.equal(r.ready(id,taken.get(id).generation).phase,i===3?'started':'lobby'));
  for(const id of joined){
    const a=taken.get(id);assert.ok(r.disconnect(id,a.generation).ok);const b=r.reconnect(id,a.generation);
    assert.deepEqual([b.seat,b.team,b.phase],[a.seat,a.team,'started']);
    assert.equal(r.disconnect(id,a.generation).code,'stale_generation');
  }
  for(const team of ['A','B'])assert.equal(r.snapshot().players.filter(x=>x.team===team).length,2);
  count++;
}
assert.equal(count,576);
const r=createFourSeatRoom();
for(const x of ['',null,' x'])assert.equal(r.join(x).code,'invalid_player');
const a=r.join('a');assert.equal(r.reconnect('b',a.generation).code,'unknown_player');
assert.equal(r.ready('a',a.generation).phase,'lobby');
assert.ok(r.disconnect('a',a.generation).ok);
assert.equal(r.ready('a',a.generation).code,'disconnected');
assert.equal(r.join('a').code,'reconnect_required');
const b=r.reconnect('a',a.generation);assert.equal(b.seat,a.seat);
const copy=r.snapshot();copy.players[0].team='B';assert.equal(r.snapshot().players[0].team,'A');
assert.equal('generation' in r.snapshot().players[0],false);
assert.equal(r.snapshot().players[0].ready,false);
console.log('PASS: 576 join/ready permutations, same-seat reconnect, duplicate or invalid players, stale generation, private generation, and lobby readiness reset');
