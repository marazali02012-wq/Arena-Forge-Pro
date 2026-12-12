'use strict';
// Exact RC bridge, controlled timer, read-only RPC and storage doubles.
const {test}=require('node:test'),assert=require('node:assert/strict'),vm=require('node:vm'),path=require('node:path');
const {bridge}=require(path.resolve(process.env.CLIENT_SOURCE));
const modes='arena colossus boss tower campaign sky flag secret dark'.split(' ');
function fixture(responses,mode='arena',onDelay){
 let uid='a',owner='a',rev=3,managed='a',calls=0,stored=0;const delays=[],revs=[];
 const w={},change={uid:v=>uid=v,owner:v=>owner=v,rev:v=>rev=v,managed:v=>managed=v};
 const receipt={mode,record:{tokens:8,wins:1},revision:4};
 vm.runInNewContext('('+bridge+')()',{window:w,currentUid:()=>uid,localOwner:()=>owner,localStorage:{getItem:()=>managed},lastSeenCloud:()=>({revision:rev,level:2,coins:100}),rememberCloud:(l,c,r)=>{assert.equal(l,2);assert.equal(c,100);rev=r;revs.push(r)},requireSameUid:x=>{if(x!==uid)throw Error('account changed')},setTimeout:(fn,ms)=>{delays.push(ms);onDelay?.(change,ms);fn()},request:async(p,o,auth)=>{assert.equal(p,'/rest/v1/rpc/afp_my_mode_receipt');assert.equal(o.body,'{"p_room":"r"}');assert.equal(auth,true);const res=responses[calls++];if(typeof res==='function')return res(change,receipt);if(res instanceof Error)throw res;return res==='ok'?receipt:res}});
 return {read:(store=()=>true)=>w.afpReadMode('r',mode,r=>{stored++;return store(r)}),change,delays,revs,get calls(){return calls},get stored(){return stored}};
}
for(const mode of modes)test(`${mode}: temporary failure then pending then valid receipt; duplicate not imported`,async()=>{const f=fixture([Error('network'),null,'ok','ok'],mode);assert.equal(await f.read(),true);assert.equal(f.calls,3);assert.deepEqual(f.delays,[500,1500]);assert.equal(f.stored,1);assert.deepEqual(f.revs,[4]);assert.equal(await f.read(),false);assert.equal(f.stored,1)});
test('all four read errors surface, no local write',async()=>{const f=fixture(Array.from({length:4},()=>Error('network')));await assert.rejects(f.read(),/network/);assert.equal(f.calls,4);assert.deepEqual(f.delays,[500,1500,3000]);assert.equal(f.stored,0)});
test('account switches during failed request; no retry',async()=>{const f=fixture([c=>{c.uid('b');throw Error('network')},'ok']);await assert.rejects(f.read(),/account changed/);assert.equal(f.calls,1);assert.equal(f.stored,0)});
test('revision changes during delay; do not send stale request',async()=>{const f=fixture([null,'ok'],'arena',c=>c.rev(4));assert.equal(await f.read(),false);assert.equal(f.calls,1);assert.equal(f.stored,0)});
test('ownership changes during failed request; do not retry',async()=>{const f=fixture([c=>{c.owner('b');throw Error('network')},'ok']);assert.equal(await f.read(),false);assert.equal(f.calls,1);assert.equal(f.stored,0)});
test('wrong mode and wrong revision still rejected',async()=>{for(const bad of [{mode:'boss',record:{tokens:8},revision:4},{mode:'arena',record:{tokens:8},revision:5}]){const f=fixture([bad,'ok']);assert.equal(await f.read(),false);assert.equal(f.calls,1);assert.equal(f.stored,0)}});
test('storage refusal does not advance revision',async()=>{const f=fixture(['ok']);assert.equal(await f.read(()=>false),false);assert.equal(f.stored,1);assert.deepEqual(f.revs,[])});
test('no receipt after finite retries; no false reward',async()=>{const f=fixture([null,null,null,null]);assert.equal(await f.read(),false);assert.equal(f.calls,4);assert.equal(f.stored,0)});
test('simultaneous receipt reads update one time',async()=>{const f=fixture(['ok','ok']);assert.deepEqual((await Promise.all([f.read(),f.read()])).sort(),[false,true]);assert.equal(f.stored,1);assert.deepEqual(f.revs,[4])});
