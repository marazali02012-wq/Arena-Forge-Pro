'use strict';
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict'),{test}=require('node:test');
const {patch}=require('./receipt-patch.cjs');
const raw=fs.readFileSync(process.env.AFP_CLIENT||__dirname+'/client.cjs','utf8');
const out=patch('client',raw);
const bridge=out.slice(out.indexOf('function bridge(){'),out.indexOf('function patch(src)'));
const good={mode:'arena',revision:2,record:{tokens:2},rank:{outcome:'win',delta:25,after:125}};
function fixture(receipt,opts={}){
 let uid='a',rev=1,writes=0,stores=[];
 const window={};
 const ctx={window,currentUid:()=>uid,localOwner:()=>uid,localStorage:{getItem:()=>uid},lastSeenCloud:()=>({revision:rev,level:1,coins:0}),requireSameUid:id=>{if(id!==uid)throw Error('account changed')},request:async()=>{if(opts.switchAccount)uid='b';if(opts.switchRevision)rev=3;return receipt},rememberCloud:(l,c,r)=>{writes++;rev=r},setTimeout:fn=>fn()};
 vm.runInNewContext(bridge+'\nbridge();',ctx);
 return {read:(mode='arena')=>window.afpReadMode('room',mode,(...args)=>{stores.push(args);return !opts.failStore}),get stores(){return JSON.parse(JSON.stringify(stores))},get writes(){return writes}};
}
test('exact pin refuses changed source',()=>assert.throws(()=>patch('client',raw+'\n'),/upstream changed/));
test('authoritative win receipt forwarded with mode record',async()=>{const f=fixture(good);assert.equal(await f.read(),true);assert.deepEqual(f.stores,[[good.record,good.rank]]);assert.equal(f.writes,1)});
test('loss and draw retained',async()=>{for(const rank of [{outcome:'loss',delta:-20,after:80},{outcome:'draw',delta:0,after:100}]){const f=fixture({...good,rank});assert.equal(await f.read(),true);assert.deepEqual(f.stores,[[good.record,rank]])}});
test('missing rank remains null, never fabricated zero',async()=>{const f=fixture({...good,rank:undefined});assert.equal(await f.read(),true);assert.deepEqual(f.stores,[[good.record,null]])});
test('invalid rank values refused without storing or advancing revision',async()=>{for(const rank of [{outcome:'win',delta:-1,after:99},{outcome:'loss',delta:1,after:101},{outcome:'draw',delta:1,after:101},{outcome:'win',delta:25,after:5},{outcome:'loss',delta:-20,after:19990},{outcome:'win',delta:'25',after:125},{outcome:'win',delta:25,after:20001}]){const f=fixture({...good,rank});assert.equal(await f.read(),false);assert.equal(f.stores.length,0);assert.equal(f.writes,0)}});
test('rank on other mode refused',async()=>{const f=fixture({...good,mode:'flag'});assert.equal(await f.read('flag'),false);assert.equal(f.writes,0)});
test('account change does not write',async()=>{const f=fixture(good,{switchAccount:true});await assert.rejects(f.read(),/account changed/);assert.equal(f.stores.length,0);assert.equal(f.writes,0)});
test('revision change does not write',async()=>{const f=fixture(good,{switchRevision:true});assert.equal(await f.read(),false);assert.equal(f.stores.length,0);assert.equal(f.writes,0)});
test('failed store does not advance revision',async()=>{const f=fixture(good,{failStore:true});assert.equal(await f.read(),false);assert.equal(f.writes,0)});
