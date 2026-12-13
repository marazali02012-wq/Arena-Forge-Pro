'use strict';
// Claude 13.12.2026: a room journaled by one referee engine must not be recovered by the other.
const test=require('node:test'),assert=require('node:assert/strict'),os=require('node:os'),path=require('node:path'),fs=require('node:fs');
const {recovery}=require('./recovery.cjs');
const PIN='35ebb6a9a465aabe3f062fb00fbceb32c11d3098cb1a628bd27c5ec83798403b';
const {engineId}=require('../headless/rng-split.cjs');
test('engine ids: engine and randomness rule both count',()=>{
 assert.equal(engineId(PIN,{},false),PIN+':rng2');
 assert.equal(engineId(PIN,{},true),PIN+':vm-sim:rng2');
 assert.equal(engineId(PIN,{AFP_RNG_SPLIT:'0'},true),PIN+':vm-sim');
 assert.equal(engineId(PIN,{AFP_RNG_SPLIT:'0'},false),PIN);
});
test('chromium journal is refused by the VM engine and the reverse',()=>{
 for(const [a,b] of [[PIN,PIN+':vm-sim'],[PIN+':vm-sim',PIN],[PIN+':rng2',PIN],[PIN+':vm-sim:rng2',PIN+':vm-sim']]){
  const dir=fs.mkdtempSync(path.join(os.tmpdir(),'afp-pin-')),db=path.join(dir,'j.db');
  require('./receipt.cjs').openJournal(db);
  const first=recovery(db,a);
  first.begin('room1',{seed:7,users:['a','b','c','d']});
  assert.equal(recovery(db,a).rooms().length,1);
  assert.throws(()=>recovery(db,b).rooms(),/referee_version_mismatch/);
  fs.rmSync(dir,{recursive:true,force:true});
 }
});
