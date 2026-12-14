const fs=require('fs'),vm=require('node:vm'),a=require('node:assert/strict'),crypto=require('node:crypto');
const raw=fs.readFileSync(process.argv[2]),h=x=>crypto.createHash('sha256').update(x).digest('hex');
a.equal(h(raw),'97280b127ebb27eabb739bfafb1871ad4bafdd4a63594a372793f6e1a08d5ae8');const s=raw.toString(),id='af37_buz_muhafizi';
const grab=(x,y)=>{const i=s.indexOf(x),j=s.indexOf(y,i+x.length);a(i>=0&&j>i,x);return s.slice(i,j);};
const guards=grab('function af285Dir(u)','function af285Allies(');
const def=['AF285_DEFS.af37_buz_muhafizi={','AF285_CUE.frost_blade=function','AF285_VFX.ice_spikes=function'].map(x=>grab(x,'\n};')+'\n};').join('\n');
const badges=grab('function af264DrawUnitState(u,v)','function af268Airborne');
const splash=grab('function af271DrawLegacyCue(f,t)','function attack(u,target)');
const gate=grab('function af264Ready(u,key,cd)','function af264Area(');
const rootFx=grab('function af264Fx(cue,u,life=','function af264Start');
const fx=s.match(/^function af327Fx\(f\)\{[^\n]+/m)[0];
const rooted=s.match(/^function af264Rooted\(u\)\{[^\n]+/m)[0];
const muzzle=grab('function af285Muzzle(u)','AF285_CUE.blaster_charge');
const life=grab('function af285Pos(u)','function af285At(lane,x)');
const clean=s.match(/\(function\(\)\{const n=function\(\)\{\};for\(const k of \["glow",[^\n]+\n/)[0];
const emit=grab('function af285Emit(k,u,o)','function af285NetFx()');
const activeRootCall=grab(' for(const u of units){const v=u._vis;if(!v||u.hp<=0)continue;const cx=v.x,top=v.y-v.top,mid=v.y-v.top*.5;\n  af264DrawUnitState(u,v);','  if(afV310VerdantReceipts.has(u))');
const activeQueueCall=grab(' for(const f of s.fx){const age=now-f.t0;if(age>f.life||age<0)continue;keep.push(f);const k=f.kind,col=f.color||\'\x23fff\';','  if(f.ev?.sp?.id===\'va_storm\')');
const activeCastCall=grab('    const key=P.s===AF285_WIND?def.vis.wind:P.s===AF285_CAST?def.vis.cast:def.vis.rec;','  for(const u of units){\n    if(!u)continue;');
const harness='\nfunction hud(){'+activeRootCall+'}}\nfunction pool(){const s=af327S,now=elapsed,keep=[];'+activeQueueCall+'}}\nfunction castCue(u,P){const def=AF285_DEFS[u.heroType];for(let i=0;i<1;i++){'+activeCastCall+'}';
const cases=[];
for(const team of ['ally','enemy'])for(const lane of [0,1,2])for(const test of ['moved-before-impact','moved-after-impact','retarget-invalid','root-immune','removed-after-root']){
 const other=(lane+1)%3,dir=team==='ally'?1:-1,opp=dir===1?'enemy':'ally',u={heroType:id,team,hp:200,maxHp:200,lane,x:.5,atk:20,_af285S:2,_vis:{x:380,y:160,muzzleX:380+dir*20,muzzleY:120,px:60,top:50}};
 const T=(x,l,m)=>({team:opp,hp:100,lane:l,x,_vis:{x:x*760+2,y:120+l*60,px:54,top:60},speed:m});
 const t=T(.5+dir*.04,lane,.2),decoy=T(t.x+dir*.00001,lane,.04),units=[u,decoy,t];
 const rings=[],glows=[],event=[];
 const stub={save(){},restore(){},stroke(){},beginPath(){},moveTo(){},lineTo(){},fill(){}};
 const c={units,AF285_DEFS:{},AF285_VFX:{},AF285_CUE:{},AF222_DRAW:{},window:{},ctx:stub,AF285_WIND:1,AF285_CAST:2,AF264_COL:{root:'#root',ice:'#ice'},af327S:{fx:[]},af285Fx:[],af285FxSeq:0,elapsed:5,LOW_POWER_DEVICE:false,afxLock:false,AFX:{spell(){}},laneX:x=>x*760,laneY:l=>120+l*60,af320PxFor:()=>54,af264Targetable:v=>v.hp>0,af264Hidden:v=>!!v.hidden,af264Buried:()=>false,unitAttackRange:()=>.075,
 af327Ring:(x,y,w,z,col)=>{if(col==='#root')rings.push([x,y]);},af327Glow:(x,y)=>glows.push([x,y]),af285Dmg:(u,v,d)=>{v.hp-=d;event.push(v);},af327Timed(){},af327Shield(){},af285DomeOn(){},af285Ease:x=>x};
 vm.createContext(c);vm.runInContext(guards+def+badges+splash+gate+rootFx+fx+rooted+muzzle+life+emit+clean+harness,c);
 const D=c.AF285_DEFS[id],plan=D.plan(u);a.equal(plan.t,t);
 c.castCue(u,{s:2,p:.8});a.deepEqual(glows,[[380+dir*20,120]]);
 if(test==='moved-before-impact') {t.lane=other;t._vis.y=120+other*60;}
 if(test==='retarget-invalid')t.hidden=true;
 if(test==='root-immune')t.immuneUntil=9;
 D.impact(u,plan);
 const victim=test==='retarget-invalid'?decoy:t;a.equal(event[0],victim);
 const grounded=!(test==='root-immune');const pulse=c.af327S.fx.find(f=>f.cue==='root');a.equal(!!pulse,grounded);if(pulse)a.equal(pulse.lane,victim.lane);
 if(test==='moved-after-impact'){victim.lane=other;victim._vis.y=120+other*60;}
 if(test==='removed-after-root')units.splice(units.indexOf(victim),1);
 c.elapsed=5.1;c.hud();
 const hud=rings.splice(0);
 a.deepEqual(hud,grounded&&test!=='removed-after-root'?[[victim._vis.x,victim._vis.y]]:[]);
 c.pool();
 const ground=rings.splice(0);
 a.deepEqual(ground,grounded?[[pulse.x0*760,120+pulse.lane*60-2]]:[]);
 // Source late cleanup no-ops the legacy caster-lane spikes; no draw is produced by that record.
 c.AF285_VFX.ice_spikes(c.af285Fx.find(f=>f.k==='ice_spikes'),.5);a.deepEqual(rings,[]);
 c.elapsed=5.421;c.pool();a.deepEqual(rings,[]);
 c.elapsed=5.901;c.hud();a.deepEqual(rings,[]);
 cases.push({team,lane,test,hud,ground,appliedTo:victim===t?'locked':'fallback',rootUntil:victim._af264RootUntil??0});
}
console.log(JSON.stringify({base:h(raw),cases}));
