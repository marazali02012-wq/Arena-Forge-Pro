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
// VM browser storage and local HTTP adapter. The save RPC runs in a disposable PostgreSQL.
const autosync=cut('<script id="AFP_CLOUD_AUTOSYNC_ALL_MODES_V1">','</script>').replace(/^.*?>/,'');
test('a fresh local level 1 cannot replace same-level cloud progress after reset',async t=>{
 assert.equal(process.env.AFP_DISPOSABLE_DB,'yes');
 const db=new(require('pg').Client)();await db.connect();t.after(()=>db.end());
 const uid=require('node:crypto').randomUUID();
 await db.query('BEGIN');
 await db.query(`create or replace function auth.uid() returns uuid language sql as $$select '${uid}'::uuid$$`);
 const saved={...JSON.parse(profile()),level:1};
 await db.query('insert into player_profiles(user_id,level,coins,save_data) values(auth.uid(),1,$1,$2)',[saved.credits,saved]);
 const read=async()=> (await db.query('select level,coins,save_revision::int,save_data from player_profiles where user_id=auth.uid()')).rows[0];
 const before=await read(),data=setup(uid);
 const enable='afpCloudAutoSyncV1';
 data.set(KEY,JSON.stringify(saved));data.set(SESSION,JSON.stringify({access_token:'fixture',user:{id:uid}}));
 data.set('afpProfileCloudOwnerV1',uid);data.set(enable,'1');
 data.set('afpCloudLastSeenV1',JSON.stringify({uid,revision:1,level:1,coins:saved.credits}));
 let posts=0,gets=0;
 function mount(b){
  Object.assign(b.c,{saveProfile(){},addEventListener(){},clearTimeout(){},fetch:async(url,opts)=>{
   if(opts.method==='POST'){
    posts++;
    const {p_row,p_expected}=JSON.parse(opts.body);
    const {rows}=await db.query('select afp_save_profile($1,$2) rev',[p_row,p_expected]);
    return Response.json(Number(rows[0].rev));
   }
   gets++;return Response.json([await read()]);
  }});
  b.c.document.getElementById=()=>null;
  vm.runInContext(autosync,b.c);
  return b.c.AFPCloudAutoSyncV1;
 }
 const active=boot(data);const api=mount(active);
 assert(api.enabled());active.reset();assert.equal(active.reloads(),1);
 const fresh=boot(data);const local=fresh.load();
 assert.equal(local.level,1);assert.equal(local.credits,250);
 data.set(KEY,JSON.stringify(local));const after=mount(fresh);
 await after.syncNow();
 const row=await read();
 console.log('after reset', {posts,gets,coins:row.coins,revision:row.save_revision});
 assert.deepEqual(row,before);assert.equal(posts,0);
 // Positive control: explicit rebind after loading the original save permits sync.
 data.set(KEY,JSON.stringify(saved));data.set(enable,'1');await after.syncNow();
 assert.equal(posts,1);assert.equal((await read()).save_revision,2);
 await db.query('ROLLBACK');
});
test('after reset, manual backup requires consent and same-level cloud restore is offered',async()=>{
 const data=setup('alice'),b=boot(data);
 data.set('afpCloudAutoSyncV1','1');b.reset();
 const c=boot(data).c;
 let prompts=0,posts=0,restores=0,accept=false;
 Object.assign(c,{
  // RC1.5: ChatGPT's manual cloud fence (QA326 manual326) reads the page constant PROFILE_KEY inside backupCloud.
  PROFILE_KEY:KEY,
  session:{user:{id:'alice'}},requireSession(){},requireSameUid(id){assert.equal(id,'alice')},
  syncSessionFromStorage(){},currentProfile:()=>({credits:250,level:1}),
  localOwner:()=>'alice',confirmPriorAccountBackup:()=>true,
  cloudHead:async()=>({level:1,coins:250,save_revision:7}),
  lastSeenCloud:()=>({level:1,coins:250,revision:7}),
  confirm(){prompts++;return accept},setStatus(){},markLocalOwner(){},rememberCloud(){},
  request:async(_url,opts)=>{assert.equal(JSON.parse(opts.body).p_expected,7);posts++;return 8},
  restoreCloud:async()=>{restores++}
 });
 vm.runInContext(cut('  async function backupCloud(skipOwnerPrompt){','  function schedulePostLoginCloudCheck()')+
  cut('  async function offerCloudRestoreAfterLogin(){','  async function restoreCloud(skipConfirm){'),c);
 await c.backupCloud();assert.equal(prompts,1);assert.equal(posts,0);
 await c.offerCloudRestoreAfterLogin();assert.equal(prompts,2);assert.equal(restores,0);
 accept=true;await c.offerCloudRestoreAfterLogin();assert.equal(restores,1);
 await c.backupCloud();assert.equal(posts,1);assert.equal(data.get('afpCloudAutoSyncV1'),'1');
});
