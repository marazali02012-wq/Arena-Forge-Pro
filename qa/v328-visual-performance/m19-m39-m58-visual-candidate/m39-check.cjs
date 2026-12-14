const fs=require('fs'),vm=require('vm'),a=require('node:assert/strict'),crypto=require('crypto');
const raw=fs.readFileSync(0),s=raw.toString();a.equal(crypto.createHash('sha256').update(raw).digest('hex'),'6d87242cb84785a2dcd277aa93b8cd9b408fd83f17e8683cce5a7432ff80648d');
const part=(x,y)=>{let p=s.indexOf(x),q=s.indexOf(y,p);a(p>=0&&q>p);return s.slice(p,q);};
const base=part('function af285Emit(k,u,o){','function af285NetFx')+part('function af285BeginCast(u,def){','function af285Cancel')+part('function af285Bolt(u,c,life,color,arc=0)','function af285AreaHit')+part('const afM39ContactDraw=','for(const [type,def]')+part('function af285ValidTarget(', 'function af285BoneWall(')+part('function af327Timed(', 'function af327AddDot(')+part('AF285_VFX.scout_arrow=function(f,p){','AF285_VFX.scout_mark=')+part('(function(){const n=function(){};for(const k','/* ===== v2.98 SPRITE')+part('const AFP298_MAP = Object.freeze','const AFP298_BODYFX'); // replace final segment below
const emit=s.slice(s.indexOf('function afp298Emit(u, c, when)'),s.indexOf('function afp298Emit(u, c, when)')+12000), end=emit.indexOf('\n};',emit.indexOf('AF285_VFX.sheetfx'));
a(end>0);


