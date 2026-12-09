'use strict';
const {test}=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),os=require('node:os'),path=require('node:path');
const {createResultFlow}=require('./flow.cjs');
const evidence=(hp=100,maxHp=100)=>({views:4,sha256:'a'.repeat(64),bossBefore:{hp,maxHp},heals:[],tally:{A:hp,B:0,unattributed:0,bySeat:[hp,0,0,0],total:hp}});
function fixture(t){const tmp=fs.mkdtempSync(path.join(os.tmpdir(),'forge-flow-edge-'));t.after(()=>fs.rmSync(tmp,{recursive:true,force:true}));const db=path.join(tmp,'results.db');return {db,flow:createResultFlow(db,'qa-edge')};}
test('terminal damage must reconcile with observed initial health',t=>{const {flow}=fixture(t);flow.observe(1,{hp:100,maxHp:100});assert.throws(()=>flow.observe(2,{hp:0,maxHp:100},evidence(20,100)),/initial boss/);assert.equal(flow.read(),null);assert.equal(flow.observe(2,{hp:0,maxHp:100},evidence()).atRevision,2);});
test('terminal maximum must match observed boss',t=>{const {flow}=fixture(t);flow.observe(1,{hp:100,maxHp:100});assert.throws(()=>flow.observe(2,{hp:0,maxHp:100},evidence(100,120)),/initial boss/);assert.equal(flow.read(),null);});
test('null frame cannot hide active boss',t=>{const {flow}=fixture(t);flow.observe(1,{hp:100,maxHp:100});assert.throws(()=>flow.observe(2,null),/boss disappeared/);assert.equal(flow.observe(2,{hp:50,maxHp:100}),null);});
test('stale null frame cannot be replayed',t=>{const {flow}=fixture(t);assert.equal(flow.observe(2,null),null);assert.throws(()=>flow.observe(1,{hp:100,maxHp:100}),/stale revision/);});
test('terminal stale revision is rejected after reopening',t=>{const {flow,db}=fixture(t);flow.observe(1,{hp:100,maxHp:100});const done=flow.observe(2,{hp:0,maxHp:100},evidence());const reopened=createResultFlow(db,'qa-edge');assert.throws(()=>reopened.observe(1,{hp:0,maxHp:100}),/stale revision/);assert.deepEqual(reopened.observe(2,{hp:0,maxHp:100}),done);});
