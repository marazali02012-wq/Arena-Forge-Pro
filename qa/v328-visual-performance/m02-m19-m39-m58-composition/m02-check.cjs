const fs=require('fs'),vm=require('vm'),a=require('assert/strict'),crypto=require('crypto'),p=__dirname+'/',load=n=>fs.readFileSync(p+n+'.js','utf8');
const raw=fs.readFileSync(0),sha=b=>crypto.createHash('sha256').update(b).digest('hex'),base=sha(raw);a(base.startsWith('6d87242c'));
const h=[
["AF285_DEFS.af37_agir_zirhli={","const afM02SlamReceipt=new WeakMap();\nAF285_DEFS.af37_agir_zirhli={"],
["    af285Emit('steel_slam',u,{x1:u.x+dir*.085,life:.6,a:victims.length});","    const x1=u.x+dir*.085;\n    afM02SlamReceipt.set(c,{x:victims.includes(c.t)?c.x:x1,lane:u.lane});\n    af285Emit('steel_slam',u,{x1,life:.6,a:victims.length});"],
["    if(gate)x=gate.x;","    if(gate)x=gate.x;\n    const steel=u.heroType==='af37_agir_zirhli'&&e.s===1&&when==='impact';\n    const steelImpact=steel&&afM02SlamReceipt.get(c);\n    if(steel&&!steelImpact)continue;\n    if(steelImpact)x=steelImpact.x;"],
["lane: hammerContact ? hammerContact.lane","lane: steelImpact ? steelImpact.lane : hammerContact ? hammerContact.lane"]
];
let out=raw;
for(const [old,ne] of h){const i=out.indexOf(old);a(i>=0&&i===out.lastIndexOf(old));out=Buffer.concat([out.subarray(0,i),Buffer.from(ne),out.subarray(i+old.length)]);}
const target=sha(out),delta=out.length-raw.length;
for(const [ne,old] of h.map(([x,y])=>[y,x]).reverse()){const i=out.indexOf(ne);a(i>=0&&i===out.lastIndexOf(ne));out=Buffer.concat([out.subarray(0,i),Buffer.from(old),out.subarray(i+ne.length)]);}
a.equal(sha(out),base);
function cut(x,y){let i=raw.indexOf(x),j=raw.indexOf(y,i+x.length);a(i>=0&&j>i);return raw.subarray(i,j).toString();}
const pieces=[load('def'),cut('const AFP298_MAP = Object.freeze(', 'const AFP298_IMG'),load('emit'),cut('function af285Retarget(u,def,c)','function af285Cancel'),cut('  const I = af285Impact; af285Impact = ', '\n')].join('\n');
const fixture=`
let units=[],elapsed=5,paints=[],dmg=[],side=[];
const AF285_DEFS={},AF285_WIND=1,AF285_CAST=2,af285Ease=p=>p;
const af285Dir=u=>u.team==='ally'?1:-1,af285Hittable=v=>v.hp>0,
 unitAttackRange=()=>.07,af285Front=(u,r)=>units.filter(v=>v.team!==u.team&&v.lane===u.lane&&v.hp>0&&af285Dir(u)*(v.x-u.x)>=0&&Math.abs(v.x-u.x)<=r),
 af285Allies=(u,r)=>units.filter(v=>v!==u&&v.team===u.team&&v.lane===u.lane&&Math.abs(v.x-u.x)<=r),
 af327Shield=(u,n,d)=>side.push(['shield',u.uid,n,d]),af327Timed=(v,k,ku,n,d)=>side.push(['dr',v.uid,n,d]),
 af285Dmg=(u,v,n)=>{v.hp-=n;dmg.push(v.uid);},af285Knock=()=>{},af285Delay=()=>{},af291Observe=(u,fn)=>fn(),af285Stat=()=>{},afp298Img=()=>{},
 af285Emit=(k,u,v)=>{const f={k,x0:u.x,...v};paints.push(f);return f;};
function tests(d,l,k){
 paints=[];dmg=[];side=[];
 const team=d===1?'ally':'enemy',opp=d===1?'enemy':'ally',u={uid:1,heroType:'af37_agir_zirhli',team,lane:l,x:.5,hp:120,maxHp:120,atk:20};
 const original={uid:2,team:opp,lane:l,hp:100,x:.5+d*(k==='near'?.065:.15)};
 const back={uid:3,team,lane:l,hp:60,maxHp:100,x:.5-d*.04};
 const near={uid:4,team:opp,lane:l,hp:100,x:.5+d*(k==='outer'?.105:.055)};
 units=[u,original,back];
 const def=AF285_DEFS[u.heroType],c=def.plan(u);if(c.t!==original)throw Error('plan');
 c.lane=l;
 if(k==='lane'||k==='interrupted')original.lane=(l+1)%3;
 if(k==='dead'||k==='outer')original.hp=0;
 if(k!=='interrupted'&&k!=='near')units.push(near);
 if(af285Retarget(u,def,c)){af285Impact(u,def,c);af285Impact(u,def,c);}
 return {paints,dmg,side,ward:u._af285Ward||0};
}
`;
const Cs=[0,1].map(v=>{const c=vm.createContext({});let s=pieces;if(v)for(const [o,n] of h)s=s.replace(o,n);vm.runInContext(fixture+s,c);return c});
const rows=[];
for(const d of [-1,1])for(const l of [0,1,2])for(const k of ['lane','dead','outer','near','interrupted']){
 const [r,g]=Cs.map(c=>JSON.parse(JSON.stringify(vm.runInContext(`tests(${d},${l},'${k}')`,c))));
 const sheet=o=>o.paints.find(x=>x.k==='sheetfx'),slam=o=>o.paints.find(x=>x.k==='steel_slam');
 a.deepEqual(r.dmg,g.dmg);a.deepEqual(r.side,g.side);a.equal(r.ward,g.ward);a.deepEqual(slam(r),slam(g));
 if(k==='interrupted')a.deepEqual(r.paints,g.paints);
 else{a.equal(sheet(r).x0,.5+d*(k==='near'?.065:.15));a.equal(sheet(g).x0,k==="near"?sheet(r).x0:slam(g).x1);a.equal(sheet(g).lane,l);a.equal(g.ward,9);}
 rows.push({d,l,k,r,g});
}
console.log(JSON.stringify({base,target,delta,cases:rows.length,edits:h.map(([old,new0])=>({old,new:new0})),rows},null,2));