const edits=[
 {old:'const afM39ContactDraw=AF285_VFX.ability_burst;',new:'const afM39SealReceipt=new WeakSet();\nconst afM39ContactDraw=AF285_VFX.ability_burst;'},
 {old:"    af327Timed(t,'vuln','vulnUntil',t.isBoss?.065:.18,2.25);",new:"    afM39SealReceipt.add(c);\n    af327Timed(t,'vuln','vulnUntil',t.isBoss?.065:.18,2.25);"},
 {old:"    const m29=u.heroType==='afn_kok_titani'&&e.s===30&&when==='impact';",new:"    if(u.heroType==='mage'&&e.s===29&&when==='impact'&&!afM39SealReceipt.has(c))continue;\n    const m29=u.heroType==='afn_kok_titani'&&e.s===30&&when==='impact';"}
];
const sh=crypto.createHash('sha256');let pos=0,delta=0;
const anchors=edits.map(e=>({...e,pos:raw.indexOf(e.old)})).sort((a,b)=>a.pos-b.pos);
for(const e of anchors){a(e.pos>=pos&&e.pos===raw.lastIndexOf(e.old));sh.update(raw.subarray(pos,e.pos));sh.update(e.new);pos=e.pos+e.old.length;delta+=e.new.length-e.old.length;}
const ch=sh.update(raw.subarray(pos)).digest('hex');
const undo=crypto.createHash('sha256');let ix=0;for(const e of anchors){undo.update(raw.subarray(ix,e.pos));undo.update(e.old);ix=e.pos+e.old.length;}a.equal(undo.update(raw.subarray(ix)).digest('hex'),crypto.createHash('sha256').update(raw).digest('hex'));
const wrapper=part('(function () {\n  const B = af285BeginCast;', '})();')+'})();';
const stock=base+emit.slice(0,end+3)+wrapper;
let green=stock;for(const {old,new:n} of edits){a(green.includes(old));green=green.replace(old,n);}
const rows=[];
function run(src,W,facing,lane,mode){
 const u={team:facing>0?'ally':'enemy',heroType:'mage',x:.5,lane,atk:20,hp:100};
 const t={team:facing>0?'enemy':'ally',x:.5+facing*.1,lane,hp:100};
 const decoy={...t,x:.5+facing*.15};const events=[],later=[],trace=[];
 const ctx={window:{},AF285_DEFS:{},AF285_VFX:{},AF222_DRAW:{},AF285_CUE:{},AF285_COLORS:[],elapsed:3,LOW_POWER_DEVICE:false,af285Fx:[],af285FxSeq:0,units:[u,t,decoy],AF285_CAST:2,AFP298_BODYFX:new WeakMap(),AFP298_META:[],afp298Img:()=>({naturalWidth:640,naturalHeight:640}),af285Retarget:()=>true,af285Phase:(u,phase,life)=>{u._af285S=phase;u._af285A=3;u._af285B=3+life;},af291Observe:(u,f)=>f(),af222Ok:()=>false,af285Stat(){},af285Dir:()=>facing,af285Front:()=>[t,decoy],af285Hittable:v=>v.hp>0&&!v.cap,af285Dmg:(u,v,n)=>{const take=Math.min(v.absorb||v._af264Ice||0,n); if(v.absorb)v.absorb-=take;else if(v._af264Ice)v._af264Ice-=take;v.hp-=n-take;events.push({at:ctx.elapsed,n,x:v.x,take});return n-take;},af285Later:(dt,f)=>later.push({at:ctx.elapsed+dt,f}),af285At:(lane,x)=>({x:W*.08+W*.84*x,y:165+lane*35,px:52}),ctx:{save(){},restore(){},translate(...x){trace.push(['translate',...x]);},scale(...x){trace.push(['scale',...x]);},drawImage(_, ...x){trace.push(['drawImage',...x]);}}};
 vm.createContext(ctx);vm.runInContext(src,ctx);
 const def=ctx.AF285_DEFS[u.heroType],plan=def.plan(u),cast=u._af285C={...plan,x:t.x,lane,data:{}};ctx.af285BeginCast(u,def);
 ctx.elapsed=cast.hitAt;
 if(mode==='side')t.lane=(lane+1)%3;
 if(mode==='range')t.x=.5+facing*.32;
 if(mode==='immune')t.immuneUntil=8;
 if(mode==='shield'){t.absorb=30;t.absorbUntil=8;}
 if(mode==='ice'){t._af264Ice=30;t._af264IceUntil=8;}
 if(mode==='stronger'||mode==='equal'){t.vuln=mode==='stronger'?.25:.18;t.vulnUntil=4;}
 ctx.af285Impact(u,def,cast);ctx.af285Impact(u,def,cast);
 const fx=ctx.af285Fx.filter(f=>f.k==='sheetfx'&&f.a===29);
 if(fx[0])ctx.AF285_VFX.sheetfx(fx[0],.2);
 if(mode==='late-exit')t.lane=(lane+1)%3;
 if(mode==='moving')t.x+=facing*.055;
 if(later.length){ctx.elapsed=later[0].at;later[0].f();}
 return JSON.parse(JSON.stringify({fx,trace,hp:t.hp,v:t.vuln,until:t.vulnUntil,events,impact:ctx.af285Fx.filter(f=>f.k==='m39_contact'),other:ctx.af285Fx.filter(f=>f.k!=='sheetfx')}));
}
for(const facing of [1,-1])for(const W of [740,800])for(const lane of [0,1,2])for(const mode of ['moving','late-exit','side','range','immune','stronger','equal','shield','ice']){
 const x=run(stock,W,facing,lane,mode),y=run(green,W,facing,lane,mode),valid=['moving','late-exit','stronger','equal','shield','ice'].includes(mode);
 a.equal(x.fx.length,1);a.equal(y.fx.length,Number(valid));a.equal(y.trace.filter(r=>r[0]==='drawImage').length,Number(valid));
 if(valid)a.deepEqual(x,y);else a.deepEqual({...x,fx:[],trace:[]},y);
 if(mode==='moving'){a.equal(y.impact.length,1);a.equal(y.impact[0].x0,.5+facing*.1+facing*.055);}
 if(mode==='late-exit'){a.equal(y.impact.length,0);a.equal(y.v,.18);}
 if(['shield','ice'].includes(mode)){a.equal(y.impact.length,1);a.equal(y.hp,100);a.equal(y.v,.18);}
 if(mode==='stronger'){a.equal(y.impact.length,1);a.equal(y.v,.25);}
 rows.push({W,facing,lane,mode,red:x.fx.length,green:y.fx.length,hp:y.hp,v:y.v,until:y.until,contact:y.impact.length});
}
console.log(JSON.stringify({base:crypto.createHash('sha256').update(s).digest('hex'),candidate:ch,delta,edits,cases:rows.length,rows},null,2));
