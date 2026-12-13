'use strict';
const fs=require('node:fs'),assert=require('node:assert/strict'),{test}=require('node:test'),{patch}=require('./patch.cjs');
const base=fs.readFileSync(process.env.AFP_PG,'utf8'),candidate=patch('pg327.cjs',base),sql=patch('pg327.sql',fs.readFileSync(process.env.AFP_SQL,'utf8'));
const PIN='35ebb6a9a465aabe3f062fb00fbceb32c11d3098cb1a628bd27c5ec83798403b';
// Exact Duet engineId expression; no actual PostgreSQL connection in this test.
const engineId=(pin,env,vm)=>pin+(vm?':vm-sim':'')+(env.AFP_RNG_SPLIT!=='0'?':rng2':'');
function load(src){const m={exports:{}};new Function('require','module',src)(k=>k==='../headless/rng-split.cjs'?{engineId}:require(k),m);return m.exports.postgresJournal}
const configs=[{AFP_RNG_SPLIT:'0'},{AFP_REFEREE_ENGINE:'vm',AFP_RNG_SPLIT:'0'},{},{AFP_REFEREE_ENGINE:'vm'}];
const ids=configs.map(e=>engineId(PIN,e,e.AFP_REFEREE_ENGINE==='vm'));
function db(row){const calls=[];return {calls,admin:{rpc:async(name,a)=>{calls.push(a);return {data:a.p_op==='load'?(row?[row]:[]):0}}}}}
const row=pin=>({room:'r',pin,seq:0,setup:'{"users":["a","b","c","d"]}',commands:{},digest:null});
test('old VM rng2 opens with legacy identity (repro)',async()=>{const d=db();const j=await load(base)(d.admin,configs[3]);await j.begin('r',{users:[]});assert.equal(d.calls.at(-1).p_hash,PIN)});
for(const [i,e] of configs.entries()){
 test('open exact identity '+i,async()=>{const d=db();const j=await load(candidate)(d.admin,e);await j.begin('r',{users:[]});assert.equal(d.calls.at(-1).p_hash,ids[i])});
 for(const [k,id] of ids.entries())test('restore identity '+i+' / '+k,async()=>{const d=db(row(id));const pending=load(candidate)(d.admin,e);if(i===k)assert.equal((await pending).rooms()[0].id,'r');else await assert.rejects(pending,/invalid_journal/);assert.equal(d.calls.length,1)});
}
test('SQL pin allowlist text: only four canonical IDs',()=>{const re=new RegExp(sql.match(/p_hash !~ '([^']+)'/)[1]);for(const id of ids)assert.ok(re.test(id));for(const id of [PIN+':bogus',PIN+':rng2:vm-sim',PIN+':vm-sim:vm-sim','x'])assert.ok(!re.test(id))});
test('reject modified source',()=>assert.throws(()=>patch('pg327.cjs',base+'\n'),/upstream changed/));
