'use strict';
const fs=require('node:fs'),vm=require('node:vm'),a=require('node:assert/strict');
const hash=s=>require('node:crypto').createHash('sha256').update(s).digest('hex');
const PIN='c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743';
const START='AF285_DEFS.af37_golge_avcisi={', END='AF285_CUE.shadow_crouch=';
const BEFORE="af285Emit('shadow_dash',u,{x0:from,x1:u.x,life:.35,a:exec?1:0});";
const AFTER ="af285Emit('shadow_dash',u,{x0:from,x1:u.x,life:.35,a:exec&&d>0?1:0});";
function scope(s,start,end){
 const i=s.indexOf(start),j=s.indexOf(end,i+start.length);
 a(i>=0&&j>i&&s.indexOf(start,i+start.length)<0,`missing or ambiguous ${start}`);
 return [i,j];
}
function edit(s,from,to){
 const [i,j]=scope(s,START,END),b=s.slice(i,j);
 a.equal(b.split(from).length,2,'expected single edit in M48');
 return s.slice(0,i)+b.replace(from,to)+s.slice(j);
}
function patch(s){
 a.equal(hash(s),PIN,'not exact R4');
 const out=edit(s,BEFORE,AFTER);
 a.equal(edit(out,AFTER,BEFORE),s,'non-M48 bytes changed');
 return out;
}
function cases(s){
 const slice=(x,y)=>{const [i,j]=scope(s,x,y);return s.slice(i,j)};
 const src=slice(START,END)+slice('function af327Incoming(','function af327HealUnit(')+slice('function af285Dmg(','function af285Stun(')+slice('function af285Hittable(','function af285Foes(')+slice("AF285_VFX.shadow_dash=function(f,p){\n  if(f.card==='afn_alize_bicakli'", '\n};')+'\n};';
 const output=[];
 for(const team of ['ally','enemy']) for(const lane of [0,1,2]) for(const mode of ['absorb','immune','execution','normal']){
  const dir=team==='ally'?1:-1,u={team,lane,hp:10,atk:10,x:.4},t={team:dir===1?'enemy':'ally',lane,hp:mode==='normal'?60:30,maxHp:100,x:.4+dir*.12,absorb:mode==='absorb'?80:0,absorbUntil:100,immuneUntil:mode==='immune'?100:0}, effects=[],texts=[],strokes=[];
  const ctx={createLinearGradient:()=>({addColorStop(){}}),beginPath(){},ellipse(){},fill(){},moveTo(){},lineTo(){},stroke(){strokes.push(this.strokeStyle)}};
  const B={AF285_DEFS:{},AF285_VFX:{},AF285_WIND:0,AF285_CAST:1,units:[u,t],elapsed:5,ctx,
   af285Dir:()=>dir,requiredUnitGap:()=>1/30,af264Targetable:()=>true,af264Buried:()=>false,af264Hidden:()=>false,afp179IsBuried:()=>false,
   af327Text:(_,msg)=>texts.push(msg),af327Pas:()=>null,af287Answer:()=>false,af267Run:(_,v,u,d)=>d,af290Unit:()=>null,af327AuraFrom:()=>0,af264Pierce:()=>0,af264Armor:()=>0,af285CounterDamage:(_,__,d)=>d,af285CoverDamage:(_,__,d)=>d,af285FrostDamage:(_,__,d)=>d,af264IceHit:(_,__,d)=>d,af263MarkDefense:()=>{},af264CombatEvent:()=>{},af263MarkCombatReaction:()=>{},af285Stat:()=>{},af291EffectSource:null,af291Effect:()=>{},matchStats:{unitDamage:{}},
   af327HealUnit:(_,n)=>{u.hp+=n},af285Emit:(key,v,o)=>effects.push({key,lane:v.lane,team:v.team,card:v.heroType,...o}),af310AlizeDash:()=>false,af310CloudDash:()=>false,af285At:(l,x)=>({x:740*x,y:50+l*65,px:64})};
  vm.createContext(B);vm.runInContext(src,B);
  B.AF285_DEFS.af37_golge_avcisi.impact(u,{t,lane});
  a.equal(effects.length,1);const {key,a:flag,...dash}=effects[0];
  a.equal(key,'shadow_dash');B.AF285_VFX.shadow_dash(effects[0],.5);
  a.deepEqual(strokes,Array(3).fill(flag?'#ff8fa8':'#e6d4ff'));
  a.equal(t.hp,{absorb:30,immune:30,execution:12,normal:49}[mode]);
  a.equal(u.hp,mode==='execution'?10+18*.45:10);
  a.deepEqual(texts,[{absorb:'EMİLDİ',immune:'BAĞIŞIK',execution:'-18',normal:'-11'}[mode]]);
  output.push({mode,team,lane,flag,strokes,mechanics:{u,t,texts,dash,stats:B.matchStats}});
 }
 return output;
}
function test(s,out){
 const old=cases(s),newRows=cases(out);
 for(const [i,row] of old.entries()){
  const after=newRows[i],blocked=row.mode==='absorb'||row.mode==='immune';
  a.equal(row.flag,row.mode==='normal'?0:1);
  a.equal(after.flag,row.mode==='execution'?1:0);
  a.deepEqual(after.mechanics,row.mechanics);
  a.equal(row.strokes[0]!==after.strokes[0],blocked);
 }
 return {scope:'Exact source Node VM; mocked dependencies and Canvas calls, not bot game/device',count:old.length,falsePinkBefore:12,falsePinkAfter:0,trueExecutionsPreserved:6,normalPreserved:6,mechanicsAndDashTraceEqual:24,candidateSHA256:hash(out)};
}
if(require.main===module){
 const [, ,input,output]=process.argv;
 if(!input)throw new Error('node m48-false-execution-color.cjs R4.html [OUTPUT.html]');
 const base=fs.readFileSync(input,'utf8'),candidate=patch(base);
 const report=test(base,candidate);
 if(output)fs.writeFileSync(output,candidate,{mode:0o600,flag:'wx'});
 console.log(JSON.stringify(report,null,2));
}
module.exports={patch,test};
