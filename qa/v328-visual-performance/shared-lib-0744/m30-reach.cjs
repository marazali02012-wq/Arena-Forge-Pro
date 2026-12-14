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
const code=cut('const AF267_RULES=','const AF290_ROLES=')+cut('const AF290_ROLES=','function af290Unit')+cut('var AF287_ANSWERS=','function af287Answer')+cut('const AF264 =','function af267Rule')+cut('var AF327_PASSIVES=','function af327Pas')+['af285Dir','af285Hittable','af285Foes','af285Front','af285Emit','af285Begin','af285Retarget','af285BeginCast','af285Impact','af285At','laneX','laneY','af285Dmg','af285Knock','af285Burn','af264IceHit','af327AddDot','af327DealDamage','af327Incoming','af264Start','af264Type','af264Armor','af264Pierce','af264Physical','af285CounterDamage','af285FrostDamage','af285CoverDamage','af287Answer','af327Pas','af327AuraFrom','af290Unit','af267Rule','af267CanSim','af267Run','af327Shield','af285BoneWall','af285Effect'].map(fn).join('\n');
function run(W,lane,team,mode,fix){
 const dir=team==='ally'?1:-1,opp=dir===1?'enemy':'ally',x=.5-dir*.1;
 const u={isRoster:true,heroType:card,team,lane,x,hp:100,atk:28},foreign={heroType:'afn_ocak_dovucusu',team,atk:22},t={uid:7,isRoster:true,heroType:'afn_ayaz_kalkanlisi',team:opp,lane,x:x+dir*.06,hp:196,maxHp:196};
 const out=[],ctx={save(){},restore(){},beginPath(){},rect(){},clip(){}};
 const e={W,H:360,AF_LANE_CENTERS:[.38,.53,.68],af310DragonLayout:null,ctx,AF285_DEFS:{},af285Fx:[],af285FxSeq:0,af310RamLabelOwners:new WeakMap(),AF285_WIND:1,AF285_CAST:2,elapsed:2,LOW_POWER_DEVICE:false,af285Phase:(z,p)=>z._af285S=p,af285Stat(){},af291Observe:(z,f)=>f(),af222Ok:()=>false,af264Targetable:()=>true,af264Buried:()=>false,af264Hidden:()=>false,af320PxFor:()=>60,unitAttackRange:()=>.08,af285Ease:t=>t,afp179IsBuried:()=>false,af273Signal(){},af327Push(){},af291EffectSource:true,af264CombatEvent(){},af263MarkCombatReaction(){},af263MarkDefense(){},af327Text(){},
 HERO_INFO:{},HERO_ABILITIES:{},window:{},AF265_RAM:'afn_sicrayan_kocbasi',afV310ArmorReceipts:new WeakMap(),af214MemberCount:()=>1,af264Dir:t=>t==='ally'?1:-1,AF285_CONVERTED:new Set(),matchStats:{damage:0,unitDamage:{},allyDamageTaken:0},
 af285FxFrame:(name,frame,x,y,h,al,flip)=>{out.push({name,frame,x,y,h,flip});return true;}};
 e.units=[u,t];vm.createContext(e);let m=actual;if(fix)for(const [p,q] of edits)m=m.replace(p,q);
 vm.runInContext(code+'\n'+m+'\n'+cut('const afM22BreakOwners=','AF285_DEFS.afn_bulut_dalgici=')+s.match(/for\(const \[type,def\] of Object.entries\(AF285_DEFS\)\)\{\n  if\(def.group===8[^\n]+\n\}/)[0]+'\n;globalThis.contacts=afM30GroundContacts;',e);
 a(e.AF285_CONVERTED.has(t.heroType));
 if(mode==='legacy-counterfactual')e.AF285_CONVERTED.delete(t.heroType);
 e.af264Start(t);a.equal(t._af264Ice||0,mode==='legacy-counterfactual'?47:0);
 if(mode==='current-active')e.AF285_DEFS[t.heroType].impact(t);
 if(mode==='seeded'){t._af264Ice=47;t._af264IceUntil=5;}
 e.af285Burn(foreign,t,foreign.atk*.17,2.25);a.equal(t.dots.burn.source,foreign);
 const def=e.AF285_DEFS[card],plan=def.plan(u);a.equal(plan.t,t);e.af285Begin(u,def,plan);
 e.elapsed=2.45;e.af285BeginCast(u,def);const c=u._af285C;e.elapsed=c.hitAt;
 e.af285Impact(u,def,c);
 if(mode==='current'){a(t.hp<196);a.equal(e.contacts.length,1);}else if(mode==='current-active'){a.equal(t.hp,196);a.equal(t._af264Ice||0,0);a(t.absorb<40);a.equal(e.contacts.length,1);}else{a.equal(t.hp,196);a(t._af264Ice<47);a.equal(e.contacts.length,fix?1:0);}
 a.equal(t.dots.burn.source,foreign);e.afM30GroundDraw();
 return {W,lane,team,mode,hp:t.hp,ice:t._af264Ice||0,absorb:t.absorb||0,burn:t.dots?.burn?.key||null,frames:out};
}

const rows=[];for(const mode of ['current','current-active','legacy-counterfactual','seeded']){const stock=run(800,1,'ally',mode,false),candidate=run(800,1,'ally',mode,true);for(const k of ['hp','ice','absorb','burn'])a.equal(stock[k],candidate[k]);rows.push({stock,candidate});}
console.log(JSON.stringify({base:sha(raw),rows},null,2));
