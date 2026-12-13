'use strict';
const {test}=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const src=fs.readFileSync(process.env.AFP_HTML,'utf8');
function slice(a,b){const i=src.indexOf(a);assert.ok(i>=0);const j=src.indexOf(b,i+a.length);assert.ok(j>i);return src.slice(i,j);}
const code=slice('function inspectProfileRecord(o){','function afpNormalizeSeasonPass(')+slice('let af3259ProfileWriteLocked=false;','let battlePaused=')+slice('  async function cloudHead(uid){','  /* v3.60.163:')+slice('  async function restoreCloud(skipConfirm){','  async function logout(){');
const local={level:2,credits:25,xp:10,wins:1,unlocked:{a:true},shards:{a:1}};
const remote={...local,level:3,credits:55,legacy:{keep:true}};
const valid={user_id:'a',level:3,coins:55,save_revision:7,save_data:remote};
function fixture(response){
 const map=new Map([['profile',JSON.stringify(local)]]),writes=[],status=[],remember=[];let owner='a',reload=0,confirms=0;
 const ctx={session:{user:{id:'a'}},requireSession(){},currentUid:()=>owner,requireSameUid:id=>{if(id!==owner)throw Error('account changed');},request:async()=>typeof response==='function'?response():response,localOwner:()=>owner,keepSourceSnapshot(){throw Error('unexpected owner change');},markLocalOwner:id=>{owner=id;},localStorage:{getItem:k=>map.get(k)??null,setItem:(k,v)=>{writes.push(k);map.set(k,v);}},PROFILE_KEY:'profile',setStatus:s=>status.push(s),confirm:()=>{confirms++;return true;},rememberCloud:(...a)=>remember.push(a),window:{},setTimeout:fn=>fn(),location:{reload:()=>reload++}};
 vm.createContext(ctx);vm.runInContext(code,ctx);
 return {head:()=>ctx.cloudHead('a'),restore:()=>ctx.restoreCloud(false),map,writes,remember,status,unchanged(){assert.deepEqual(JSON.parse(map.get('profile')),local);assert.equal(writes.length,0);assert.equal(remember.length,0);assert.equal(reload,0);assert.equal(confirms,0);},get reload(){return reload;}};
}
test('valid cloud profile restores balance, unknown fields, backup and revision',async()=>{const f=fixture([valid]);assert.equal((await f.head()).save_revision,7);await f.restore();assert.deepEqual(JSON.parse(f.map.get('profile')),remote);assert.deepEqual(JSON.parse(f.map.get('arenaForgeProfileBackup')),local);assert.deepEqual(f.remember,[[3,55,7]]);assert.equal(f.reload,1);});
test('genuinely absent cloud row leaves local save intact',async()=>{const f=fixture([]);assert.equal(await f.head(),null);await f.restore();f.unchanged();});
test('malformed or ambiguous list cannot be interpreted as empty or restored',async()=>{for(const rows of [{error:'bad'},null,[null],[valid,valid]]){const f=fixture(rows);await assert.rejects(f.head(),/geçersiz/);await assert.rejects(f.restore(),/geçersiz/);f.unchanged();}});
test('invalid revision does not overwrite the local profile',async()=>{for(const rev of [undefined,null,0,-1,1.5,'7',Number.MAX_SAFE_INTEGER+1]){const f=fixture([{...valid,save_revision:rev}]);await assert.rejects(f.head(),/geçersiz/);await assert.rejects(f.restore(),/tutarsız/);f.unchanged();}});
test('inconsistent wallet is rejected before any local write',async()=>{for(const row of [{...valid,coins:56},{...valid,coins:-1},{...valid,coins:'55'},{...valid,save_data:{...remote,credits:99}}]){const f=fixture([row]);await assert.rejects(f.restore(),/tutarsız/);f.unchanged();}});
test('inconsistent level is rejected before any local write',async()=>{for(const row of [{...valid,level:4},{...valid,level:0},{...valid,save_data:{...remote,level:8}}]){const f=fixture([row]);await assert.rejects(f.restore(),/tutarsız/);f.unchanged();}});
test('existing account ownership and structural profile checks stay intact',async()=>{for(const row of [{...valid,user_id:'b'},{...valid,save_data:{}}]){const f=fixture([row]);await assert.rejects(f.restore(),/eşleşmiyor|doğrulamadan/);f.unchanged();}});
test('network failure stays distinct from no record',async()=>{const f=fixture(()=>{throw Error('network');});await assert.rejects(f.head(),/network/);await assert.rejects(f.restore(),/network/);f.unchanged();});
