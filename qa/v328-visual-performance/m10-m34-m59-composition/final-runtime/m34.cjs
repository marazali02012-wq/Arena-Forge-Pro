const fs=require('fs'),vm=require('vm'),a=require('node:assert/strict'),crypto=require('crypto');
const raw=fs.readFileSync(0);let s=raw.toString();a.equal(crypto.createHash('sha256').update(raw).digest('hex'),'9e3423c1fe6e7d1419cdcd753ca012184bdeacae5e7d26db2e35c49c937814a6');
const green=true,old='k==="ability_burst"?function(f,p){if(f.card==="afn_el_arabali_topcu")return draw(f,p);}',next='k==="ability_burst"?function(f,p){if(f.card==="afn_el_arabali_topcu"||(f.card==="af37_muhendis_nisanci"&&f.a===3&&f.b===.45))return draw(f,p);}';
a(s.indexOf(next)>=0&&s.indexOf(next)===s.lastIndexOf(next));
const out={old,new:next,delta:next.length-old.length,sha:crypto.createHash('sha256').update(s).digest('hex')};
const part=(x,y)=>{let p=s.indexOf(x),q=s.indexOf(y,p);a(p>=0&&q>p);return s.slice(p,q);};
const base=part('function af285Emit(k,u,o){','function af285NetFx')+part('function af285BeginCast(u,def){','function af285Cancel')+part('AF285_DEFS.af37_muhendis_nisanci={','var AF285_SOULS=')+part('function af285Effect(u,key,x,life,color,scale=1)','function af285AreaHit(')+part('AF285_VFX.scout_arrow=function(f,p){','AF285_VFX.scout_mark=')+part('(function(){const n=function(){};for(const k','/* ===== v2.98 SPRITE')+part('const AFP298_MAP = Object.freeze','const AFP298_BODYFX'); // replace final segment below
const emit=s.slice(s.indexOf('function afp298Emit(u, c, when)'),s.indexOf('function afp298Emit(u, c, when)')+12000), end=emit.indexOf('\n};',emit.indexOf('AF285_VFX.sheetfx'));
a(end>0);
const wire=part('function af285NetFx(){','/* ---- yetenek akışı ---- */');
const cloud=part('function af310CloudBurst(f,p){','/* AF310_EARTH_TRAVEL_VISUAL */');
const rows=[];const asset=require('../v328-next-m34/asset.json');
const geometry=part('function laneY(l,x){','function poly(')+part('function af285Pos(u){','function af285Unit(');
const targetCheck=part('function af285ValidTarget(u,v,range){','function af285BoneWall(');
const realMeta=part('const AFP298_META =','/* tür ->');
const dispatch=part('  for(const f of af285Fx){\n    const p=(elapsed-f.t0)/f.life;','  for(const render of afBulkFx4Draws)');

