'use strict';
const fs=require('node:fs'),vm=require('node:vm'),a=require('node:assert/strict'),sha=b=>require('node:crypto').createHash('sha256').update(b).digest('hex');
const pins=['4f4d1a7d9e0ddc23727419274d5de006d20a8d5cea571d2b98cc3a150688d353','69df2649c6056eab1e7aadd7f5a8b43ad370a57b5bfaaf516c90761c0b1da6b3'];
const ID='afn_bulut_dalgici';
function get(file,pin){const raw=fs.readFileSync(file);a.equal(sha(raw),pin);const s=raw.toString();
 const cut=(x,y)=>{const i=s.indexOf(x),j=s.indexOf(y,i+x.length);a(i>=0&&j>i,x);return s.slice(i,j)};
 const decl=cut('const afM06LandCast=new WeakMap();','// Only new 49 minions.');
 const atlas=cut('function afBulkDrawAtlas(','\n function preload(');
 const send='function send(){'+cut('createOnlineSnapshot:function(){','    const shellShots=').slice('createOnlineSnapshot:function(){'.length)+'\n return list; }';
 const receive='function receive(snapshot,sequence){'+cut('applyOnlineSnapshot:function(snapshot,sequence){','    /* Remove prediction immediately').slice('applyOnlineSnapshot:function(snapshot,sequence){'.length)+'\n units=mirrored;ctx.lastAppliedSnapshot=seq;return true;}';
 return decl+'\n'+atlas+'\n'+send+'\n'+receive+'\n({send,receive,draw:afBulkDrawAtlas,receipt:afM06LandCast})';}
const src=pins.map((p,i)=>get(process.argv[i+2],p));
function env(code,w){const ctx={active:true,authority:false,matchId:'QA',lastAppliedSnapshot:0};const E={units:[],elapsed:1.0,AF264:{poison:'poison'},window:{__AFPOnlineContext:ctx},af330Uid:u=>u.uid,afBulkAtlases:{[ID]:{m:6,cell:136,normal:[9,15],phases:[[24,6],[30,11],[41,7]]}},afBulkAtlasGet:()=>({naturalWidth:1088,naturalHeight:816}),ready:()=>true,afV318AtlasBounds:{[ID]:{base:0,height:100,bounds:Array.from({length:48},()=>[0,0,100,100])}},laneX:x=>w*x};const api=vm.runInNewContext(code,E);return {api,E,ctx};}
const normalized=x=>JSON.parse(JSON.stringify(x));
const without=x=>{const n=normalized(x);for(const u of n)delete u.afM06LandSeq;return n;};
const frames=(api,u,start=1)=>Array.from({length:7},(_,i)=>api.draw(u,start+(i+.5)*.30/7,-1,0,false)?.frame??null);
const rec=[41,42,43,44,45,46,47],none=Array(7).fill(null);let cases=0,restored=0,negative=0;
for(const width of [740,800])for(const lane of [0,1,2])for(const team of ['ally','enemy']){
 for(const mode of ['hit','no-hp-hit','stale-local-cast','no-cast','missing-field','bad-seq','string-seq','wrong-phase','expired-packet','invalid-duration','other-type','dead','fresh-cast','stale-snapshot','same-id-next-snapshot','changed-phase-start']){
  const results=src.map((code,idx)=>{
   const H=env(code,width),F=env(code,width);H.ctx.authority=true;
   const caster={uid:1,heroType:ID,isRoster:true,team,lane,x:team==='ally'?.5:.5,hp:100,maxHp:100,speed:team==='ally'?.1:-.1,facingDir:team==='ally'?1:-1,_af285S:3,_af285A:1,_af285B:1.3,_af285N:4};
   const cast={done:true};caster._af285C=cast;H.api.receipt.set(caster,cast);
   if(mode==='no-hp-hit')H.api.receipt.delete(caster);
   if(mode==='stale-local-cast')caster._af285C={done:true};
   if(mode==='no-cast')delete caster._af285C;
   if(mode==='other-type')caster.heroType='af37_kilicli_asker';
   if(mode==='dead')caster.hp=0;
   H.E.units=[caster];const list=normalized(H.api.send());const sourceLocal=frames(H.api,caster);const raw=list[0];
   if(!raw){a.equal(mode,'dead');return {packet:list,sourceLocal,first:none,last:none};}
   let elapsed=1.1;
   if(mode==='missing-field')delete raw.afM06LandSeq;
   if(mode==='bad-seq')raw.afM06LandSeq=5;
   if(mode==='string-seq')raw.afM06LandSeq='4';
   if(mode==='wrong-phase'){raw._af285S=2;raw._af285A=1;raw._af285B=1.3;}
   if(mode==='expired-packet')elapsed=2;
   if(mode==='invalid-duration')raw._af285B=2;
   const snapshot={matchId:'QA',snapshotSeq:1,elapsed,units:list};
   a.equal(F.api.receive(normalized(snapshot),1),true);let u=F.E.units[0];a.equal(u.team,team==='ally'?'enemy':'ally');a.equal(u.lane,lane);a.equal(u.x,1-caster.x);
   let first=frames(F.api,u),last=first;
   if(['fresh-cast','same-id-next-snapshot','changed-phase-start','stale-snapshot'].includes(mode)){
    const newer=normalized(snapshot);newer.snapshotSeq=2;
    if(mode==='fresh-cast'){newer.units[0]._af285N=5;newer.units[0].afM06LandSeq=4;}
    if(mode==='same-id-next-snapshot')delete newer.units[0].afM06LandSeq;
    if(mode==='changed-phase-start'){newer.units[0]._af285A=1.2;newer.units[0]._af285B=1.5;newer.elapsed=1.3;delete newer.units[0].afM06LandSeq;}
    if(mode==='stale-snapshot'){newer.snapshotSeq=1;delete newer.units[0].afM06LandSeq; a.equal(F.api.receive(newer,1),false);}
    else a.equal(F.api.receive(newer,2),true);
    u=F.E.units[0];last=frames(F.api,u,mode==='changed-phase-start'?1.2:1);
   }
   return {packet:list,sourceLocal,first,last};
  });
  const [old,neo]=results;a.deepEqual(without(old.packet),without(neo.packet));a.deepEqual(neo.sourceLocal,old.sourceLocal);
  const accepted=['hit','fresh-cast','same-id-next-snapshot','changed-phase-start','stale-snapshot'].includes(mode);
  if(accepted){a.deepEqual(old.first,none);a.deepEqual(neo.first,rec);restored++;a.deepEqual(neo.last,['hit','stale-snapshot'].includes(mode)?rec:none);}
  else if(mode==='wrong-phase'){a.deepEqual(neo.first,old.first);a(neo.first.every(f=>f>=30&&f<=40));negative++;}
  else {a.deepEqual(neo.first,none,mode);a.deepEqual(neo.first,old.first);negative++;}
  cases++;
 }
}
console.log(JSON.stringify({cases,restored,negative,scope:'exact source sender unit mapping + receiver unit loop + atlas selector, JSON clone, controlled receipt and image host; no transport, native raster, damage simulation, Android or server acceptance'}));
