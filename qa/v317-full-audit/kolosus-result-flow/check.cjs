'use strict';
const assert=require('node:assert/strict'),fs=require('node:fs'),os=require('node:os'),path=require('node:path');
const {createResultFlow}=require(process.env.QA_FLOW||'./flow.cjs');
assert.equal(typeof createResultFlow,'function','finished screen must await durable commit');
const tmp=fs.mkdtempSync(path.join(os.tmpdir(),'forge-flow-'));
try{
 const db=path.join(tmp,'results.db'),match='qa-flow-check',flow=createResultFlow(db,match);
 const evidence=JSON.parse(fs.readFileSync('../kolosus-damage-source/heal740/coverage.json','utf8'));
 assert.equal(flow.read(),null);
 assert.throws(()=>flow.observe(1,{hp:0,maxHp:336},evidence),/before positive HP/);
 assert.equal(flow.observe(1,{hp:336,maxHp:336}),null);
 assert.throws(()=>flow.observe(2,{hp:0,maxHp:336},{...evidence,tally:null}),/receipt/);
 assert.equal(flow.read(),null);
 const terminal=flow.observe(2,{hp:0,maxHp:336},evidence);
 assert.equal(terminal.eventId,'boss_defeated:2');
 assert.equal(terminal.receipt.engine_sha256,evidence.sha256);
 assert.deepEqual(flow.observe(3,{hp:0,maxHp:336},evidence),terminal);
 assert.throws(()=>flow.observe(4,{hp:5,maxHp:336},evidence),/already finished/);
 const recovered=createResultFlow(db,match);
 assert.deepEqual(recovered.read(),terminal);
 console.log('PASS commit before publishing, invalid evidence fails closed, retry and restart preserve identity');
}finally{fs.rmSync(tmp,{recursive:true,force:true});}
