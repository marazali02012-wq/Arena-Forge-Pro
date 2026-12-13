'use strict';
// Exercise the actual staged initialization fragment, without loading the private engine or contacting DB.
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict'),{test}=require('node:test');
const source=fs.readFileSync(process.env.AFP_STAGE_SOURCE||__dirname+'/stage-server.cjs','utf8');
const start=source.indexOf("before('async function handleMessage(ws, message) {',`");
const end=source.indexOf('// Full 1v1 capacity',start);
assert.ok(start>=0&&end>start);
const fragment=source.slice(source.indexOf('\n',start)+1,end);
function boot(env){
 let calls=0;
 const context={process:{env},adminClient:{},require:name=>{assert.equal(name,'./duel/host.cjs');return {factory:()=>{calls++;return {ready:true}}}}};
 vm.runInNewContext(fragment+'\nthis.enabled=Boolean(nativeDuel);',context);
 return {enabled:context.enabled,calls};
}
test('legacy server without native engine is untouched',()=>assert.deepEqual(boot({}),{enabled:false,calls:0}));
for(const input of ['AFP_DUEL_HTML','AFP_DUEL_PACK']){
 test(input+' with PostgreSQL journal starts',()=>assert.deepEqual(boot({[input]:'fixture',AFP_DUEL_JOURNAL:'postgres'}),{enabled:true,calls:1}));
 for(const bad of [undefined,'','sqlite','POSTGRES'])test(input+' refuses invalid production journal '+String(bad),()=>{const e={[input]:'fixture'};if(bad!==undefined)e.AFP_DUEL_JOURNAL=bad;assert.throws(()=>boot(e),/native_duel_postgres_required/)});
 test(input+' local QA can still run journal-free fixtures',()=>assert.deepEqual(boot({[input]:'fixture',AFP_LOCAL_QA:'1'}),{enabled:true,calls:1}));
 test(input+' invalid QA flag cannot bypass guard',()=>assert.throws(()=>boot({[input]:'fixture',AFP_LOCAL_QA:'true'}),/native_duel_postgres_required/));
}
