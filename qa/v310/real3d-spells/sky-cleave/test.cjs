'use strict';
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const {createServer}=require('node:http'),{chromium}=require('playwright');
const [file,out]=process.argv.slice(2),low=process.env.LOW==='1',changed=process.env.NEW==='1',record=process.env.MOVIE==='1';
fs.mkdirSync(out,{recursive:true});
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const probe=`
window.dotQA=(()=>{
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};


 let g,mesh,base,layer,atlas,failCount,oldEffects;
 const pack=JSON.parse(document.getElementById('afxAssets').textContent).sheets;
 const tex=k=>{let x=pack[k]?.src;return x?.[0]==='@'?pack[x.slice(1)].src:x;};
 const waveTex=tex('afnew_va_chain'),zoneTex=tex('afnew_ru_wall'),meteorTex=tex('afnew_ru_lava');
 let phases=[],damage=[],phase=null;
 const op0=af334Op, dmg0=af327DealDamage;
 af327DealDamage=function(target,a,o){const prior=target?.hp,real=dmg0(...arguments);if(g&&phase!==null)damage.push([phase,target.uid,a,real,prior,target.hp,target.absorb||0]);return real;};
 af334Op=function(o,c){
  if(o.k!=='hammer'||c.sp?.id!=='va_chain')return op0(...arguments);
  const tick=back=>[back,elapsed,c.team,c.lane,c.ev.t1];
  let v;phase=0;phases.push(tick(0));const n=c.side.events.length;
  try{v=op0(...arguments);}finally{phase=null;}
  for(const sub of c.side.events.slice(n).filter(e=>e.sub)){
   const orig=sub.sub;sub.sub=function(){phase=1;phases.push(tick(1));try{return orig(...arguments);}finally{phase=null;}};
  }
  return v;
 };
 if(typeof afV310ChainDraw==='function'){
  const orig=afV310ChainDraw;
  afV310ChainDraw=function(r,t){
   const yes=orig(r,t);
   if(yes&&g){
    const s=afV310RealSpellSurface,{gl,u}=s,m=afV310ChainMeshes.get(s);
    const xy=[...gl.getUniform(gl.getParameter(gl.CURRENT_PROGRAM),u.Center)];
    mesh.push([r.back,r.now,r.ev.side.team,r.ev.lane,t,r.end,xy,m.metal.count/3,m.trail.count/3]);
   }
   return yes;
  };
 }
 const image=ctx.drawImage,box=ctx.fillRect,linear=ctx.createLinearGradient,drawGame=draw;
 ctx.drawImage=function(...a){
  if(g&&a[0]===afV310RealSpellSurface?.canvas){
   if(g.fault){failCount++;throw Error('injected composite failure');}
   layer++;
  }else if(g&&a[0]?.src===waveTex)atlas.push([a[1],...a.slice(-4)]);
  else if(g&&a[0]?.src===zoneTex)oldEffects[0]++;
  else if(g&&a[0]?.src===meteorTex)oldEffects[1]++;
  return image.apply(this,a);
 };
 ctx.createLinearGradient=function(...a){
  const grad=linear.apply(this,a);
  if(g&&a[1]===0&&a[3]===0&&Math.abs(a[0]-a[2])>10)g.preGrad=grad;
  return grad;
 };
 ctx.fillRect=function(...a){if(g&&this.fillStyle===g.preGrad&&Math.abs(a[2]-a[3]*1.4)<1e-7)base++;return box.apply(this,a);};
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
   const make=(t,id)=>af332MakeSide(t,id==='va_chain'?'valen':'ruul',12,t==='enemy'?{abil:2,lv:12}:null,[id],{[id]:lv});
   const side=make(team,mode==='other'?'ru_wall':'va_chain'),other=make(foe,mode==='mixed'?'ru_lava':'va_chain');
   af327S=team==='ally'?side:other;af327E=team==='enemy'?side:other;af327E.think=af327E.laneThink=1e6;af327E.fx=af327S.fx;af332B={ally:null,enemy:null};
   const at=d=>team==='ally'?d:1-d;
   const main=unit(1,foe,lane,at(.58),601),near=unit(2,foe,lane,at(.76),648),rim=unit(3,foe,lane,at(.39),477),
    far=unit(4,foe,lane,at(.20),700),cross=unit(5,foe,(lane+2)%3,at(.48),700),friend=unit(6,team,lane,at(.13),700),
    second=unit(7,team,(lane+1)%3,at(.90),700),secondFar=unit(8,team,(lane+1)%3,at(.54),700);
   main.maxHp=900;rim.maxHp=900;
   if(mode==='immune')main.immuneUntil=25;
   if(mode==='shield'){main.absorb=500;main.absorbUntil=25;}
   if(mode==='kill')main.hp=2;
   // Wait gate is checked by the real cast path.
   const tracked=[main,near,rim,far,cross,friend,second,secondFar];
   const extras=Array.from({length:5},(_,i)=>unit(10+i,foe,lane,at(.31+i*.11),700));tracked.push(...extras);
   units=mode==='empty'?[cross,friend]:tracked.slice(0,mode==='cap'?13:['mixed','reshuffle','dual'].includes(mode)?8:6);
   if(mode==='barrier'){near.isBarrier=1;near.barrierKind='stone';}
   side.abil[0].cd=other.abil[0].cd=0;if(mode==='blocked')side.abil[0].cd=3;
   const errors=window.__arenaForgeTickErrors||0,at1=.50;
   if(mode==='mixed'){const ok=af327Cast(0,(lane+1)%3,at(.90),other);if(!ok)throw Error('meteor cast failed');}
   if(mode==='dual')af327Cast(0,(lane+1)%3,.5,other);
   const cast=af327Cast(0,lane,at1,side),event=side.events.filter(x=>x.sp).at(-1);
   g={team,lane,mode,side,other,tracked,errors,i:0,render:true,event,mixedEvent:other.events.find(x=>x.sp)};
   phases=[];damage=[];mesh=[];base=layer=failCount=0;atlas=[];oldEffects=[0,0];draw(.016);last=performance.now();lastPresentedFrame=last;stop();
   return {cast,W,H,low:LOW_POWER_DEVICE,real:typeof afV310ChainDraw==='function',m:af327SpellMul(side.type,0,side)*af332Mods(side).dmg,sp:side.abil[0].sp.id};
  },
  step(full=false){
   const i=g.i++;g.render=full||i<=28||i%19===0;
   mesh=[];base=layer=failCount=0;atlas=[];oldEffects=[0,0];enemyClock=eventClock=0;af327E.think=af327E.laneThink=1e6;
   Object.assign(af222Fps,{last:0,ema:16,low:0,lvl:0});
   if(i===15&&g.mode==='reshuffle'){
    // Isolated fixture acts between native outbound and native return.
    g.tracked[1].lane=(g.lane+1)%3;
    const spawned=unit(99,g.tracked[0].team,g.lane,.51,580);
    units.push(spawned);g.tracked.push(spawned);
   }
   tick(last+40);stop();
   const ev=x=>x?[x.sp.id,x.side.team,x.x,x.sp.r,x.lane,x.t0,x.t1,x.done,x.dealt,x.hits,x.fizzled||0]:null;
   const dots=g.tracked.map(u=>Object.entries(u.dots).map(([k,v])=>[k,{...v}]));
   return {now:elapsed,render:g.render,mesh,base,layer,atlas,oldEffects,failCount,dots,phases:[...phases],damage:[...damage],casts:[ev(g.event),ev(g.mixedEvent)], hp:g.tracked.map(u=>u.hp),
    absorb:g.tracked.map(u=>u.absorb||0),pos:g.tracked.map(u=>[u.x,u.lane,u.hitFlash||0,u.stunUntil||0,u.slowUntil||0]),
    cd:[af327S.abil[0].cd,af327E.abil[0].cd],events:[af327S.events.length,af327E.events.length],portal:[allySharedHP,enemySharedHP],errors:(window.__arenaForgeTickErrors||0)-g.errors};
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


const cases=Array.from({length:18},(_,i)=>[i<9?'ally':'enemy',i%3,[1,4,7][Math.floor(i%9/3)],i%2?800:740,'plain']);
cases.push(['ally',1,7,740,'preview'],['enemy',2,7,800,'preview'],['ally',0,7,740,'other'],['enemy',1,7,800,'cap'],
 ['enemy',0,7,740,'empty'],['enemy',2,4,800,'shield'],['ally',0,7,740,'kill'],['ally',0,7,800,'blocked'],['enemy',2,7,740,'blocked'],
 ['ally',1,7,740,'mixed'],['enemy',1,7,800,'immune'],['ally',2,7,740,'reshuffle'],['enemy',2,7,800,'dual'],['ally',2,4,740,'barrier']);
cases.sort((a,b)=>a[3]-b[3]);const rows=[];
for(const [team,lane,lv,width,mode] of cases){
 const key=[team,lane,lv,width,mode].join('-');
 if(process.env.ONLY&&!new RegExp(process.env.ONLY).test(key))continue;
 await p.setViewportSize({width,height:360});await p.waitForFunction(w=>innerWidth===w&&dotQA.layoutWidth()===w,width);
 const pre=await p.evaluate(a=>dotQA.setup(...a),[team,lane,lv,mode]);
 assert.equal(pre.low,low);assert.equal(pre.W,width);assert.equal(pre.cast,mode!=='blocked');assert.equal(pre.real,changed);
 const shots=record&&mode==='preview'?Array.from({length:39},(_,i)=>i):[];
 const n=process.env.QUICK?39:57,LOSS=process.env.LOSS==='1',FAIL=process.env.FAIL==='1',failureFrame=process.env.FAIL_OUT==='1'?4:13;
 const indices=[...new Set([n-1,...shots.filter(i=>i<n),...(LOSS?[12,14,26]:[]),...(FAIL?[failureFrame-1,failureFrame]:[])])].sort((a,b)=>a-b);
 let tr=[],idx=0;
 for(const i of indices){
  tr.push(...await p.evaluate(([n,d,s])=>dotQA.steps(n,d,s),[i+1-idx,LOSS||FAIL||process.env.DENSE==='1',shots.includes(i)]));idx=i+1;
  if(shots.includes(i))fs.writeFileSync(path.join(out,key+'-'+String(i).padStart(3,'0')+'.png'),Buffer.from(await p.evaluate(()=>dotQA.frame()),'base64'));
  if(LOSS&&i===12){assert.ok(await p.evaluate(()=>dotQA.lose()));await p.waitForFunction(()=>dotQA.gone());}
  if(LOSS&&i===14){await p.evaluate(()=>dotQA.restore());await p.waitForFunction(()=>dotQA.restored());}
  if(FAIL&&i===failureFrame-1)await p.evaluate(()=>dotQA.copyFail());
 }
 const last=tr.at(-1),e=last.casts[0],routes=last.phases.filter(x=>x[2]===team);
 assert.ok(tr.every(r=>!r.errors&&r.layer<=1),key);
 assert.deepEqual(last.portal,tr[0].portal,key+' portal totals');
 if(['blocked','other'].includes(mode))assert.equal(routes.length,0,key);
 else{
  assert.deepEqual(routes.map(x=>x[0]),lv>=7?[0,1]:[0],key);
  assert.ok(Math.abs(routes[0][1]-e[6])<=.041,key+' outbound');
  if(lv>=7)assert.ok(Math.abs(routes[1][1]-e[6]-.6)<=.081,key+' return');
  const first=tr.find(t=>t.phases.some(x=>x[2]===team));
  const dmg=last.damage.filter(x=>x[1]===1);
  if(mode==='empty')assert.equal(last.damage.length,0,key+' empty lane still cast');
  else if(mode==='kill'){assert.ok(dmg.length===1&&last.hp[0]===0,key);}
  else if(mode==='immune'){assert.ok(dmg.every(a=>a[3]===0));assert.equal(last.hp[0],601);}
  else if(mode==='shield'){assert.equal(last.hp[0],601);assert.ok(last.absorb[0]<500);}
  else{
   assert.ok(dmg.length===(lv>=7?2:1)&&Math.abs(dmg[0][2]-30*pre.m)<1e-7,key+' raw first hit');
   if(lv>=7)assert.ok(Math.abs(dmg[1][2]-18*pre.m)<1e-7,key+' raw return hit');
   assert.equal(first.pos[0][3]>first.now,lv>=4,key+' stun');
  }
  if(mode==='barrier')assert.ok(last.damage.some(x=>x[1]===2&&x[3]>0),key+' actual barrier');
  if(mode==='reshuffle'){
   assert.ok(last.damage.some(x=>x[0]===0&&x[1]===2)&&!last.damage.some(x=>x[0]===1&&x[1]===2),key+' moved out');
   assert.ok(last.damage.some(x=>x[0]===1&&x[1]===99),key+' new target on real return');
  }
  assert.ok(last.hp[4]===700&&last.hp[5]===700,key+' other lane and allies');
 }
 for(const [i,t] of tr.entries())if(t.render){
  const go=t.casts.filter(e=>e?.[0]==='va_chain'&&t.now-e[5]>=.04&&t.now<e[6]).length;
  const back=lv>=7?t.phases.filter(a=>a[0]===0&&t.now>=a[1]&&t.now<a[4]+.6).length:0;
  const expected=go+back;
  const gate=changed&&!process.env.NOGL&&!(LOSS&&i>12&&i<=14)&&!(FAIL&&i>failureFrame);
  assert.equal(t.mesh.length,gate?expected:0,JSON.stringify({key,i,now:t.now,expected,mesh:t.mesh,phases:t.phases}));
  if(t.mesh.length&&!FAIL)assert.equal(t.layer,1,key);
  for(const [back,at,team,lane,clock,end,xy,N,T] of t.mesh){
   const a=clock-at,life=end-at,q=Math.min(1,a/life),p=q*(1.03-.03*q),d=(team==='ally'?1:-1)*(back?-1:1);
   const x=d===1?.035+.93*p:.965-.93*p;
   assert.ok(Math.abs(xy[0]-(.08+.84*x)*width)<.001&&Number.isFinite(xy[1])&&N>=200&&T>=70&&lane>=0&&lane<3,key+' true geometry');
  }
 }
 if(FAIL){const f=tr[failureFrame];assert.ok(f.failCount===1&&f.mesh.length>0&&f.layer===0&&f.atlas.length>0,JSON.stringify(f));}
 rows.push({key,pre,trace:tr});fs.writeFileSync(path.join(out,'result.json'),JSON.stringify({low,rows}));
 console.log(key,JSON.stringify({hp:last.hp,event:e,phases:last.phases,damage:last.damage,mesh:tr.reduce((s,x)=>s+x.mesh.length,0),atlas:tr.reduce((s,x)=>s+x.atlas.length,0),pre2d:tr.reduce((s,x)=>s+x.base,0)}));
}
assert.ok(rows.length);assert.deepEqual(errors,[]);
 } finally{if(b)await b.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
