'use strict';
const fs=require('node:fs'),vm=require('node:vm'),test=require('node:test'),assert=require('node:assert/strict');
const html=fs.readFileSync(process.env.AFP_HTML,'utf8');
function cut(a,b){assert.equal(html.split(a).length,2,a);const i=html.indexOf(a),j=html.indexOf(b,i+a.length);assert.ok(j>i,b);return html.slice(i,j);}
const account=cut('<script id="AFP_LOCAL_ACCOUNT_PROFILES_V360165">','</script>').replace(/^.*?>/,'');
const lock=cut('let af3259ProfileWriteLocked=false;','\n',);
const lockPlus=html.includes('function afpCanManualProfileWrite(){')?lock+'\n'+cut('function afpCanManualProfileWrite(){','\n}'):lock;
const code=[lockPlus+(html.includes('function afpCanManualProfileWrite(){')?'\n}':''),cut('function inspectProfileRecord(o){','function afpNormalizeSeasonPass'),cut('function af363Hash(str){','function af363CheckSeal'),cut('function af363RestoreSnapshot(i){','function loadProfile(){'),cut("$('af274ResetYes').addEventListener('click',", "$('af274Export').addEventListener"),cut("$('af274ImportFile').addEventListener('change',", "document.addEventListener('visibilitychange'"),"window.isLocked=()=>af3259ProfileWriteLocked;window.lock=()=>{af3259ProfileWriteLocked=true;};"].join('\n');
const KEY='arenaForgeProProfileV19',ACTIVE='afpV165ActiveLocalUid',SESSION='afpSupabaseSessionV1',SLOT='afpV165LocalSlot:',SNAP='arenaForgeProSnapshotsV19',BACK='arenaForgeProfileBackup',TX='afpV165LocalSwitchPendingV1';
const profile=n=>JSON.stringify({level:2,credits:n,xp:10,wins:1,battles:2,trophies:3,unlocked:{archer:true},heroLevels:{archer:2}});
const signed=uid=>JSON.stringify({access_token:'fixture',user:{id:uid}});
const snap=n=>JSON.stringify([{at:1,data:profile(n)}]);
function boot(){const data=new Map(Object.entries({[KEY]:profile(1000),[ACTIVE]:'alice',[SESSION]:signed('alice'),[SNAP]:snap(500),[BACK]:profile(300)})),handlers={},notices=[],timers=[];const localStorage={getItem:k=>data.has(k)?data.get(k):null,setItem:(k,v)=>data.set(k,String(v)),removeItem:k=>data.delete(k),key:i=>[...data.keys()][i],get length(){return data.size;}};let reloads=0;const ctx={localStorage,document:{readyState:'loading',addEventListener(){}},location:{reload(){reloads++}},confirm:()=>false,$:id=>({addEventListener:(ev,fn)=>handlers[id]=fn}),af274Toast:s=>notices.push(s),setTimeout:fn=>{timers.push(fn)},console:{error(){},warn(){}}};ctx.window=ctx;vm.createContext(ctx);vm.runInContext(account,ctx);vm.runInContext(code,ctx);return {data,ctx,handlers,notices,timers,reloads:()=>reloads};}
const state=b=>[...b.data].sort((a,b)=>a[0].localeCompare(b[0]));
function stale(b){b.data.set(ACTIVE,'bob');b.data.set(SESSION,signed('bob'));b.data.set(KEY,profile(8000));b.data.set(SNAP,snap(7000));}
function pending(b){b.data.set(TX,'1')}
async function doImport(b,file={size:400,text:async()=>profile(650)}){const e={target:{files:[file],value:'fixture'}};await b.handlers.af274ImportFile(e);assert.equal(e.target.value,'');}
function denied(b,act){const before=state(b),locked=b.ctx.isLocked();return Promise.resolve(act(b)).then(()=>{assert.deepEqual(state(b),before);assert.equal(b.ctx.isLocked(),locked);assert.equal(b.timers.length,0);assert.equal(b.reloads(),0);});}
for(const [name,setup] of [['stale account',stale],['pending transaction',pending],['engine lock',b=>b.ctx.lock()],['profile error',b=>b.ctx.AFPV165ProfileError='fixture'],['switching flag',b=>b.ctx.AFPV165Switching=true]]){
 test('snapshot refuses '+name,async()=>{const b=boot();setup(b);await denied(b,x=>assert.match(x.ctx.af363RestoreSnapshot(0),/korumada/));});
 test('import refuses '+name,async()=>{const b=boot();setup(b);await denied(b,doImport);});
 test('reset refuses '+name,async()=>{const b=boot();setup(b);await denied(b,x=>x.handlers.af274ResetYes());});
}
test('normal snapshot restore preserves previous profile',()=>{const b=boot();assert.equal(b.ctx.af363RestoreSnapshot(0),'');assert.equal(b.data.get(KEY),profile(500));assert.equal(b.data.get(BACK),profile(1000));assert.equal(b.ctx.isLocked(),true);assert.equal(b.timers.length,1);});
test('normal import preserves previous profile',async()=>{const b=boot();await doImport(b);assert.equal(b.data.get(KEY),profile(650));assert.equal(b.data.get(BACK),profile(1000));assert.equal(b.ctx.isLocked(),true);assert.equal(b.timers.length,1);});
test('normal reset still retains other account slot',()=>{const b=boot();b.data.set(SLOT+'bob','fixture');b.handlers.af274ResetYes();assert.equal(b.data.has(KEY),false);assert.equal(b.data.has(SLOT+'alice'),false);assert.equal(b.data.get(SLOT+'bob'),'fixture');assert.equal(b.reloads(),1);});
test('account changes while file read pending',async()=>{const b=boot();let resolve;const p=doImport(b,{size:400,text:()=>new Promise(r=>resolve=r)});stale(b);const before=state(b);resolve(profile(650));await p;assert.deepEqual(state(b),before);assert.equal(b.timers.length,0);});
test('lock acquired during file read is not cleared on read failure',async()=>{const b=boot();let reject;const p=doImport(b,{size:400,text:()=>new Promise((_,r)=>reject=r)});b.ctx.lock();const before=state(b);reject(Error('read failed'));await p;assert.deepEqual(state(b),before);assert.equal(b.ctx.isLocked(),true);});
test('in-document account switch during file read rejects original file',async()=>{const b=boot();let resolve;const p=doImport(b,{size:400,text:()=>new Promise(r=>resolve=r)});b.data.set(SESSION,signed('bob'));b.ctx.AFPLocalProfileV165.switchTo('bob',{reload:false});const before=state(b);resolve(profile(650));await p;assert.deepEqual(state(b),before);assert.equal(b.timers.length,0);});
