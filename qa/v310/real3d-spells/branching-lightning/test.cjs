'use strict';
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const {createServer}=require('node:http'),{chromium}=require('playwright');
const [file,out]=process.argv.slice(2),low=process.env.LOW==='1',changed=process.env.NEW==='1',record=process.env.MOVIE==='1';
fs.mkdirSync(out,{recursive:true});
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const probe=`
window.dotQA=(()=>{
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};


 let g,mesh,layer,atlas,failCount,zigs,atlasResolved;
 const pack=JSON.parse(document.getElementById('afxAssets').textContent).sheets;
 const pic=pack.afnew_te_thorns?.src,tex=pic?.[0]==='@'?pack[pic.slice(1)]?.src:pic;
 const image=ctx.drawImage,drawGame=draw,deal=af327DealDamage,resolve=af327Resolve,fx=af327Fx,zig=af327Zig;
 let current=null;
 const oldResolved=AFX.resolved,forceZig=${process.env.FORCE_ZIG==='1'};
 AFX.resolved=function(f){if(forceZig&&f.kind==='zap'&&f.ev?.sp?.id==='te_thorns')return false;const yes=oldResolved(f);if(g&&yes&&f.kind==='zap'&&f.ev?.sp?.id==='te_thorns')atlasResolved.add(f);return yes;};
 af327Resolve=function(ev){current=ev;try{return resolve(ev);}finally{current=null;}};
 af327DealDamage=function(u,a,opt){
  const before=u.hp,b=u.absorb||0,h=deal(u,a,opt);
  if(g&&current?.sp?.id==='te_thorns')g.hits.push([current.side.team,u.uid,a,before,u.hp,h,b,u.absorb||0,u.x,u.lane]);
  return h;
 };
 af327Fx=function(f){
  if(g&&f.kind==='zap'&&f.ev?.sp?.id==='te_thorns')g.edges.push([f.ev.side.team,f.lane,f.x0,f.x1,elapsed,f.life]);
  return fx(f);
 };
 if(typeof afV310ThornDraw==='function'){
  const draw0=afV310ThornDraw;
  afV310ThornDraw=function(f,t,px,x0,y0,x1,y1){
   const yes=draw0(f,t,px,x0,y0,x1,y1);
   if(yes&&g){
    const s=afV310RealSpellSurface,{gl,u}=s,m=afV310ThornMeshes.get(s),r=afV310ThornEdges.get(f);
    mesh.push([f.ev.side.team,r.order,r.source,r.target,x0,x1,...gl.getUniform(gl.getParameter(gl.CURRENT_PROGRAM),u.Center),
     ...gl.getUniform(gl.getParameter(gl.CURRENT_PROGRAM),u.ThornArc),m.count/3]);
   }
   return yes;
  };
 }
 af327Zig=function(...a){
  if(g&&!zigs.some(z=>z[0]===a[0]&&z[1]===a[1]&&z[2]===a[2]&&z[3]===a[3]&&z[5]===a[6]))zigs.push([a[0],a[1],a[2],a[3],a[5],a[6]]);
  return zig(...a);
 };
 ctx.drawImage=function(...a){
  if(g&&a[0]===afV310RealSpellSurface?.canvas){
   if(g.fault){failCount++;throw Error('injected composite failure');}
   layer++;
  }else if(g&&tex&&a[0]?.src===tex)atlas++;
  return image.apply(this,a);
 };
 draw=function(...a){if(!g||g.render)return drawGame(...a);};
 function unit(uid,team,lane,x,hp){
  const type='af37_kilicli_asker',h=heroStats(type);
  return {uid,team,heroType:type,lane,x,hp,maxHp:700,level:1,isRoster:true,speed:0,cd:1e5,attackPeriod:h.period,mass:h.mass,power:h.power,atk:h.atk,phase:0,dots:{},spawnedAt:10,showLabelUntil:0,facingDir:team==='ally'?1:-1,_af285R:Infinity};
 }
 return {
  layoutWidth(){resize(true);return W;},
  start(){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;try{startGame('arena');}
   finally{window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=false;window.__afVsPass=false;}stop();},
  ready(){draw(.016);return !!battlefieldCacheCanvas&&!!battlefieldCacheKey&&window.__AFPBattleSceneFrameReady;},
  setup(team,lane,lv,mode){
   stop();g=null;playing=true;battlePaused=false;gameMode='arena';gameSpeed=1;elapsed=10;enemyClock=0;eventClock=0;
   af330State=0x31064;let seed=0x31064;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
   af285ResetBattleEffects();af323Shots=[];af323Resolved=[];shots=[];particles=[];combatTexts=[];fallenUnits=[];
   allySharedHP=allyTowerMax;enemySharedHP=TOWER_MAX_HP;
   for(let i=0;i<3;i++){allyTowerHP[i]=allyTowerMax;enemyHP[i]=TOWER_MAX_HP;}
   const foe=team==='ally'?'enemy':'ally';
   const make=(t,id,level,hero)=>af332MakeSide(t,hero,12,t==='enemy'?{abil:2,lv:12}:null,[id],{[id]:level});
   const side=make(team,'te_thorns',lv,'terrin'),other=make(foe,mode==='mixed'?'va_chain':'te_thorns',7,mode==='mixed'?'valen':'terrin');
   af327S=team==='ally'?side:other;af327E=team==='enemy'?side:other;af327E.think=af327E.laneThink=1e6;af327E.fx=af327S.fx;af332B={ally:null,enemy:null};
   const at=d=>team==='ally'?d:1-d,cross=(lane+1)%3;
   const troop=Array.from({length:7},(_,i)=>unit(i+1,foe,lane,at(.17+.102*i),700));
   const outside=unit(21,foe,cross,at(.45),617),otherUnits=[unit(22,team,lane,at(.18),660),unit(23,team,lane,at(.87),630)];
   const tracked=[...troop,outside,...otherUnits];units=tracked.slice();
   if(mode==='shield')for(const u of troop){u.absorb=300;u.absorbUntil=25;}
   if(mode==='immune')for(const u of troop)u.immuneUntil=20;
   if(mode==='kill')for(const u of troop)u.hp=4;
   if(mode==='barrier')troop[2].isBarrier=1;
   if(mode==='buried')troop[1]._afp179Buried=1;
   if(mode==='single')units=[troop[3],outside,...otherUnits];
   if(mode==='range')units=[troop[0],troop[6],outside,...otherUnits],troop[0].x=.05,troop[6].x=.92;
   if(mode==='close')units=[troop[0],troop[1],outside,...otherUnits],troop[1].x=troop[0].x+.002;
   if(mode==='empty')units=[outside,...otherUnits];
   side.abil[0].cd=other.abil[0].cd=0;if(mode==='blocked')side.abil[0].cd=7;
   if(mode==='mixed'||mode==='dual')af327Cast(0,lane,.5,other);
   const errors=window.__arenaForgeTickErrors||0;
   const cast=af327Cast(0,lane,.5,side),event=side.events.filter(x=>x.sp).at(-1);
   g={cross,foe,team,lane,mode,side,other,tracked,errors,i:0,render:true,event,mixedEvent:other.events.find(x=>x.sp),hits:[],edges:[],castTarget:event?.target?.uid??null};
   mesh=[];zigs=[];atlasResolved=new Set();layer=atlas=failCount=0;draw(.016);last=performance.now();lastPresentedFrame=last;stop();
   return {cast,W,H,low:LOW_POWER_DEVICE,real:typeof afV310ThornDraw==='function',sp:side.abil[0].sp.id,castTarget:g.castTarget,
    amount:28*af327SpellMul(side.type,0,side)*af332Mods(side).dmg};
  },
  step(full=false){
   const i=g.i++;g.render=full||i<=28||i%11===0;mesh=[];zigs=[];atlas=layer=failCount=0;enemyClock=eventClock=0;af327E.think=af327E.laneThink=1e6;
   Object.assign(af222Fps,{last:0,ema:16,low:0,lvl:0});
   if(i===5&&g.mode==='retarget'){const u=g.event.target;if(u)u.lane=g.cross;}
   if(i===5&&g.mode==='fizzle')for(const u of g.tracked.slice(0,7))u.lane=g.cross;
   if(i===24&&g.mode==='refresh'){g.side.abil[0].cd=0;af327Cast(0,g.lane,.5,g.side);g.mixedEvent=g.side.events.filter(x=>x.sp).at(-1);}
   tick(last+40);stop();
   const ev=x=>x?[x.sp.id,x.side.team,x.lane,x.t0,x.t1,x.done,x.dealt,x.hits,x.fizzled||0,x.target?.uid??null]:null;
   const live=g.render?(af327S.fx||[]).filter(f=>f.kind==='zap'&&f.ev?.sp?.id==='te_thorns'&&elapsed-f.t0>=0&&elapsed-f.t0<f.life).map(f=>[
    f.ev.side.team,f.lane,laneX(f.x0),laneX(f.x1),elapsed-f.t0,f.life,g.edges.findIndex(e=>e[0]===f.ev.side.team&&e[2]===f.x0&&e[3]===f.x1&&e[4]===f.t0),f.ev.sp.ops.find(o=>o.k==='chain').n
   ]):[];
   return {now:elapsed,render:g.render,mesh,layer,atlas,failCount,zigs,atlasResolved:atlasResolved.size,live,casts:[ev(g.event),ev(g.mixedEvent)],hits:g.hits.map(x=>[...x]),edges:g.edges.map(x=>[...x]),
    hp:g.tracked.map(u=>u.hp),status:g.tracked.map(u=>[u.x,u.lane,u.absorb||0,u.immuneUntil||0]),
    cd:[af327S.abil[0].cd,af327E.abil[0].cd],portal:[allySharedHP,enemySharedHP],errors:(window.__arenaForgeTickErrors||0)-g.errors};
  },
  steps(n,all,shot){return Array.from({length:n},(_,i)=>this.step(all||(shot&&i===n-1)));},
  frame(){return ctx.canvas.toDataURL('image/png').split(',')[1];},
  lose(){this.ref=afV310RealSpellSurface;this.ext=this.ref.gl.getExtension('WEBGL_lose_context');if(!this.ext)return false;this.ext.loseContext();return true;},
  gone(){return !!this.ref?.lost();},restore(){this.ext.restoreContext();},restored(){return afV310RealSpellSurface===undefined;},
  copyFail(){g.fault=true;}
 };
})();
`;
(async()=>{
 const src=fs.readFileSync(file,'utf8');assert.equal(src.split(marker).length,2);
 const page=src.replace(marker,probe+marker),server=createServer((req,res)=>{res.setHeader('Content-Type','text/html; charset=utf-8');res.end(page);});
 await new Promise(r=>server.listen(0,'127.0.0.1',r));let b;
 try{
  b=await chromium.launch({executablePath:process.env.B,args:['--no-sandbox','--disable-dev-shm-usage','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
  const p=await b.newPage({viewport:{width:740,height:360}}),errors=[];p.on('pageerror',e=>errors.push(String(e)));
  p.setDefaultTimeout(120000);
  await p.addInitScript(l=>{localStorage.setItem('afpFtueOffV1','1');Object.defineProperty(navigator,'hardwareConcurrency',{value:8});Object.defineProperty(navigator,'deviceMemory',{value:8});if(l)localStorage.setItem('arenaForgeProSettingsV274',JSON.stringify({lowGraphics:true}));},low);
  if(process.env.NOGL==='1')await p.addInitScript(()=>{const real=HTMLCanvasElement.prototype.getContext;HTMLCanvasElement.prototype.getContext=function(type,...r){return /^webgl/.test(type)?null:real.call(this,type,...r);};});
  await p.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
  await p.goto('http://127.0.0.1:'+server.address().port,{waitUntil:'domcontentloaded',timeout:120000});
  await p.waitForFunction(()=>window.afp309BootReady&&window.dotQA);
  const btn=p.locator('button[data-act="guest"]').first();await btn.waitFor({state:'visible'});await btn.click();await btn.waitFor({state:'hidden'});
  await p.evaluate(()=>dotQA.start());await p.waitForFunction(()=>dotQA.ready());


const scenarios=Array.from({length:18},(_,i)=>[i<9?'ally':'enemy',i%3,[1,4,7][Math.floor(i%9/3)],i%2?800:740,'plain']);
scenarios.push(['ally',1,4,740,'preview'],['enemy',2,7,800,'preview'],['ally',0,7,800,'mixed'],['enemy',1,7,740,'dual'],
 ['ally',1,4,800,'range'],['enemy',1,7,740,'empty'],['ally',0,7,740,'fizzle'],['ally',2,1,800,'shield'],
 ['enemy',2,4,800,'immune'],['enemy',1,4,800,'blocked'],['ally',1,4,740,'buried'],
 ['enemy',2,7,740,'refresh'],['ally',2,1,800,'kill'],['ally',1,1,740,'retarget'],['enemy',2,7,800,'single'],
 ['ally',0,4,740,'barrier'],['enemy',1,7,800,'close']);
const rows=[];
for(const [team,lane,lv,width,mode] of scenarios.sort((a,b)=>a[3]-b[3])){
 const key=[team,lane,lv,width,mode].join('-');
 if(process.env.ONLY&&!new RegExp(process.env.ONLY).test(key))continue;
 await p.setViewportSize({width,height:360});await p.waitForFunction(w=>innerWidth===w&&dotQA.layoutWidth()===w,width);
 const pre=await p.evaluate(a=>dotQA.setup(...a),[team,lane,lv,mode]);
 assert.equal(pre.low,low);assert.equal(pre.W,width);assert.equal(pre.cast,!['blocked','empty'].includes(mode));assert.equal(pre.real,changed);
 const shots=record&&mode==='preview'?Array.from({length:22},(_,i)=>i):[];
 const n=process.env.QUICK?28:mode==='refresh'?50:mode==='mixed'?45:34;
 const LOSS=process.env.LOSS==='1',FAIL=process.env.FAIL==='1';
 const ind=[...new Set([n-1,...shots.filter(i=>i<n),...(LOSS?[8,10,11,13]:[]),...(FAIL?[9,10]:[])])].sort((a,b)=>a-b);
 let tr=[],idx=0;
 for(const i of ind){
  tr.push(...await p.evaluate(([n,d,s])=>dotQA.steps(n,d,s),[i+1-idx,LOSS||FAIL||process.env.DENSE==='1',shots.includes(i)]));idx=i+1;
  if(shots.includes(i))fs.writeFileSync(path.join(out,key+'-'+String(i).padStart(3,'0')+'.png'),Buffer.from(await p.evaluate(()=>dotQA.frame()),'base64'));
  if(LOSS&&i===8){assert.ok(await p.evaluate(()=>dotQA.lose()));await p.waitForFunction(()=>dotQA.gone());}
  if(LOSS&&i===10){await p.evaluate(()=>dotQA.restore());await p.waitForFunction(()=>dotQA.restored());}
  if(FAIL&&i===9)await p.evaluate(()=>dotQA.copyFail());
 }
 const last=tr.at(-1),first=tr.find(r=>r.casts[0]?.[5]),hits=first?.hits.filter(x=>x[0]===team)??[],edges=first?.edges.filter(x=>x[0]===team)??[];
 assert.ok(tr.every(r=>!r.errors&&r.layer<=1),key);assert.deepEqual(last.portal,tr[0].portal,key);
 if(pre.cast){
  assert.ok(first,key);const c=first.casts[0],no=mode==='fizzle',max=lv>=7?6:lv>=4?4:3;
  assert.equal(c[8],+no,key);
  const len=no?0:['range','single'].includes(mode)?1:mode==='close'?2:max;
  assert.equal(hits.length,len,key+JSON.stringify({hits,c}));
  assert.equal(new Set(hits.map(h=>h[1])).size,hits.length,key);
  assert.equal(c[7],hits.length,key);
  if(hits.length)assert.equal(hits[0][1],c[9],key);
  if(mode==='retarget')assert.notEqual(c[9],pre.castTarget,key+' live replacement');
  for(const [i,h] of hits.entries()){
   assert.ok(Math.abs(h[2]-pre.amount*.85**i)<1e-7&&h[9]===lane,key);
   if(mode==='immune'||mode==='shield')assert.equal(h[5],0,key);
   if(mode==='shield')assert.ok(h[7]<h[6],key);
   if(mode==='kill')assert.equal(h[4],0,key);
  }
  assert.ok(edges.length===Math.max(0,hits.length-1)||hits.length===max&&edges.length===max,key);
  for(const [i,e] of edges.slice(0,-(edges.length===hits.length?1:0)||edges.length).entries())assert.deepEqual(e.slice(1,4),[lane,hits[i][8],hits[i+1][8]],key+' actual hop source/target');
  if(mode==='refresh'&&!process.env.QUICK)assert.ok(last.hits.length>hits.length,key);
 }else assert.deepEqual(hits,[],key);
 for(const [i,r] of tr.entries())if(r.render){
  const bad=!!process.env.NOGL||LOSS&&i>8&&i<=10||FAIL&&i>9;
  const edges=r.live;
  const n3=edges.filter(e=>{const order=r.edges.slice(0,e[6]).filter(f=>f[0]===e[0]&&f[4]===r.edges[e[6]][4]).length;
   return order<e[7]-1&&Math.abs(e[3]-e[2])>=3&&e[4]-order*.015>=.021;}).length;
  const want=changed&&(!bad||FAIL&&i===10)?Math.min(low?8:12,n3):0;
  assert.equal(r.mesh.length,want,JSON.stringify({key,i,want,mesh:r.mesh,edges,c:r.casts}));
  if((!changed||bad)&&edges.length&&r.atlasResolved<=edges.length)assert.equal(r.zigs.length,edges.length-r.atlasResolved,key+' exact 2D fallback');
  for(const [side,order,a,b,x0,x1,X,Y,dx,dy,phase,N] of r.mesh){
   assert.ok(a!==b&&edges.some(e=>e[0]===side&&e[2]===x0&&e[3]===x1)&&Math.abs(X-(x0+x1)*.5)<.001&&Math.abs(dx-(x1-x0))<.001&&Number.isFinite(Y)&&N===(low?192:400),key);
  }
  if(r.mesh.length&&!bad)assert.equal(r.layer,1,key);
 }
 if(FAIL){const r=tr[10];assert.ok(r.failCount===1&&r.mesh.length&&r.layer===0&&r.zigs.length===r.live.length-r.atlasResolved,JSON.stringify(r));}
 rows.push({key,pre,trace:tr});fs.writeFileSync(path.join(out,'result.json'),JSON.stringify({low,rows}));
 console.log(key,JSON.stringify({hp:last.hp,hits: hits.map(h=>[h[1],h[2],h[5]]),jumps:last.edges.length,mesh:tr.reduce((s,x)=>s+x.mesh.length,0),atlas:tr.reduce((s,x)=>s+x.atlas,0)}));
}
assert.ok(rows.length);assert.deepEqual(errors,[]);
 } finally{if(b)await b.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
