const fs=require('fs'),crypto=require('crypto'),a=require('assert/strict');
const raw=fs.readFileSync(0),hash=b=>crypto.createHash('sha256').update(b).digest('hex');
a.equal(hash(raw),'6d87242cb84785a2dcd277aa93b8cd9b408fd83f17e8683cce5a7432ff80648d');
const s=raw.toString(),id='af37_buz_muhafizi';
const cut=(x,y)=>{const p=s.indexOf(x),q=s.indexOf(y,p+x.length);a(p>=0&&q>p,x);return s.slice(p,q)};
const fn=x=>cut(x,'\n}')+'\n}';
const dome=fn('AF285_CUE.dome=function');
const old='  const im=af285DomeImg(u._af285DomeC|0);if(!im)return;';
const add="  if(u.heroType==='af37_buz_muhafizi'&&u._af285DomeC===2&&(u._afp177CaptiveBy||u._afp177CaptiveUntil>elapsed))return;\n";
a.equal(dome.split(old).length,2);
const repl=add+old;
const d=fn('AF285_DEFS.af37_buz_muhafizi=' )+';';
const bite=fn('function af285Bite(');
const release=fn('function afp177Release(');
const captureDispatch=cut("  if(u._afp177CaptiveBy||u._afp177CaptiveUntil>elapsed){u._vis=null;return;}",'  if(u.team');
const renderLoop=cut("  for(const u of units){\n    if(!u)continue;\n    if(u._af285Vine>0", "  for(const f of af285Fx)");
const clean=s.match(/\(function\(\)\{const n=function\(\)\{\};for\(const k of \["glow"[^\n]+/)[0];
a(!clean.includes('"dome"')); a(clean.includes('"ice_spikes"'));
a(s.includes("af37_buz_muhafizi: ['tank', 4, 216, 23"));
a(s.includes("afn_gece_yirticisi: ['assassin', 5, 132, 26"));
const domeMeta=JSON.parse(s.match(/var AF285_DOME_META=(\{[^\n;]+\});/)[1]);
const scene=(green,world,u,e,t,paint)=>new Function('world','u','e','t','paint','META',`
const AF285_CUE={},AF285_DEFS={},AF285_VFX={},H=360,units=[u,e,t];let elapsed=5;
const ctx={globalAlpha:1,save(){},restore(){this.globalAlpha=1;},drawImage(...v){paint.push(v.slice(1));}};
const laneX=x=>world.w*(.08+.84*x),laneY=l=>110+68*l,af320PxFor=()=>54,AF285_DOME_META=META;
const af285DomeImg=()=>({loaded:true}),burst=()=>{},afM58Hit=()=>{},afM58Hold=()=>{},afM58Kind=e.heroType;
const af264Targetable=v=>v.hp>0&&!v._afp177CaptiveBy,af264Buried=()=>false,af264Hidden=()=>false,afV310ArmorReceipts=new WeakMap();
const af285Dmg=(src,v,d)=>{const absorb=Math.min(v.absorb||0,d);v.absorb=(v.absorb||0)-absorb;v.hp-=d-absorb;return d-absorb;};
const af285LibEmit=()=>{},af285Emit=()=>{},af330Uid=v=>v.uid;
const af264Root=()=>true,af264Slow=()=>true;
`+cut('function af285Dir(u)','function af285Allies(')+fn('function af285Pushable(')+fn('function af285ValidTarget(')+fn('function af327Shield(')+fn('function af285DomeOn(')+cut('function af285Pos(u)','function af285Unit(uid,team)')+d+bite+release+
(green?dome.replace(old,repl):dome)+';'+
'function drawBody(u){'+captureDispatch+' u._vis={x:laneX(u.x),y:laneY(u.lane),px:60,top:66};}\nfunction frame(){drawBody(u);'+renderLoop+'}\n'+
'return {impact(){AF285_DEFS[u.heroType].impact(u,{t});},bite(){af285Bite(e,u);},release(){return afp177Release(e);},frame(time){elapsed=time;frame();}};')(world,u,e,t,paint,domeMeta);
const rows=[];
for(const w of [740,800])for(const lane of [0,1,2])for(const dir of [1,-1])for(const scenario of ['early','expires-hidden','depleted-hidden','timer-only']){
 const results=[];
 for(const green of [false,true]){
  const p=[],u={uid:19,heroType:id,x:.5,lane,hp:216,maxHp:216,atk:23,team:dir>0?'ally':'enemy'};
  const e={uid:58,heroType:'afn_gece_yirticisi',x:.5+dir*.055,lane,hp:132,maxHp:132,atk:26,team:dir>0?'enemy':'ally'};
  const t={uid:2,x:.5+dir*.075,lane,hp:100,team:e.team};
  const z=scene(green,{w},u,e,t,p);
  z.impact(); a.equal(u.absorb,30);a.equal(u.absorbUntil,9);a.equal(u._af285DomeC,2);a.equal(t.hp,87.35);
  const snap=(label,time,count)=>{z.frame(time);a.equal(p.length,count,[label,w,lane,dir,green]);const res={count,frames:p.map(i=>i.slice(0,2)),centerX:p.map(i=>i[4]+i[6]/2),life:[u._af285Dome,u._af285DomeB,u.absorb,u.absorbUntil,u.hp],visible:!!u._vis};p.length=0;return res;};
  const before=snap('before',5.2,1);a(before.visible);
  if(scenario==='expires-hidden')z.frame(8.0); else z.frame(5.3); p.length=0;
  z.bite();a.equal(u._afp177CaptiveBy,e);a(u.absorb>0);
  let ts=scenario==='expires-hidden'?8.1:5.4;
  if(scenario==='timer-only'){u._afp177CaptiveBy=null;}
  const hidden=snap('hidden',ts,green?0:1);a(!hidden.visible);
  if(scenario==='depleted-hidden')u.absorb=0;
  let later;
  if(scenario==='expires-hidden'||scenario==='depleted-hidden'){
    ts=scenario==='expires-hidden'?9:5.5;
    later=snap('break start hidden',ts,green?0:1);
    a.equal(later.life[1],ts);
    const end=snap('break finished hidden',ts+.43,0);a.deepEqual(end.life.slice(0,2),[0,0]);
    ts+=.43;
  }
  if(scenario==='timer-only'){u._afp177CaptiveUntil=0;}else a(z.release());
  const after=snap('released',ts+.01,scenario==='expires-hidden'||scenario==='depleted-hidden'?0:1);a(after.visible);
  results.push({before,hidden,later,after});
 }
 a.deepEqual(results[0].before,results[1].before);a.deepEqual(results[0].after,results[1].after);
 a.deepEqual(results[0].hidden.life,results[1].hidden.life);
 a.deepEqual(results[0].later?.life,results[1].later?.life);
 rows.push({w,lane,dir,scenario,stock:results[0],candidate:results[1]});
}
const domeOffset=raw.indexOf(Buffer.from(dome));
const i=domeOffset+Buffer.byteLength(dome.slice(0,dome.indexOf(old)));
a(raw.subarray(i,i+Buffer.byteLength(old)).equals(Buffer.from(old)));
const out=Buffer.concat([raw.subarray(0,i),Buffer.from(add),raw.subarray(i)]);
a(Buffer.concat([out.subarray(0,i),out.subarray(i+Buffer.byteLength(add))]).equals(raw));
console.log(JSON.stringify({base:hash(raw),candidate:hash(out),delta:Buffer.byteLength(add),rows,edit:{old:"  }\n"+old,new:"  }\n"+repl},scope:'actual M19 impact and exact shield/dome + M58 bite/release, isolated fixture render with simplified damage and game state dependencies; no browser, device or live game'},null,2));
