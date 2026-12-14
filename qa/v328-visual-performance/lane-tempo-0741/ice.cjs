const fs=require('fs'),vm=require('vm'),a=require('node:assert/strict'),sha=x=>require('crypto').createHash('sha256').update(x).digest('hex');
const raw=fs.readFileSync(process.argv[2]);a.equal(sha(raw),'c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743');let s=raw.toString();
function cut(start,end){const p=s.indexOf(start),q=s.indexOf(end,p+1);a(p!==-1&&q>p);return s.slice(p,q)}
function fn(n){let p=s.indexOf('function '+n+'('),line=s.slice(p,s.indexOf('\n',p));a(p>=0);return line.endsWith('}')?line:cut('function '+n+'(','\n}')+'\n}'}




const card='af37_ates_elementali';
const actual=cut('const afM30GroundContacts=[];','AF285_CUE.core_flare=');
const edits=[
 ["  const realBurn=dot&&dot.source===u","  const realIce=b.ice>0&&Math.max(0,v._af264Ice||0)<b.ice;\n  const realBurn=dot&&dot.source===u"],
 ["  if(!(realHp||realShield||realBurn))return;","  if(!(realHp||realShield||realBurn||realIce))return;"],
 ["shield:(v.absorbUntil||0)>elapsed?(v.absorb||0):0,dot,dotUntil:dot?.until||0,lane:v.lane,x:v.x","shield:(v.absorbUntil||0)>elapsed?(v.absorb||0):0,ice:(v._af264IceUntil||0)>elapsed?(v._af264Ice||0):0,dot,dotUntil:dot?.until||0,lane:v.lane,x:v.x"]
];
let patched=s;for(const [p,q] of edits){a.equal(patched.split(p).length,2);patched=patched.replace(p,q);}
let rev=patched;for(const [p,q] of edits.slice().reverse()){a.equal(rev.split(q).length,2);rev=rev.replace(q,p);}a(Buffer.from(rev).equals(raw));
const code=['af285Dir','af285Hittable','af285Foes','af285Front','af285Emit','af285Begin','af285Retarget','af285BeginCast','af285Impact','af285At','laneX','laneY','af285Dmg','af285Knock','af285Burn','af264IceHit','af327AddDot','af327DealDamage'].map(fn).join('\n');
function run(W,lane,team,mode,fix){
 const dir=team==='ally'?1:-1,opp=dir===1?'enemy':'ally',x=.5-dir*.1;
 const u={heroType:card,team,lane,x,hp:100,atk:100},foreign={heroType:'foreign',team},t={uid:7,team:opp,lane,x:x+dir*.06,hp:100};
 if(mode!=='newburn')t.dots={burn:{dps:25,until:4,team,key:'foreign',source:foreign}};
 if(mode==='ice'||mode==='immune'||mode==='expiredice'){t._af264Ice=70;t._af264IceUntil=mode==='expiredice'?1:4;}
 if(mode==='immune')t.immuneUntil=4;
 if(mode==='absorb'){t.absorb=70;t.absorbUntil=4;}
 const out=[],ctx={save(){},restore(){},beginPath(){},rect(){},clip(){}};
 const e={W,H:360,AF_LANE_CENTERS:[.38,.53,.68],af310DragonLayout:null,ctx,AF285_DEFS:{},af285Fx:[],af285FxSeq:0,af310RamLabelOwners:new WeakMap(),AF285_WIND:1,AF285_CAST:2,elapsed:2,LOW_POWER_DEVICE:false,af285Phase:(z,p)=>z._af285S=p,af285Stat(){},af291Observe:(z,f)=>f(),af222Ok:()=>false,af264Targetable:()=>true,af264Buried:()=>false,af264Hidden:()=>false,af320PxFor:()=>60,unitAttackRange:()=>.08,af285Ease:t=>t,afp179IsBuried:()=>false,af273Signal(){},af327Push(){},af291EffectSource:true,af264CombatEvent(){},af263MarkCombatReaction(){},af327Text(){},
 AF264:{poison:'poison'},matchStats:{damage:0,unitDamage:{},allyDamageTaken:0},
 af327Incoming:(z,v,d,k)=>{if(v.immuneUntil>e.elapsed)return -1;d=e.af264IceHit(z,v,d,k,0);if(v.absorb>0&&v.absorbUntil>e.elapsed){const n=Math.min(d,v.absorb);v.absorb-=n;d-=n;}return d;},
 af285FxFrame:(name,frame,x,y,h,al,flip)=>{out.push({name,frame,x,y,h,flip});return true;}};
 e.units=[u,t];vm.createContext(e);let m=actual;if(fix)for(const [p,q] of edits)m=m.replace(p,q);
 vm.runInContext(code+'\n'+m+'\n;globalThis.contacts=afM30GroundContacts;',e);
 const def=e.AF285_DEFS[card],plan=def.plan(u);a.equal(plan.t,t);e.af285Begin(u,def,plan);
 e.elapsed=2.45;e.af285BeginCast(u,def);const c=u._af285C;e.elapsed=c.hitAt;if(mode==='dry')t.hp=0;
 e.af285Impact(u,def,c);e.af285Impact(u,def,c);
 const expected=mode==='immune'||mode==='dry'||(mode==='ice'&&!fix)?0:1;a.equal(e.contacts.length,expected);
 e.afM30GroundDraw();a.equal(out.length,expected);if(expected){a.equal(out[0].name,'fx_earth_burst');a.equal(out[0].x,e.laneX(t.x));a.equal(out[0].flip,team==='enemy');}
 const at=e.elapsed;e.elapsed=at+.281;e.afM30GroundDraw();a.equal(e.contacts.length,0);a.equal(out.length,expected);
 return {W,lane,team,mode,hp:t.hp,ice:t._af264Ice||0,absorb:t.absorb||0,burn:t.dots?.burn?.key||null,frames:out};
}
const rows=[];for(const W of [740,800])for(const l of [0,1,2])for(const team of ['ally','enemy'])for(const m of ['ice','expiredice','absorb','newburn','immune','dry']){
 const stock=run(W,l,team,m,false),candidate=run(W,l,team,m,true);
 for(const p of ['hp','ice','absorb','burn'])a.equal(stock[p],candidate[p]);if(m!=='ice')a.deepEqual(stock,candidate);
 else{a.equal(candidate.ice,20);a.equal(candidate.hp,100);a.equal(candidate.burn,'foreign');}
 rows.push({stock,candidate});
}
console.log(JSON.stringify({base:sha(raw),candidate:sha(patched),reverse:true,rows},null,2));
