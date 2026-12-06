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
 const waveTex=tex('afnew_ru_wave'),zoneTex=tex('afnew_ru_wall'),meteorTex=tex('afnew_ru_lava');
 if(typeof afV310SurgeDraw==='function'){
  const orig=afV310SurgeDraw;
  afV310SurgeDraw=function(f,n){
   const yes=orig(f,n);
   if(yes&&g){
    const layer=afV310RealSpellSurface,{gl,u}=layer,m=afV310SurgeMeshes.get(layer),e=f.ev,side=e.side.team,dir=side==='ally'?1:-1;
    const q=Math.min(1,(n-e.t1)/.408),pre=n<e.t1,at=e.x+dir*e.sp.r*(pre?.024*Math.max(0,Math.min(1,(n-f.t0)/(e.t1-f.t0))):Math.max(.025,1-(1-q)**1.4));
    const actual=gl.getUniform(gl.getParameter(gl.CURRENT_PROGRAM),u.Center);
    mesh.push([side,e.lane,e.x,e.sp.r,pre,e.done,n-e.t1,at,m.lava.count,m.edge.count,m.grit.count,actual[0],actual[1],laneY(e.lane,laneX(at))]);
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
   const make=(t,id)=>af332MakeSide(t,'ruul',12,t==='enemy'?{abil:2,lv:12}:null,[id],{[id]:lv});
   const side=make(team,mode==='other'?'ru_wall':'ru_wave'),other=make(foe,mode==='mixed'?'ru_lava':'ru_wave');
   af327S=team==='ally'?side:other;af327E=team==='enemy'?side:other;af327E.think=af327E.laneThink=1e6;af327E.fx=af327S.fx;af332B={ally:null,enemy:null};
   const at=d=>team==='ally'?d:1-d;
   const main=unit(1,foe,lane,at(.10),700),near=unit(2,foe,lane,at(.276),700),rim=unit(3,foe,lane,at(.336),700),
    far=unit(4,foe,lane,at(.391),700),cross=unit(5,foe,(lane+2)%3,at(.19),700),friend=unit(6,team,lane,at(.15),700),
    second=unit(7,team,(lane+1)%3,at(.90),700),secondFar=unit(8,team,(lane+1)%3,at(.54),700);
   if(mode==='immune')main.immuneUntil=25;
   if(mode==='shield'){main.absorb=500;main.absorbUntil=25;}
   if(mode==='lethal')main.hp=2;
   if(mode==='blocked')af327Own(side)[lane]=0;
   const tracked=[main,near,rim,far,cross,friend,second,secondFar];
   units=mode==='empty'?[far,cross,friend]:tracked.slice(0,mode==='double'||mode==='mixed'?8:6);
   side.abil[0].cd=other.abil[0].cd=0;
   const errors=window.__arenaForgeTickErrors||0,at1=.50;
   if(mode==='mixed'){const ok=af327Cast(0,(lane+1)%3,at(.90),other);if(!ok)throw Error('meteor cast failed');}
   const cast=af327Cast(0,lane,at1,side),event=side.events.filter(x=>x.sp).at(-1);
   g={team,lane,mode,side,other,tracked,errors,i:0,render:true,event,mixedEvent:other.events.find(x=>x.sp)};
   mesh=[];base=layer=failCount=0;atlas=[];oldEffects=[0,0];draw(.016);last=performance.now();lastPresentedFrame=last;stop();
   return {cast,W,H,low:LOW_POWER_DEVICE,real:typeof afV310SurgeDraw==='function',m:af327SpellMul(side.type,0,side)*af332Mods(side).dmg,sp:side.abil[0].sp.id};
  },
  step(full=false){
   const i=g.i++;g.render=full||i<=28||i%19===0;
   mesh=[];base=layer=failCount=0;atlas=[];oldEffects=[0,0];enemyClock=eventClock=0;af327E.think=af327E.laneThink=1e6;
   Object.assign(af222Fps,{last:0,ema:16,low:0,lvl:0});
   if(g.mode==='double'&&i===2)g.mixedEvent=af327Cast(0,(g.lane+1)%3,.5,g.other)&&g.other.events.find(x=>x.sp);
   tick(last+40);stop();
   const ev=x=>x?[x.sp.id,x.side.team,x.x,x.sp.r,x.lane,x.t0,x.t1,x.done,x.dealt,x.hits,x.fizzled||0]:null;
   const dots=g.tracked.map(u=>Object.entries(u.dots).map(([k,v])=>[k,{...v}]));
   return {now:elapsed,render:g.render,mesh,base,layer,atlas,oldEffects,failCount,dots,casts:[ev(g.event),ev(g.mixedEvent)], hp:g.tracked.map(u=>u.hp),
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
cases.push(['ally',1,7,740,'preview'],['enemy',2,7,800,'preview'],['ally',0,7,740,'other'],['enemy',1,4,800,'double'],
 ['enemy',0,7,740,'empty'],['enemy',2,4,800,'shield'],['ally',0,4,740,'lethal'],['ally',0,7,800,'blocked'],['enemy',2,7,740,'blocked'],
 ['ally',1,7,740,'mixed'],['enemy',1,7,800,'immune']);
cases.sort((a,b)=>a[3]-b[3]);const rows=[];
for(const [team,lane,lv,width,mode] of cases){
 const key=[team,lane,lv,width,mode].join('-');
 if(process.env.ONLY&&!new RegExp(process.env.ONLY).test(key))continue;
 await p.setViewportSize({width,height:360});await p.waitForFunction(w=>innerWidth===w&&dotQA.layoutWidth()===w,width);
 const pre=await p.evaluate(a=>dotQA.setup(...a),[team,lane,lv,mode]);
 assert.equal(pre.low,low);assert.equal(pre.W,width);assert.equal(pre.cast,mode!=='blocked');assert.equal(pre.real,changed);
 const shots=record&&mode==='preview'?[0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,24,27,31,40,49,61]:[];
 const n=process.env.QUICK?46:121,LOSS=process.env.LOSS==='1',FAIL=process.env.FAIL==='1';
 const indices=[...new Set([n-1,...shots.filter(i=>i<n),...(LOSS?[2,4,9]:[]),...(FAIL?[2,3]:[])])].sort((a,b)=>a-b);
 let tr=[],idx=0;
 for(const i of indices){
  tr.push(...await p.evaluate(([n,d,s])=>dotQA.steps(n,d,s),[i+1-idx,LOSS||FAIL||process.env.DENSE==='1',shots.includes(i)]));idx=i+1;
  if(shots.includes(i))fs.writeFileSync(path.join(out,key+'-'+String(i).padStart(3,'0')+'.png'),Buffer.from(await p.evaluate(()=>dotQA.frame()),'base64'));
  if(LOSS&&i===2){assert.ok(await p.evaluate(()=>dotQA.lose()));await p.waitForFunction(()=>dotQA.gone());}
  if(LOSS&&i===4){await p.evaluate(()=>dotQA.restore());await p.waitForFunction(()=>dotQA.restored());}
  if(FAIL&&i===2)await p.evaluate(()=>dotQA.copyFail());
 }
 const last=tr.at(-1),e=last.casts[0],r=lv===1?.28:.38;
 assert.ok(tr.every(r=>!r.errors&&r.layer<=1),key);
 assert.deepEqual(last.portal,tr[0].portal,key+' portal totals');
 if(mode==='blocked')assert.ok(!e&&tr.every(t=>!t.mesh.length&&!t.atlas.length&&t.hp.every(p=>p===700)),key);
 else if(mode==='other')assert.ok(e[0]==='ru_wall'&&tr.some(t=>t.oldEffects[0]>0)&&tr.every(t=>!t.mesh.length&&!t.atlas.length),key);
 else{
  assert.equal(e[2],team==='ally'?0:1,key);assert.equal(e[3],r,key);assert.equal(e[7],1,key+' native resolved');
  const resolved=tr.find(t=>t.casts[0][7]);assert.ok(resolved,key);
  assert.ok(tr.some(t=>t.atlas.length),key+' legacy accepted impact');
  assert.ok(last.hp.slice(3,6).every(v=>v===700),key+' outside/friend/other lane');
  const dmg=Math.round(30*pre.m);
  if(!['empty','immune','shield','lethal'].includes(mode))assert.equal(resolved.hp[0],700-dmg,key+' base hit damage');
  assert.equal(resolved.hp[1],mode==='empty'?700:700-dmg,key);
  assert.equal(resolved.hp[2],mode!=='empty'&&lv>1?700-dmg:700,key+' level radius');
  if(!['empty','lethal'].includes(mode)){
   const b=resolved.dots[1][0][1];
   assert.ok(Math.abs(b.dps-(lv>=7?9:5)*pre.m)<1e-8&&Math.abs(b.until-resolved.now-(lv>=7?4:3))<1e-8,key+' burn rate/duration');
   assert.ok(last.hp[1]<resolved.hp[1],key+' burn applied');
  }
  if(mode==='shield')assert.equal(last.hp[0],700,key+' absorb');
  if(mode==='immune')assert.equal(last.hp[0],700,key+' immune');
  if(mode==='lethal')assert.equal(last.hp[0],0,key+' lethal');
  if(mode==='double')assert.ok(last.hp[6]<700&&last.hp[7]===700,key+' mirrored second cast');
 }
 for(const [i,t] of tr.entries())if(t.render){
  const waves=t.casts.filter(x=>x&&x[0]==='ru_wave'&&t.now<x[6]+.52).length;
  const expect=changed&&!process.env.NOGL&&!(LOSS&&i>2&&i<=4)&&!(FAIL&&i>3)?waves:0;
  assert.equal(t.mesh.length,expect,JSON.stringify({key,i,now:t.now,expect,mesh:t.mesh}));
  if(t.mesh.length&&!FAIL)assert.equal(t.layer,1,key);
  for(const [tm,lane,start,r,charge,done,age,at,l,e,g,X,Y,ground] of t.mesh)assert.ok(Math.abs(X-(.08+.84*at)*width)<.001&&Math.abs(Y-ground)<.001&&(tm==='ally'?at>=0&&at<=r:at<=1&&at>=1-r)&&lane>=0&&lane<3&&l>220&&e>=75&&g>=108&&(charge?age<0:done&&age>=0),key+' true 3D bounded');
 }
 if(FAIL){const f=tr[3];assert.ok(f.base>=1&&f.failCount===1&&f.mesh.length===1&&f.layer===0,JSON.stringify(f));}
 rows.push({key,pre,trace:tr});fs.writeFileSync(path.join(out,'result.json'),JSON.stringify({low,rows}));
 console.log(key,JSON.stringify({hp:last.hp,event:e,mesh:tr.reduce((s,x)=>s+x.mesh.length,0),atlas:tr.reduce((s,x)=>s+x.atlas.length,0),pre2d:tr.reduce((s,x)=>s+x.base,0)}));
}
assert.ok(rows.length);assert.deepEqual(errors,[]);
 } finally{if(b)await b.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
