'use strict';
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const {createServer}=require('node:http'),{chromium}=require('playwright');
const [file,out]=process.argv.slice(2),low=process.env.LOW==='1',changed=process.env.NEW==='1',record=process.env.MOVIE==='1';
fs.mkdirSync(out,{recursive:true});
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const probe=`
window.dotQA=(()=>{
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};


 let g,mesh,layer,atlas,failCount;
 const pack=JSON.parse(document.getElementById('afxAssets').textContent).sheets;
 const pic=pack.afnew_te_fury?.src,tex=pic?.[0]==='@'?pack[pic.slice(1)]?.src:pic;
 const image=ctx.drawImage,drawGame=draw,resolve=af327Resolve;
 const snap=u=>[u.uid,u.x,u.lane,u.hp,u.slowUntil||0,u.absorb||0];
 const pulse=AFX.pulse;
 AFX.pulse=function(ev){
  if(g&&ev.sp?.id==='te_fury')g.acts.push({team:ev.side.team,now:elapsed,lane:ev.lane,hits:ev.hits,dealt:ev.dealt,after:g.tracked.map(snap)});
  return pulse.apply(this,arguments);
 };
 if(typeof afV310PullDraw==='function'){
  const orig=afV310PullDraw;
  afV310PullDraw=function(e,t){
   const before=afV310PullCount;orig(e,t);if(!g||afV310PullCount===before)return;
   const s=afV310RealSpellSurface,{gl,u}=s,m=afV310PullMeshes.get(s),r=afV310PullReceipts.get(e);
   mesh.push([e.side.team,afV310PullCount-before,r.born,r.paths.map(x=>({...x})),
    ...gl.getUniform(gl.getParameter(gl.CURRENT_PROGRAM),u.Center),...gl.getUniform(gl.getParameter(gl.CURRENT_PROGRAM),u.PullArc),m.count/3]);
  };
 }
 if(typeof afV310QuakeMesh==='function'){
  const original=afV310QuakeMesh,seen=new WeakSet();
  afV310QuakeMesh=function(s){
   const m=original(s),{gl,u}=s;
   if(!seen.has(m)){seen.add(m);const draw=gl.drawArrays;
    gl.drawArrays=function(...argv){
     if(g&&gl.getParameter(gl.ARRAY_BUFFER_BINDING)===m.buffer){
      const p=gl.getParameter(gl.CURRENT_PROGRAM),xy=gl.getUniform(p,u.Center),q=gl.getUniform(p,u.Quake);
      mesh.push([argv[2]/3,...xy,...q,laneY(g.lane,xy[0])-3]);
     }
     return draw.apply(this,argv);
    };
   }
   return m;
  };
 }
 ctx.drawImage=function(...a){
  if(g&&a[0]===afV310RealSpellSurface?.canvas){if(g.fault){failCount++;throw Error('injected copy failure');}layer++;}
  else if(g&&tex&&a[0]?.src===tex)atlas++;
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
   const side=make(team,'te_fury',lv,'terrin'),other=make(foe,mode==='mixed'?'va_cyclone':'te_fury',7,mode==='mixed'?'valen':'terrin');
   af327S=team==='ally'?side:other;af327E=team==='enemy'?side:other;af327E.think=af327E.laneThink=1e6;af327E.fx=af327S.fx;af332B={ally:null,enemy:null};
   const at=d=>team==='ally'?d:1-d,cross=(lane+1)%3;
   const troop=[.36,.63,.5,.33,.305,.703,.23].map((x,i)=>unit(i+1,foe,lane,at(x),700));
   const outside=unit(21,foe,cross,at(.45),617),friends=[unit(22,team,lane,at(.38),660),unit(23,team,lane,at(.59),630)];
   const tracked=[...troop,outside,...friends];units=tracked.slice();
   if(mode==='shield')for(const u of troop){u.absorb=300;u.absorbUntil=25;}
   if(mode==='immune')for(const u of troop)u.immuneUntil=20;
   if(mode==='kill')for(const u of troop)u.hp=4;
   if(mode==='barrier'){troop[0].isBarrier=1;troop[0].barrierKind='stone';}
   if(mode==='buried')troop[0]._afp179Buried=1;
   if(mode==='center')units=[troop[2],outside,...friends];
   if(mode==='empty')units=[outside,...friends];
   if(mode==='dead')troop[0].hp=0;
   if(mode==='cap')for(let j=0;j<7;j++){const u=unit(30+j,foe,lane,.325+j*.044,640);tracked.push(u);units.push(u);}
   side.abil[0].cd=other.abil[0].cd=0;if(mode==='blocked')side.abil[0].cd=7;
   if(mode==='mixed'||mode==='dual')af327Cast(0,lane,.5,other);
   const errors=window.__arenaForgeTickErrors||0,cx=mode==='clamp'?1.3:.5;
   const cast=af327Cast(0,lane,cx,side),event=side.events.filter(x=>x.sp).at(-1);
   g={cross,foe,team,lane,mode,side,other,tracked,errors,i:0,render:true,event,acts:[]};
   mesh=[];layer=atlas=failCount=0;draw(.016);last=performance.now();lastPresentedFrame=last;stop();
   return {cast,W,H,low:LOW_POWER_DEVICE,real:typeof afV310QuakeDraw==='function',sp:side.abil[0].sp.id,
    amount:18*af327SpellMul(side.type,0,side)*af332Mods(side).dmg};
  },
  step(full=false){
   const i=g.i++;g.render=full||(i<=56&&i%3===0)||i===59;mesh=[];atlas=layer=failCount=0;enemyClock=eventClock=0;af327E.think=af327E.laneThink=1e6;
   Object.assign(af222Fps,{last:0,ema:16,low:0,lvl:0});
   if(i===6&&g.mode==='shift')g.tracked[0].lane=g.cross;
   if(i===30&&g.mode==='refresh'){g.side.abil[0].cd=0;af327Cast(0,g.lane,.55,g.side);}
   tick(last+40);stop();
   const ev=x=>x?[x.sp.id,x.side.team,x.lane,x.t0,x.t1,x.done,x.dealt,x.hits,x.fizzled||0]:null;
   return {now:elapsed,render:g.render,mesh,layer,atlas,failCount,cast:ev(g.event),acts:g.acts.map(x=>({...x})),
    hp:g.tracked.map(u=>u.hp),status:g.tracked.map(u=>[u.x,u.lane,u.absorb||0,u.immuneUntil||0,u.slowUntil||0]),
    cd:[af327S.abil[0].cd,af327E.abil[0].cd],portal:[allySharedHP,enemySharedHP],errors:(window.__arenaForgeTickErrors||0)-g.errors};
  },
  steps(n,all,shot){return Array.from({length:n},(_,i)=>this.step(all||(shot&&i===n-1)));},
  frame(){return ctx.canvas.toDataURL('image/jpeg',.84).split(',')[1];},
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
  await p.goto('http://127.0.0.1:'+server.address().port,{waitUntil:'domcontentloaded',timeout:180000});
  await p.waitForFunction(()=>window.afp309BootReady&&window.dotQA);
  const btn=p.locator('button[data-act="guest"]').first();await btn.waitFor({state:'visible'});await btn.click();await btn.waitFor({state:'hidden'});
  await p.evaluate(()=>dotQA.start());await p.waitForFunction(()=>dotQA.ready());




let currentWidth=740;const results=[],scenarios=Array.from({length:18},(_,i)=>[i<9?'ally':'enemy',i%3,[1,4,7][Math.floor(i%9/3)],i%2?800:740,'plain']);
scenarios.push(['ally',1,1,740,'preview'],['enemy',2,7,800,'preview'],['enemy',2,7,800,'empty'],['enemy',0,4,800,'shield'],['ally',1,7,740,'shift'],['ally',1,4,740,'immune'],['enemy',1,4,800,'blocked'],['ally',2,7,800,'kill'],['enemy',1,7,740,'dual'],['ally',0,7,800,'mixed'],['enemy',0,7,800,'barrier'],['ally',1,7,800,'dead']);
for(const [side,lane,level,width,mode] of scenarios.sort((a,b)=>a[3]-b[3])){
 const key=[side,lane,level,width,mode].join('-');
 if(process.env.ONLY&&!new RegExp(process.env.ONLY).test(key))continue;
 if(currentWidth!==width){await p.setViewportSize({width,height:360});await p.waitForFunction(w=>innerWidth===w&&dotQA.layoutWidth()===w,width);currentWidth=width;}
 const pre=await p.evaluate(a=>dotQA.setup(...a),[side,lane,level,mode]);
 assert.equal(pre.cast,mode!=='blocked');assert.equal(pre.low,low);assert.equal(pre.real,changed);
 const doMovie=record&&mode==='preview'&&(low?side==='enemy':side==='ally'),n=60;
 const shots=doMovie?Array.from({length:52},(_,i)=>i):[];
 const t=[],idxs=[...new Set([n-1,...shots,...(process.env.LOSS?[12,15,17]:[]),...(process.env.FAIL?[12,13]:[])])].sort((a,b)=>a-b);
 let j=0;
 for(const i of idxs){
  t.push(...await p.evaluate(([d,b,z])=>dotQA.steps(d,b,z),[i+1-j,!!process.env.LOSS||!!process.env.FAIL||process.env.DENSE==='1',shots.includes(i)]));j=i+1;
  if(doMovie&&shots.includes(i))fs.writeFileSync(path.join(out,key+'-'+String(i).padStart(3,'0')+'.jpg'),Buffer.from(await p.evaluate(()=>dotQA.frame()),'base64'));
  if(process.env.LOSS&&i===12){assert.ok(await p.evaluate(()=>dotQA.lose()));await p.waitForFunction(()=>dotQA.gone());}
  if(process.env.LOSS&&i===15){await p.evaluate(()=>dotQA.restore());await p.waitForFunction(()=>dotQA.restored());}
  if(process.env.FAIL&&i===12)await p.evaluate(()=>dotQA.copyFail());
 }
 const end=t.at(-1),a=end.acts.filter(z=>z.team===side),norm=low?96:152;
 assert.equal(a.length,mode==='blocked'?0:level>=7?4:3,key);
 assert.ok(a.every((e,i)=>e.lane===lane&&e.hits===i+1));
 assert.ok(a.slice(1).every((e,i)=>Math.abs(e.now-a[i].now-.5)<.081));assert.deepEqual(end.portal,t[0].portal);
 assert.equal(end.hp[7],617);if(mode==='dual'){assert.equal(end.hp[8],552);assert.equal(end.hp[9],522);}else{assert.equal(end.hp[8],660);assert.equal(end.hp[9],630);}
 if(mode==='empty'||mode==='shield')assert.ok(a.every(e=>e.dealt===0));
 assert.ok(t.every(r=>!r.errors&&r.layer<=1));
 const nmax=low?3:5,texture=t.reduce((sum,r)=>sum+r.atlas,0);
 let draws=0;
 for(const [i,r] of t.entries()){
  const {mesh}=r;draws+=mesh.length;
  if(!changed||process.env.NOGL||process.env.LOSS&&i>12&&i<=15||mode==='blocked')assert.equal(mesh.length,0,key);
  assert.ok(mesh.length<=2*nmax);
  for(const [num,x,y,rise,t,team] of mesh){
   assert.equal(num,norm,key);assert.ok(Number.isFinite(y)&&rise>=0&&rise<=1&&t>=0&&t<1,key);
   const i=Math.round((((x/width-.08)/.84)*nmax)-.5);
   assert.ok(i>=0&&i<nmax&&Math.abs(x-width*(.08+.84*(i+.5)/nmax))<.01,key);
   const mid=(i+.5)/nmax;
   assert.ok(r.acts.some(p=>p.team===(team===1?'ally':'enemy')&&Math.abs((r.now-p.now-Math.abs(mid-.5)*.14)/.42-t)<.001),key+' pulse not fabricated');
  }
 }
 if(changed&&pre.cast&&!process.env.NOGL)assert.ok(draws>0,key);
 if(process.env.FAIL){assert.ok(t[13].failCount===1&&t[13].layer===0&&t[13].mesh.length>0,key);}
 results.push({key,pre,trace:t});
 fs.writeFileSync(path.join(out,'result.json'),JSON.stringify({low,rows:results}));
 console.log(key,JSON.stringify({pulses:a.map(e=>[e.now,e.hits,e.dealt]),hp:end.hp,atlas:texture,draws}));
}
assert.ok(results.length);assert.deepEqual(errors,[]);
 } finally{if(b)await b.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
