const fs=require('node:fs'),a=require('node:assert/strict');
const s=fs.readFileSync(process.argv[2],'utf8'),id='af37_cuce_savasci';
const cut=(b,e)=>{const i=s.indexOf(b),j=s.indexOf(e,i);a(i>=0&&j>i,b);return s.slice(i,j);};
const rule=cut('AF285_CONVERTED.add(\'af37_cuce_savasci\');','AF285_CUE.hammer_raise=');
const receipt=s.includes('const afM09HammerContact=new WeakMap();')?'const afM09HammerContact=new WeakMap();':'';
const map=cut('const AFP298_MAP = Object.freeze(', 'const AFP298_IMG');
const finalImpact=cut('  const I = af285Impact; af285Impact = ', '\n})();');
const emit=cut('function afp298Emit(u, c, when)', 'AF285_VFX.sheetfx');
const make=new Function(`
let elapsed=10,units=[],events=[],hits=[],stuns=[];
const AF285_DEFS={},AF285_CONVERTED=new Set(),AF285_WIND=1,AF285_CAST=2,af285Ease=x=>x,
  af291Observe=(_u,f)=>f(),af285Stat=()=>{},af285Hittable=v=>v.hp>0&&!v.hidden,
  unitAttackRange=()=>.07,af285Front=(u,r)=>units.filter(v=>v.team!==u.team&&v.lane===u.lane&&af285Hittable(v)&&Math.abs(v.x-u.x)<=r),
  af285Dmg=(u,v,x)=>{const d=v.immune?0:Math.round(x),k=Math.min(d,v.absorb||0);if(k)v.absorb-=k;v.hp-=d-k;hits.push([v.id,d-k,k]);return d-k;},
  af285Stun=(u,v,t)=>{if(v.hp<=0||v.immune||v._af285StunGate>elapsed)return false;v.stunUntil=elapsed+t;stuns.push(v.id);return true;},
  afp298Img=s=>s,af285Emit=(kind,u,o)=>{const f={kind,...o};events.push(f);return f;};
`+receipt+rule+map+
cut('function af285Impact(u','function af285Cancel(u')+emit+finalImpact+`
return {init(actors){units=actors;},impact:af285Impact,def:AF285_DEFS.${id},events,hits,stuns};
`);
const rows=[];
for(const d of [1,-1])for(const v of ['empty','replacement','direct','absorbed','immune','stun-block','kill']){
 const e=make(),team=d>0?'ally':'enemy',rival=d>0?'enemy':'ally';
 const u={heroType:id,hp:100,atk:18,lane:1,x:.5,team};
 const t={id:'original',hp:['empty','replacement'].includes(v)?0:v==='kill'?8:100,lane:1,x:.5+d*.055,team:rival,
   absorb:v==='absorbed'?100:0,immune:v==='immune',_af285StunGate:v==='stun-block'||v==='absorbed'?12:0};
 const n={id:'replacement',hp:v==='replacement'?100:0,lane:1,x:.5+d*.077,team:rival};
 e.init([u,t,n]);
 const cast={t,lane:u.lane,x:t.x,data:{},done:false};e.impact(u,e.def,cast);e.impact(u,e.def,cast);
 a(e.events.length<=2);
 rows.push({team,variant:v,hits:e.hits,stuns:e.stuns,fx:e.events});
}
console.log(JSON.stringify(rows,null,2));
let wrong=0;
for(const row of rows){
 const list=row.fx.filter(f=>f.kind==='sheetfx');const d=row.team==='ally'?1:-1;
 if(['empty','immune'].includes(row.variant)){if(list.length!==0)wrong++;continue;}
 if(!(list.length===1&&list[0].a===8&&list[0].life===.85&&list[0].lane===1&&Math.abs(list[0].x0-(.5+d*(row.variant==='replacement'?.077:.055)))<1e-8))wrong++;
}
a.equal(wrong,0);
