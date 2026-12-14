const fs=require('node:fs'),a=require('node:assert/strict'),crypto=require('node:crypto');
const s=fs.readFileSync(process.argv[2],'utf8'),id='afn_sicrayan_kocbasi',art=require('./art.json');
const cut=(b,e)=>{const i=s.indexOf(b);a(i>=0);const j=s.indexOf(e,i);a(j>i);return s.slice(i,j);};
let data=art.sheets, source=Object.fromEntries(Object.entries(data).map(([k,x])=>[k,{cell:x.cell,cols:x.cols,boxes:x.box}]));
const snippets=[cut('function af285Retarget(u','function af285Cancel('),cut('function af285PoseOf(u)','function af285PoseEnv('),cut('window.__AF285Pose=function(u)','/* ---- çizim ---- */'),cut('function af285StartTravel(u','const afA03Tunnels'),cut('function af285ValidTarget(u','function af285BoneWall'),cut('function afA05Draw(u','const afA08Atlas')].join('\n');
const build=new Function('afA05Sheets','geometry',`
let elapsed=0,units=[],receipts=[]; const AF285_DEFS={},AF285_WIND=1,AF285_CAST=2,AF285_REC=3;
const window={}, afA05Preload=()=>{},afA05Images=afA05Sheets,ready=()=>true,af285Hittable=v=>!!v&&v.hp>0&&!v.hidden;
const af285Stat=()=>{},af285Dir=u=>u.team==='ally'?1:-1,af291Observe=(_u,fn)=>fn(),af222Ok=()=>false,
 af285Phase=(u,phase,d)=>{u._af285S=phase;u._af285A=elapsed;u._af285B=elapsed+d;},
 af285Ease=t=>t<.5?2*t*t:1-Math.pow(-2*t+2,2)/2,requiredUnitGap=()=>.04;
const af285AreaHit=(u,x,...o)=>{receipts.push({type:'area',x});return [];},
 af285LibEmit=(u,k,x)=>receipts.push({type:k,x}),af285Effect=(u,k,x)=>receipts.push({type:k,x});
`+snippets+`
const def=AF285_DEFS.${id};
return {set(t,z){elapsed=t;units=z;}, cast(u,t){u._af285C={t,lane:u.lane,data:{},done:false};af285BeginCast(u,def);},
 move(u){af285TravelStep(u);},impact(u){af285Impact(u,def,u._af285C);},rec(u){af285Phase(u,AF285_REC,def.rec);},
 draw(u,px){let d;const ctx={globalAlpha:1,save(){},restore(){},translate(x,y){d={x,y}},scale(x,y){d.dir=x},
 drawImage(im,sx,sy,w,h,dx,dy,dw,dh){d={...d,dx,dy,k:dw/w};}};
 const up=af285PoseDY(u,px),o=afA05Draw(u,ctx,{hurtAt:-Infinity},elapsed,u.x*800,170+up,px,u.team==='ally'?1:-1,1,false,false,Infinity,.33);
 return {...o,...d,up};},receipts};`);
const out=[];
for(const team of ['ally','enemy'])for(const px of [60,76]){
 const d=team==='ally'?1:-1;
 for(const variant of ['moves-after-lock','out-of-range-at-cast','zero-span']) {
  const e=build(source,{[id]:art.g}),u={heroType:id,team,x:.5,lane:1,hp:100};
  const enemy={team:team==='ally'?'enemy':'ally',x:.5+d*(variant==='out-of-range-at-cast'?.34:variant==='zero-span'?.02:.18),lane:1,hp:100};
  const roster=[u,enemy], at=t=>e.set(t,roster);
  at(10);e.cast(u,enemy);a.equal(u._af285S,2);
  const tr=u._af285C.data.travel;
  a.equal(!!tr,variant!=='out-of-range-at-cast');
  if(variant==='moves-after-lock')enemy.x=.5+d*.29;
  if(variant==='zero-span')a.equal(tr.to,tr.from);
  const snaps=[];
  for(const offset of [.001,.13,.26,.39,.519]){
   at(10+offset);e.move(u);
   const o=e.draw(u,px), bottom=data[o.state].bounds[1][o.frame][3];
   snaps.push({t:offset,state:o.state,frame:o.frame,x:u.x,sole:o.y+o.dy+bottom*o.k-170,dir:o.dir});
  }
  at(10.52);e.impact(u);e.impact(u);e.rec(u);
  for(const off of [0,.04,.08,.16,.30]){
   at(10.52+off);const o=e.draw(u,px),bottom=data[o.state].bounds[1][o.frame][3];
   snaps.push({t:.52+off,state:o.state,frame:o.frame,x:u.x,sole:o.y+o.dy+bottom*o.k-170,dir:o.dir});
  }
  a.equal(e.receipts.length,tr?3:0);
  if(tr)a.ok(e.receipts.every(r=>r.x===tr.to));
  a(snaps.every(o=>o.dir===-d));
  out.push({team,px,variant,travel:tr??null,receipts:e.receipts,snaps});
 }
}
for(const team of ['ally','enemy']){
 const e=build(source,{[id]:art.g}),u={heroType:id,team,x:.5,lane:1,hp:100,_af285S:2,_af285A:10,_af285B:10.52};
 e.set(10.26,[u]);const o=e.draw(u,60);a.equal(o.state,'special');a.equal(o.frame,15);a(o.up<-30);
 out.push({variant:'mirrored-no-record',team,snaps:[o]});
}
console.log(JSON.stringify(out,null,2));
const invalid=out.filter(x=>x.variant==='out-of-range-at-cast');
a(invalid.every(x=>x.snaps.every(o=>o.state!=='special'&&Math.abs(o.sole)<.35)), 'no travel must not paint airborne or REC special');
