'use strict';
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict'),{test}=require('node:test');
const src=fs.readFileSync(process.argv[2]||process.env.AFP_HTML,'utf8');
const a=src.indexOf('async function rawRequest(path,options,token){'),b=src.indexOf('  async function request(path,options,needsAuth,allowRefresh){',a);assert(a>=0&&b>a);
const delay=ms=>new Promise(r=>setTimeout(r,ms));
function fixture(fetch){const timers=new Set(),durations=[];const c={SB_URL:'https://example.invalid',SB_KEY:'test',fetch,AbortController,setTimeout:(fn,ms)=>{durations.push(ms);const t=setTimeout(()=>{timers.delete(t);fn()},25);timers.add(t);return t;},clearTimeout:t=>{clearTimeout(t);timers.delete(t);}};vm.createContext(c);vm.runInContext(src.slice(a,b),c);return {call:c.rawRequest,timers,durations};}
function stall(signal){return new Promise((_,reject)=>{if(signal.aborted)reject(new Error('abort'));else signal.addEventListener('abort',()=>reject(new Error('abort')),{once:true});});}
const bounded=(p)=>Promise.race([p,delay(180).then(()=>{throw new Error('test watchdog: request hung')})]);
for(const path of ['/auth/v1/token?grant_type=password','/rest/v1/rpc/afp_delete_account']){
 test(path+' body stall is bounded',async()=>{const f=fixture(async(_,o)=>({ok:true,json:()=>stall(o.signal)}));await assert.rejects(bounded(f.call(path,{},'test')),e=>e.name==='TimeoutError');assert.deepEqual(f.durations,[20000]);assert.equal(f.timers.size,0);});
}
test('header stall is bounded',async()=>{const f=fixture((_,o)=>stall(o.signal));await assert.rejects(bounded(f.call('/auth/v1/user',{},'test')),e=>e.name==='TimeoutError');assert.equal(f.timers.size,0);});
test('success retains status and JSON',async()=>{const f=fixture(async(_,o)=>{assert.equal(o.headers.Authorization,'Bearer test');return {ok:true,status:200,json:async()=>({ok:true})}});const r=await f.call('/auth/v1/user',{},'test');assert.equal(r.res.status,200);assert.equal(r.data.ok,true);assert.equal(f.timers.size,0);});
test('invalid JSON retains existing null handling',async()=>{const f=fixture(async()=>({status:401,json:async()=>{throw Error('invalid JSON')}}));const r=await f.call('/auth/v1/user',{},'test');assert.equal(r.data,null);assert.equal(r.res.status,401);assert.equal(f.timers.size,0);});
test('ordinary REST retains existing unbounded behavior',async()=>{const f=fixture(async(_,o)=>{assert.equal(o.signal,undefined);return {ok:true,json:async()=>({id:'a'})}});assert.equal((await f.call('/rest/v1/player_profiles',{},'test')).data.id,'a');assert.equal(f.durations.length,0);});