for(const facing of [1,-1])for(const width of [740,800])for(const lane of [0,1,2])for(const mode of ['hold','advance','sideExit','rangeExit']){
 const u={team:facing>0?'ally':'enemy',heroType:'af37_muhendis_nisanci',x:.5,lane,atk:20,hp:100,_vis:Object.defineProperty({},'muzzleX',{get(){throw Error('read muzzle');}})};
 const t={team:facing>0?'enemy':'ally',x:.5+facing*.08,lane,hp:100},t2={...t,x:.5+facing*.14};const events=[],later=[],trace=[];
 const ctx={window:{},AF285_DEFS:{},AF285_VFX:{},AF222_DRAW:{},AF285_CUE:{},elapsed:3,W:width,H:360,af310DragonLayout:null,AF_LANE_CENTERS:[.315,.5,.685],af320PxFor:()=>42,LOW_POWER_DEVICE:false,af285Fx:[],af285FxSeq:0,units:[u,t,t2],AF285_CAST:2,AFP298_BODYFX:new WeakMap(),AFP298_META:[],afp298Img:()=>({naturalWidth:800,naturalHeight:800}),af285Retarget:()=>true,af285Phase:(u,phase,life)=>{u._af285S=phase;u._af285A=3;u._af285B=3+life;},af291Observe:(u,f)=>f(),af222Ok:()=>false,af285Stat(){},af285Dir:()=>facing,af285Front:()=>[t,t2],af285Hittable:v=>v.hp>0,af267Armored:v=>v===t2,af285ValidTarget:()=>true,af327DealDamage:(v,n,m)=>{v.hp-=n;events.push({at:ctx.elapsed,n,kind:m.kind});},afA09GlyphFX:new WeakMap(),AF310_CLOUD:"afn_bulut_dalgici",AF285_COLORS:Array(8).fill("#fff"),af327Glow(){},af285Dmg:(u,v,n)=>{v.hp-=n;events.push({at:ctx.elapsed,n});return n;},af285Later:(dt,f)=>later.push({at:ctx.elapsed+dt,f}),af285At:(lane,x)=>({x:64+672*x,y:170,px:80}),ctx:{save(){},restore(){},translate(...x){trace.push(['translate',...x]);},scale(...x){trace.push(['scale',...x]);},drawImage(_, ...x){trace.push(['drawImage',...x]);},beginPath(){trace.push(['line']);},arc(){},fill(){},ellipse(...x){trace.push(["ellipse",...x]);},moveTo(){},lineTo(){},stroke(){}}};
 vm.createContext(ctx);vm.runInContext(base+wire+cloud+geometry+targetCheck+realMeta+emit.slice(0,end+3)+'\nthis.tick=()=>{'+dispatch+'};',ctx);
 const def=ctx.AF285_DEFS[u.heroType],plan=def.plan(u),cast=u._af285C={...plan,x:t.x,lane:u.lane,data:{}};ctx.af285BeginCast(u,def);ctx.afp298Emit(u,cast,'cast');a.equal(cast.t,t2);
 const [bolt,sheet]=ctx.af285Fx;a.equal(bolt.k,'ability_bolt');a.equal(bolt.x1,t2.x);a.equal(sheet.a,13);a.equal(sheet.x1,t2.x);a.equal(bolt.x0,u.x);a.equal(sheet.x0,u.x);

 const preHP=t2.hp,launchX=t2.x;
 if(mode==='advance')t2.x+=facing*.06;
 if(mode==='sideExit')t2.lane=(lane+1)%3;
 if(mode==='rangeExit')t2.x=.5+facing*.38;
 ctx.elapsed=cast.hitAt;ctx.af285Impact(u,def,cast);ctx.af285Impact(u,def,cast);
 const valid=mode==='hold'||mode==='advance';
 a.equal(events.length,Number(valid));a.equal(t2.hp,valid?preHP-21:preHP);
 const paints=t=>{ctx.elapsed=t;trace.length=0;ctx.tick();return trace.map(q=>q.slice());};
 const shot=paints(cast.hitAt);
 a.equal(shot.filter(x=>x[0]==='drawImage').length,1);a.equal(shot.some(x=>x[0]==='scale'),facing<0);
 const hitMark=shot.filter(q=>q[0]==="ellipse");
 const receipt=ctx.af285Fx.filter(q=>q.k==="ability_burst");
 a.equal(receipt.length,Number(valid));a.equal(hitMark.length,Number(valid&&green));
 if(valid){a.equal(receipt[0].x0,t2.x);a.equal(receipt[0].lane,lane);a.equal(receipt[0].life,.28);if(green)a.equal(hitMark[0][1],ctx.af285At(lane,t2.x).x);}
 let mirrored;
 if(valid){
   const list=JSON.parse(JSON.stringify(ctx.af285NetFx()));
   const pre=ctx.af285Fx;
   ctx.af285ApplyNetFx(list);
   const net=paints(cast.hitAt).filter(q=>q[0]==="ellipse");
   a.equal(net.length,Number(green));
   if(green)a.equal(net[0][1],ctx.af285At(lane,1-t2.x).x);
   mirrored=net[0]?.[1]??null;
   ctx.af285Fx=pre;
   a.equal(paints(cast.hitAt+.28-1e-6).filter(q=>q[0]==="ellipse").length,Number(green));
   a.equal(paints(cast.hitAt+.28+1e-6).filter(q=>q[0]==="ellipse").length,0);
 }
 const last=paints(3+.6-1e-6);a(last.some(x=>x[0]==='drawImage'));a.equal(paints(3+.6+1e-6).length,0);
 a.equal(sheet.x1,launchX);a.equal(sheet.lane,lane);a.equal(shot[0][1],width*.5);
 const bounds=(v)=>width*.08+width*.84*v;
 const draw=shot.find(q=>q[0]==='drawImage'), frame=draw[1]/200+4*draw[2]/200;
 const alphaTip=shot[0][1]+facing*(draw[5]+draw[7]*asset.frames[frame].alpha[2]/200);
 rows.push({facing,width,lane,mode,hit:valid,launchX,actualX:t2.x,actualLane:t2.lane,castEndpointPx:bounds(launchX),actualEndpointPx:bounds(t2.x),alphaTip,hitMark,mirrored,frame,artAtImpact:shot,last,events});
}
console.log(JSON.stringify({recipe:out,cases:rows.length,advanced:rows.filter(r=>r.mode==='advance').length,rows},null,2));
