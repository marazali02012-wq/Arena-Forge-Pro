'use strict';
const fs=require('node:fs'),vm=require('node:vm'),a=require('node:assert/strict'),crypto=require('node:crypto');
const base=fs.readFileSync(process.argv[3]),sha=x=>crypto.createHash('sha256').update(x).digest('hex');
a.equal(sha(base),'c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743');
function fn(b){const s=b.toString('utf8'),i=s.indexOf('AF285_VFX.lib=function(f,p){'),j=s.indexOf('\n};',i)+3;a(i>=0&&j>i);return s.slice(i,j);}
const stock=fn(base);
const old="  const pos=ayazBreak?(ayaz?.last||c):flaskImpact?(followFlask?af285Pos(victim):c):ground?c:(t?af285Pos(t):c);";
const compose=`  const healImpact=f.card==='afn_kar_fenercisi'&&name==='fx_frost_heal'&&from===5&&to===15;
  const healOwner=healImpact?afM51HealFxOwner.get(f):null;
  if(healOwner&&(!units.includes(healOwner)||healOwner.hp<=0||healOwner.lane!==f.lane||healOwner.team!==f.team||healOwner._afp177CaptiveBy||afp179IsBuried(healOwner)))return;
  const shadowOwner=f.card==='af37_golge_buyucusu'&&name==='fx_shadow_strike'&&from===9&&to===11?afM42ContactOwner.get(f):null;
  const followShadow=shadowOwner&&shadowOwner.team!==f.team&&shadowOwner.lane===f.lane&&af285Hittable(shadowOwner)&&Math.abs(shadowOwner.x-f.x0)<.012&&units.includes(shadowOwner);
  const pos=healImpact?(healOwner?af285Pos(healOwner):c):ayazBreak?(ayaz?.last||c):flaskImpact?(followFlask?af285Pos(victim):c):shadowOwner?(followShadow?af285Pos(shadowOwner):c):ground?c:(t?af285Pos(t):c);`;
a.equal(stock.split(old).length,2);
const proposed=process.argv[2]?fn(fs.readFileSync(process.argv[2])):stock.replace(old,compose);
a.notEqual(stock,proposed);
const keys=['fx_shadow_strike','fx_frost_heal','fx_poison_flask','fx_holy_light','fx_spare'];
const kinds={
 shadow:['af37_golge_buyucusu',0,911],heal:['afn_kar_fenercisi',1,515],flask:['af37_zehirci',2,311],
 holy:['af37_isik_sifacisi',3,411],sameAssetWrongCard:['fixture',0,911],healWind:['afn_kar_fenercisi',1,4],flaskOtherFrames:['af37_zehirci',2,211],generic:['fixture',4,911]
};
function fixture(code,kind,variant,side,lane){
 const [card,key,b]=kinds[kind],foe=side==='ally'?'enemy':'ally',f={id:42,card,a:key+.25,b,team:side,lane,x0:.5};
 const wrong={uid:1,team:side,lane,x:.497,hp:100},target={uid:2,team:['heal','holy'].includes(kind)?side:foe,lane,x:.501,hp:100};
 const units=[wrong,target],draws=[];
 const W={AF285_VFX:{},AF285_LIBKEYS:keys,units,elapsed:1,afA02VineVictims:new WeakMap(),afM53PostImpactOwners:new WeakMap(),afM43HolyOwners:new WeakMap(),afM46FlaskOwners:new WeakMap(),afM22BreakOwners:new WeakMap(),afM42ContactOwner:new WeakMap(),afM51HealFxOwner:new WeakMap(),
 af285At:()=>({x:100,y:200,px:40}),af285Pos:u=>({x:u.uid*10+1,y:220+u.uid,px:40+u.uid}),af285Hittable:u=>u.hp>0&&!u.hide&&!u._afp177CaptiveBy&&!u.buried,afp179IsBuried:u=>!!u.buried,af264Buried:()=>false,af264Hidden:u=>!!u.hide,playing:true,
 af285FxFrame:(...v)=>draws.push(v)};
 // Poison all 3 receipts on same object to prove the visible selection is by tuple, not map hit or shared id.
 W.afM46FlaskOwners.set(f,target);W.afM42ContactOwner.set(f,target);W.afM51HealFxOwner.set(f,target);W.afM43HolyOwners.set(f,target);
 let expect=['shadow','heal','flask','holy'].includes(kind)?target.uid:wrong.uid;
 if(variant==='ownerless'){expect=kind==='shadow'||!['heal','flask','holy'].includes(kind)?wrong.uid:0;}
 else if(variant==='crosslane'){target.lane=(lane+1)%3;if(['shadow','heal','flask','holy'].includes(kind))expect=kind==='heal'?-1:0;}
 else if(variant==='corpse'){target.hp=0;if(['shadow','heal','flask','holy'].includes(kind))expect=kind==='heal'?-1:0;}
 else if(variant==='outRoster'){units.pop();if(['shadow','heal','flask','holy'].includes(kind))expect=kind==='heal'?-1:0;}
 else if(variant==='wrongTeam'){target.team=target.team===side?foe:side;if(['shadow','heal','flask','holy'].includes(kind))expect=kind==='heal'?-1:0;}
 else if(variant==='captive'){target._afp177CaptiveBy=wrong;if(kind==='shadow')expect=0;if(kind==='heal')expect=-1;}
 else if(variant==='buried'){target.buried=true;if(kind==='shadow')expect=0;if(kind==='heal')expect=-1;}
 else if(variant==='hidden'){target.hide=true;if(kind==='shadow')expect=0;if(kind==='heal'&&side==='enemy')expect=-1;}
 else if(variant==='move'){target.x=.528;if(kind==='shadow'||kind==='flask'||kind==='holy')expect=0;}
 else if(variant==='nearMove'){target.x=.509;}
 vm.runInNewContext(code,W);
 const actual=variant==='ownerless'?{...f}:f;W.AF285_VFX.lib(actual,.5);
 return {draws,expect};
}
let total=0,disjoint=0,mirror=0,invalid=0;
for(const kind of Object.keys(kinds))for(const variant of ['valid','ownerless','crosslane','corpse','outRoster','wrongTeam','captive','buried','hidden','move','nearMove'])for(const side of ['ally','enemy'])for(const lane of [0,1,2]){
 const A=fixture(stock,kind,variant,side,lane),B=fixture(proposed,kind,variant,side,lane);
 const expected=B.expect===-1?[]:B.expect===0?[100,202,60]:[B.expect*10+1,222+B.expect,(40+B.expect)*1.5];
 a.equal(B.draws.length,expected.length?1:0,kind+':'+variant);
 if(expected.length)a.deepEqual(B.draws[0].slice(2,5),expected,kind+':'+variant);
 if(!['shadow','heal'].includes(kind)||(kind==='shadow'&&variant==='ownerless')){a.deepEqual(A.draws,B.draws);disjoint++;}
 if(variant==='ownerless')mirror++;
 if(B.expect<=0)invalid++;
 total++;
}
console.log(JSON.stringify({total,disjoint,mirror,invalid,base:sha(base),testedRenderer:sha(proposed),
 scope:'direct actual shared renderer with exact selector fixture, deliberately forged map overlap for testing, mock Canvas only. No damage/expiry test, transfers/network/real browser.'},null,2));
