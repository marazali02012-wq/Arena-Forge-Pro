'use strict';
const fs=require('node:fs'),vm=require('node:vm'),test=require('node:test'),assert=require('node:assert/strict');
const html=fs.readFileSync(process.env.AFP_HTML,'utf8');
function cut(a,b){assert.equal(html.split(a).length,2,a);const i=html.indexOf(a),j=html.indexOf(b,i+a.length);assert.ok(j>i,b);return html.slice(i,j);}
const account=cut('<script id="AFP_LOCAL_ACCOUNT_PROFILES_V360165">','</script>').replace(/^.*?>/,'');
const lock=cut('let af3259ProfileWriteLocked=false;','\n');
const guard=cut('function afpCanManualProfileWrite(){','\n}')+'\n}';
const engine=cut('function inspectProfileRecord(o){','/* v3.60.62: aynı kayıt');
const reset=cut("$('af274ResetYes').addEventListener('click',", "$('af274Export').addEventListener");
const KEY='arenaForgeProProfileV19', ACTIVE='afpV165ActiveLocalUid', SESSION='afpSupabaseSessionV1', SLOT='afpV165LocalSlot:', SNAP='arenaForgeProSnapshotsV19', SEAL='arenaForgeProSealV1', TX='afpV165LocalSwitchPendingV1';
const profile=(n=9999)=>JSON.stringify({level:20,credits:n,xp:400,wins:7,battles:9,trophies:50,unlocked:{archer:true},heroLevels:{archer:2}});
const slot=(uid,n)=>JSON.stringify({version:1,uid,at:123,data:{[KEY]:profile(n),[SNAP]:JSON.stringify([{data:profile(n)}])}});
const session=JSON.stringify({access_token:'fixture',user:{id:'alice'}});
function boot(data){let reloads=0;const handlers={};const localStorage={getItem:k=>data.has(k)?data.get(k):null,setItem:(k,v)=>data.set(k,String(v)),removeItem:k=>data.delete(k),key:i=>[...data.keys()][i],get length(){return data.size}};const c={localStorage,document:{readyState:'loading',addEventListener(){}},location:{reload(){reloads++}},confirm:()=>false,$:id=>({addEventListener:(ev,f)=>handlers[id]=f}),af274Toast(){},setTimeout(){},console:{error(){},warn(){}}};c.window=c;vm.createContext(c);vm.runInContext(account,c);vm.runInContext([lock,guard,engine,reset].join('\n'),c);return {c,reset:()=>handlers.af274ResetYes(),reloads:()=>reloads,load:()=>c.loadProfile()};}
function setup(uid='guest',snap=JSON.stringify([{at:1,data:profile(4500)}])){return new Map(Object.entries({[KEY]:profile(),[ACTIVE]:uid,[SNAP]:snap,[SEAL]:'old-seal',arenaForgeProLastValidV19:profile(6000),arenaForgeProfileBackup:profile(5000),arenaForgeProProfileV18:profile(4000),[SLOT+'bob']:slot('bob',8000),unrelated:'keep',...(uid==='alice'?{[SESSION]:session,afpProfileCloudOwnerV1:'alice',afpCloudLastSeenV1:'cloud-metadata'}:{})}));}
function afterReset(data){const b=boot(data);b.reset();assert.equal(b.reloads(),1);return boot(data).load();}
for(const uid of ['guest','alice'])test(uid+' reset and actual next local boot starts fresh',()=>{const data=setup(uid);const result=afterReset(data);assert.equal(result.credits,250);assert.equal(result.level,1);assert.equal(result.wins,0);});
test('confirmed reset removes stale snapshots and seal',()=>{const data=setup();boot(data).reset();assert.equal(data.has(SNAP),false);assert.equal(data.has(SEAL),false);});
test('malformed old snapshot also removed',()=>{const data=setup('guest','{bad');boot(data).reset();assert.equal(data.has(SNAP),false);});
test('other account slot, session and cloud metadata untouched',()=>{const data=setup('alice');const other=data.get(SLOT+'bob');boot(data).reset();assert.equal(data.get(SLOT+'bob'),other);assert.equal(data.get(SESSION),session);assert.equal(data.get('afpProfileCloudOwnerV1'),'alice');assert.equal(data.get('afpCloudLastSeenV1'),'cloud-metadata');assert.equal(data.get('unrelated'),'keep');});
test('normal corrupt active profile still recovers from snapshot when reset not requested',()=>{const data=setup();data.set(KEY,'{bad');data.delete('arenaForgeProLastValidV19');data.delete('arenaForgeProfileBackup');data.delete('arenaForgeProProfileV18');assert.equal(boot(data).load().credits,4500);});
test('pending account switch blocks reset without clearing snapshots',()=>{const data=setup();data.set(TX,'1');const before=JSON.stringify([...data]);const b=boot(data);b.reset();assert.equal(JSON.stringify([...data]),before);assert.equal(b.reloads(),0);});
