'use strict';
// Runs the exact local-account script from supplied private HTML in a VM.
// In-memory localStorage and browser event stubs; no live account/network.
const fs=require('node:fs'),vm=require('node:vm'),test=require('node:test'),assert=require('node:assert/strict');
const html=fs.readFileSync(process.env.AFP_HTML,'utf8');
const tag='<script id="AFP_LOCAL_ACCOUNT_PROFILES_V360165">';assert.equal(html.split(tag).length,2);
const source=html.split(tag)[1].split('</script>')[0],script=new vm.Script(source);
const KEY='arenaForgeProProfileV19',ACTIVE='afpV165ActiveLocalUid',SESSION='afpSupabaseSessionV1',SLOT='afpV165LocalSlot:';
const profile=(credits=1000)=>JSON.stringify({level:2,credits,xp:10,wins:1,unlocked:{archer:true},heroLevels:{archer:2}});
const slot=(uid,credits=2000,version=1,extra={})=>JSON.stringify({version,uid,data:{[KEY]:profile(credits),...extra}});
function boot(entries){const data=new Map(Object.entries(entries));const localStorage={getItem:k=>data.has(k)?data.get(k):null,setItem:(k,v)=>data.set(k,String(v)),removeItem:k=>data.delete(k)};const ctx={localStorage,document:{readyState:'loading',addEventListener(){}},location:{reload(){}},confirm:()=>false};ctx.window=ctx;script.runInNewContext(ctx);return {data,ctx,api:ctx.AFPLocalProfileV165};}
const signed=uid=>JSON.stringify({access_token:'fixture',user:{id:uid}});
function setup(raw){return boot({[KEY]:profile(),[ACTIVE]:'alice',[SESSION]:signed('alice'),[SLOT+'bob']:raw});}
function reject(raw){const {data,api}=setup(raw);assert.equal(api.status().error,'');const before=[...data];assert.throws(()=>api.switchTo('bob',{reload:false}),/bozuk/);assert.deepEqual([...data],before);}
test('reject misplaced valid profile from another account',()=>reject(slot('charlie')));
test('reject unknown slot version',()=>reject(slot('bob',2000,2)));
test('reject empty but existing slot without erasing it',()=>reject(''));
test('reject malformed metadata type',()=>reject(slot('bob',2000,1,{afpCloudLastSeenV1:{bad:true}})));
test('reject missing uid',()=>{const x=JSON.parse(slot('bob'));delete x.uid;reject(JSON.stringify(x))});
test('reject malformed JSON',()=>reject('{broken'));
test('valid existing destination switches and preserves original',()=>{const {data,api}=setup(slot('bob'));assert.equal(api.switchTo('bob',{reload:false}).changed,true);assert.equal(data.get(ACTIVE),'bob');assert.equal(JSON.parse(data.get(KEY)).credits,2000);assert.equal(JSON.parse(data.get(SLOT+'alice')).data[KEY],profile())});
test('missing destination creates isolated fresh profile',()=>{const {data,api}=boot({[KEY]:profile(),[ACTIVE]:'alice',[SESSION]:signed('alice')});assert.equal(api.switchTo('bob',{reload:false}).changed,true);assert.equal(JSON.parse(data.get(KEY)).credits,250);assert.equal(JSON.parse(data.get(SLOT+'alice')).data[KEY],profile())});
test('missing V19 does not restore mismatched account slot',()=>{const bad=slot('charlie');const {data,api}=boot({[ACTIVE]:'bob',[SESSION]:signed('bob'),[SLOT+'bob']:bad});assert.notEqual(api.status().error,'');assert.equal(data.get(SLOT+'bob'),bad);assert.equal(data.has(KEY),false)});
test('missing V19 restores valid same-account slot',()=>{const {data,api}=boot({[ACTIVE]:'bob',[SESSION]:signed('bob'),[SLOT+'bob']:slot('bob')});assert.equal(api.status().error,'');assert.equal(JSON.parse(data.get(KEY)).credits,2000)});
