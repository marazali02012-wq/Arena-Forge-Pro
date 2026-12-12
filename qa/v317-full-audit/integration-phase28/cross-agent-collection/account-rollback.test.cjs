'use strict';
const fs=require('node:fs'),vm=require('node:vm'),test=require('node:test'),assert=require('node:assert/strict');
const html=fs.readFileSync(process.env.AFP_HTML,'utf8'),tag='<script id="AFP_LOCAL_ACCOUNT_PROFILES_V360165">';assert.equal(html.split(tag).length,2);
const script=new vm.Script(html.split(tag)[1].split('</script>')[0]);
const KEY='arenaForgeProProfileV19',ACTIVE='afpV165ActiveLocalUid',SESSION='afpSupabaseSessionV1',SLOT='afpV165LocalSlot:',META='afpCloudLastSeenV1';
const profile=n=>JSON.stringify({level:2,credits:n,xp:10,wins:1,unlocked:{archer:true},heroLevels:{archer:2}});
const signed=uid=>JSON.stringify({access_token:'fixture',user:{id:uid}});
const slot=(uid,n,m)=>JSON.stringify({version:1,uid,at:123,data:{[KEY]:profile(n),[META]:m}});
function boot(entries,initialFault=()=>{}){const data=new Map(Object.entries(entries));let fault=initialFault;
 const localStorage={getItem:k=>data.has(k)?data.get(k):null,setItem(k,v){if(fault('set',k,String(v))==='ignore')return;data.set(k,String(v))},removeItem(k){if(fault('remove',k,null)==='ignore')return;data.delete(k)}};
 const ctx={localStorage,document:{readyState:'loading',addEventListener(){}},location:{reload(){}},confirm:()=>false};ctx.window=ctx;script.runInNewContext(ctx);
 return {data,ctx,api:ctx.AFPLocalProfileV165,inject:f=>fault=f};}
const snapshot=d=>[...d].sort((a,b)=>a[0].localeCompare(b[0]));
function once(pred){let hit=false;return (...a)=>{if(!hit&&pred(...a)){hit=true;throw Error('injected storage failure')}}}
function setup(existing=true){return boot({[KEY]:profile(1000),[ACTIVE]:'alice',[SESSION]:signed('alice'),[META]:'alice-meta',...(existing?{[SLOT+'bob']:slot('bob',2000,'bob-meta')}:{})})}
function rollbackCase(existing,pred){const b=setup(existing),before=snapshot(b.data);b.inject(once(pred));assert.throws(()=>b.api.switchTo('bob',{reload:false}),/injected/);assert.deepEqual(snapshot(b.data),before);assert.equal(b.api.isCurrentContext(),true);assert.equal(b.ctx.AFPV165ProfileError,undefined);}
test('source backup write failure leaves exact original storage',()=>rollbackCase(true,(op,k)=>op==='set'&&k===SLOT+'alice'));
test('destination backup write failure leaves exact original storage',()=>rollbackCase(true,(op,k)=>op==='set'&&k===SLOT+'bob'));
test('existing destination restored byte for byte after active metadata failure',()=>rollbackCase(true,(op,k,v)=>op==='set'&&k===META&&v==='bob-meta'));
test('new destination removed after active marker failure',()=>rollbackCase(false,(op,k,v)=>op==='set'&&k===ACTIVE&&v==='bob'));
test('existing destination restored after marker failure',()=>rollbackCase(true,(op,k,v)=>op==='set'&&k===ACTIVE&&v==='bob'));
test('silent active marker write failure triggers exact rollback',()=>{const b=setup();const before=snapshot(b.data);b.inject((op,k,v)=>op==='set'&&k===ACTIVE&&v==='bob'?'ignore':undefined);assert.throws(()=>b.api.switchTo('bob',{reload:false}),/Aktif profil/);assert.deepEqual(snapshot(b.data),before)});
test('rollback failure locks saves and further switches while keeping recovery point',()=>{const b=setup();b.inject((op,k,v)=>{if(op==='set'&&((k===ACTIVE&&v==='bob')||(k===KEY&&v===profile(1000))))throw Error('injected storage failure')});assert.throws(()=>b.api.switchTo('bob',{reload:false}),/korumaya/);assert.equal(b.ctx.AFPV165Switching,true);assert.equal(b.api.isCurrentContext(),false);assert.throws(()=>b.api.saveCurrent(),/korumada/);assert.throws(()=>b.api.switchTo('bob'),/korumaya/);assert.equal(JSON.parse(b.data.get(SLOT+'alice')).data[KEY],profile(1000));});
test('missing V19 recovery failure restores slot and absent V19',()=>{const original=slot('bob',2000,'bob-meta');const b=boot({[ACTIVE]:'bob',[SESSION]:signed('bob'),[SLOT+'bob']:original},once((op,k,v)=>op==='set'&&k===META&&v==='bob-meta'));assert.ok(b.api.status().error);assert.equal(b.data.has(KEY),false);assert.equal(b.data.get(SLOT+'bob'),original)});
test('normal switch and matching session still save destination',()=>{const b=setup();b.data.set(SESSION,signed('bob'));assert.equal(b.api.switchTo('bob',{reload:false}).changed,true);assert.equal(b.api.isCurrentContext(),true);assert.equal(b.api.saveCurrent(),'bob');assert.equal(JSON.parse(b.data.get(KEY)).credits,2000)});
test('stale context cannot directly overwrite another active account backup',()=>{const b=setup();b.data.set(ACTIVE,'bob');assert.throws(()=>b.api.saveCurrent(),/korumada/);assert.equal(JSON.parse(b.data.get(SLOT+'bob')).data[KEY],profile(2000))});
const TX='afpV165LocalSwitchPendingV1';
test('interrupted switch blocks boot without overwriting recovery slot',()=>{const old=slot('alice',1000,'alice-meta'),entries={[KEY]:profile(2000),[ACTIVE]:'alice',[SESSION]:signed('alice'),[SLOT+'alice']:old,[TX]:'1'};const b=boot(entries);assert.ok(b.api.status().error);assert.equal(b.api.isCurrentContext(),false);assert.deepEqual(snapshot(b.data),snapshot(new Map(Object.entries(entries))));assert.throws(()=>b.api.saveCurrent(),/korumada/)});
test('failed rollback remains blocked on reload',()=>{const b=setup();b.inject((op,k,v)=>{if(op==='set'&&((k===ACTIVE&&v==='bob')||(k===KEY&&v===profile(1000))))throw Error('injected storage failure')});assert.throws(()=>b.api.switchTo('bob',{reload:false}));assert.equal(b.data.get(TX),'1');const before=snapshot(b.data),c=boot(Object.fromEntries(b.data));assert.equal(c.api.isCurrentContext(),false);assert.deepEqual(snapshot(c.data),before)});
test('transaction marker write failure aborts before touching account data',()=>rollbackCase(true,(op,k)=>op==='set'&&k===TX));
test('marker clear failure rolls back all data',()=>rollbackCase(true,(op,k)=>op==='remove'&&k===TX));
test('silent metadata write failure triggers exact rollback',()=>{const b=setup(),before=snapshot(b.data);b.inject((op,k,v)=>op==='set'&&k===META&&v==='bob-meta'?'ignore':undefined);assert.throws(()=>b.api.switchTo('bob',{reload:false}),/Profil alanı/);assert.deepEqual(snapshot(b.data),before);assert.equal(b.api.isCurrentContext(),true)});
