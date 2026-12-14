const fs=require('node:fs'),vm=require('node:vm'),a=require('node:assert/strict'),crypto=require('node:crypto');
const h=x=>crypto.createHash('sha256').update(x).digest('hex');
const fixture=require(process.argv[2]),base=fixture.base,hardened=fixture.owners,all=fixture.candidate;
function cut(src,x,y){const i=src.indexOf(x);a(i>=0);const j=src.indexOf(y,i+x.length);a(j>i);return src.slice(i,j);}
const draw=cut(base,'  for(const f of af285Fx){\n    const p=(elapsed-f.t0)/f.life;','  for(const render of afBulkFx4Draws)');
const cleanup=base.match(/\(function\(\)\{const n=function\(\)\{\};for\(const k of \["glow",[^\n]+\n/)[0];
const libfn=x=>cut(x,'AF285_VFX.lib=function(f,p){','\n};')+'\n};';
const dash=x=>cut(x,'AF285_VFX.shadow_dash=function(f,p){','/* ---------- 3. GECE BÜYÜCÜSÜ');
const rows=[];
for(const side of ['ally','enemy'])for(let lane=0;lane<3;lane++)for(const kind of ['valid','hidden-counter','captive-counter','buried-counter','detached','expired']){
 const sign=side==='ally'?1:-1,foe=sign>0?'enemy':'ally';
 function run(src){
  const keys=['fx_ice_slash','fx_shadow_strike','fx_frost_heal','fx_other'];
  const make=(uid,team,x=.5)=>({uid,team,lane,x,hp:100,_vis:{x:500+uid,y:230,px:50}});
  const wrong=make(1,side,.501), atk=make(2,foe,.502), shadow=make(3,foe,.499), heal=make(4,side,.501);atk.hide=kind==='hidden-counter';atk._afp177CaptiveBy=kind==='captive-counter'?wrong:null;atk.buried=kind==='buried-counter';
  const lib=(card,key,b)=>({card,k:'lib',a:key+.25,b,team:side,lane,x0:.5,t0:1,life:.44});
  const slash=lib('af37_samuray',0,309),sho=lib('af37_golge_buyucusu',1,911),hea=lib('afn_kar_fenercisi',2,515),wrongCard=lib('fixture',0,309);
  const trail={card:'af37_ork_savasci',k:'shadow_dash',team:side,lane,x0:.5,x1:.5-sign*.05,t0:1,life:.28,a:1},log=[];
  const S={AF285_VFX:{},AF285_CUE:{},AF222_DRAW:{},AF285_LIBKEYS:keys,units:[wrong,atk,shadow,heal],elapsed:kind==='expired'?1.441:1.1,playing:true,window:{},
   afA02VineVictims:new WeakMap(),afM53PostImpactOwners:new WeakMap(),afM43HolyOwners:new WeakMap(),afM46FlaskOwners:new WeakMap(),afM22BreakOwners:new WeakMap(),afM42ContactOwner:new WeakMap(),afM51HealFxOwner:new WeakMap(),afM14CounterOwners:new WeakMap(),
   af285At:(l,x)=>({x:x*760,y:120+l*60,px:72}),af285Pos:u=>u._vis,af285Hittable:u=>u.hp>0&&!u.hide&&!u._afp177CaptiveBy&&!u.buried,afp179IsBuried:()=>false,af264Buried:()=>false,af264Hidden:u=>u.hide,
   af285FxFrame:(n,f,x,y)=>log.push([n,x,y]),af310AlizeDash:()=>false,af310CloudDash:()=>false,af310CloudBurst:()=>false,
   ctx:{save(){},restore(){},createLinearGradient(){return {addColorStop(){}}},beginPath(){},ellipse(){},fill(){},stroke(){},moveTo(x){this.x=x;},lineTo(x){log.push(['dash',(x+this.x)/2]);}}};
  for(const f of [slash,sho,hea,wrongCard]){S.afM14CounterOwners.set(f,atk);S.afM42ContactOwner.set(f,shadow);S.afM51HealFxOwner.set(f,heal);}
  S.af285Fx=[slash,sho,hea,wrongCard,trail].map(f=>kind==='detached'?{...f}:f);
  vm.runInNewContext(libfn(src)+dash(src)+cleanup+'\n'+draw,S);return log;
 }
 const before=run(hardened),after=run(all);
 if(kind==='expired'){a.deepEqual(after,[]);a.deepEqual(before,[]);}
 else {
  a.equal(before.length,7);a.equal(after.length,7);
  a.deepEqual(after.slice(1,4),before.slice(1,4));
  a.equal(after[0][1],kind==='valid'?502:380);
  a.equal(before[0][1],501);
  a(Math.abs(after[4][1]-before[4][1]+sign*21.6)<1e-8);
 }
 rows.push({side,lane,kind,before,after});
}
console.log(JSON.stringify({base:fixture.baseSHA,owners:fixture.ownersSHA,lib:h(libfn(all)),caseCount:rows.length,rows}));
