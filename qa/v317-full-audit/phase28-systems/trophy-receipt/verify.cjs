#!/usr/bin/env node
// Phase 28 exact source VM: real trophy settlement and active road UI receipt.
const {readFileSync}=require('node:fs'),{createHash}=require('node:crypto'), vm=require('node:vm'), A=require('node:assert/strict');
const raw=readFileSync(process.argv[2]==='-'?0:process.argv[2]);
const sha=createHash('sha256').update(raw).digest('hex');
const expected=process.argv[3]||'red', fixed=expected==='green';
A.equal(sha,fixed?'e36719358c941e88cff81fcc935f99c752b7fad71a3edf01f7f99858ea2edf90':'d47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b');
const s=raw.toString('utf8');
function cut(a,b,last=false){const i=last?s.lastIndexOf(a):s.indexOf(a),j=s.indexOf(b,i);A.ok(i>=0&&j>i);return s.slice(i,j)}
const code=cut('const TROPHY_RANKS=[','// Migrate older profiles:',true)+cut('function rdOwned(){',' let rdReadyMemo=')+cut('function rdClaim(key){','\n function rdRules(){');
const runtime=`
const HERO_INFO={afn_kehribar_sovalye:{name:'Kehribar Şövalye'},af37_golge_avcisi:{name:'Gölge Avcı'}};
let profile={trophies:24,credits:250,shards:{},unlocked:{},trophyRewardsClaimed:[],trophyHeroRewardsClaimed:[]}, disk=JSON.parse(JSON.stringify(profile));
let refused=false, rdBusy=false,rdSnap=null,rdSig='', lastMessage='', opened='', accountWrites=0;
const window={__AFP171Bridge:{getTrophyRanks:()=>TROPHY_RANKS,getTrophyMilestones,getTrophyHeroInfo:k=>HERO_INFO[k]},AF37:{unlocked:()=>false}};
const P=()=>profile,up=x=>String(x).toLocaleUpperCase('tr-TR'),fmt=x=>Number(x).toLocaleString('tr-TR'),afp182PassOnly=()=>false;
const saveProfile=()=>{if(refused)return false;disk=JSON.parse(JSON.stringify(profile));accountWrites++;return true;};
const afpSeasonRestore=x=>{profile=JSON.parse(JSON.stringify(x))};
const LS=k=>k==='arenaForgeProProfileV19'?JSON.stringify(disk):null;
const runAct=a=>{if(a!=='roadClaim')throw Error(a);settleTrophyRewards()};
const rdLogAdd=()=>{},rdWatch=()=>{},renderRoad=()=>{},syncSoon=()=>{};
const rdFillInfo=(key,msg)=>{opened=key;lastMessage=msg};
const report=(cups,key='b25')=>{profile.trophies=cups;rdClaim(key);return {opened,lastMessage,profile,disk,accountWrites}};
globalThis.result={
  step:(cups,key)=>JSON.parse(JSON.stringify(report(cups,key))),
  view:(key)=>JSON.parse(JSON.stringify(rdData().nodes.find(x=>x.key===key))),
  refuse:()=>{refused=true;},
  seed:(shards)=>{profile.shards=shards;disk=JSON.parse(JSON.stringify(profile));},
  reload:()=>{profile=JSON.parse(JSON.stringify(disk));},
  state:()=>JSON.parse(JSON.stringify({profile,disk,accountWrites}))
};
`;
function boot(){const c=vm.createContext({console});vm.runInContext(code+runtime,c);return Object.fromEntries(Object.entries(c.result).map(([k,f])=>[k,(...a)=>{const v=f(...a);return v===undefined?v:JSON.parse(JSON.stringify(v))}]))}
const one=boot();
A.equal(one.view('b25').st,'locked');
const locked=one.step(24);
A.match(locked.lastMessage,/Kilitli: 1 kupa/);A.equal(locked.accountWrites,0);A.equal(locked.profile.credits,250);
const single=one.step(25);
A.equal(single.profile.credits,325);A.equal(single.profile.shards.afn_kehribar_sovalye,3);
A.deepEqual(single.profile,single.disk);A.equal(single.accountWrites,1);
if(fixed){
 A.match(single.lastMessage,/Kupa Yolu ödülü alındı · \+75 kredi.*Kehribar Şövalye \+3 geliştirme parçası/);
}else{
 A.match(single.lastMessage,/KEHRİBAR ŞÖVALYE alındı · \+75 kredi/);
 A.doesNotMatch(single.lastMessage,/\+3|parça/i);
}
A.match(one.view('b25').items[0][1],/3 geliştirme parçası/);
const dup=one.step(25);
A.match(dup.lastMessage,/daha önce alındı/);A.equal(dup.accountWrites,1);A.deepEqual(dup.disk,single.disk);
one.reload();A.deepEqual(one.state().profile,single.disk);A.equal(one.view('b25').st,'claimed');
const below=one.step(24);A.equal(one.view('b25').st,'claimed');A.deepEqual(below.disk,single.disk);
const batch=boot(),many=batch.step(250);
A.equal(many.profile.credits,575);
A.deepEqual(many.profile.shards,{afn_kehribar_sovalye:3,af37_golge_avcisi:3});
A.match(many.lastMessage,/birlikte işlenen ödül: 3/);
if(fixed){
 A.match(many.lastMessage,/Kehribar Şövalye \+3 geliştirme parçası · Gölge Avcı \+3 geliştirme parçası/);
 const existing=boot();existing.seed({afn_kehribar_sovalye:21,unrelated:208});const more=existing.step(25);
 A.equal(more.profile.shards.afn_kehribar_sovalye,24);
 A.match(more.lastMessage,/Kehribar Şövalye \+3 geliştirme parçası/);
 A.doesNotMatch(more.lastMessage,/208|24 geliştirme|ilgisi/);
}else A.doesNotMatch(many.lastMessage,/Gölge|\+3\b|parça/i);
const failed=boot();failed.refuse();const no=failed.step(25);
A.match(no.lastMessage,/alınamadı/);A.equal(no.profile.credits,250);A.deepEqual(no.profile.shards,{});A.equal(no.accountWrites,0);
const output={sha256:sha,variant:expected,scope:'Source VM exact settlement and rdClaim, stub local storage/render callback; no browser',locked:locked.lastMessage,single:{text:single.lastMessage,deltaCredits:75,deltaShards:single.profile.shards},batch:{text:many.lastMessage,deltaCredits:325,deltaShards:many.profile.shards},alreadyClaimed:dup.lastMessage,belowView:one.view('b25').st,failedSave:no.lastMessage};
console.log(JSON.stringify(output,null,2));
