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
 const pic=pack.afnew_no_seal?.src,tex=pic?.[0]==='@'?pack[pic.slice(1)]?.src:pic;
 const image=ctx.drawImage,drawGame=draw,resolve=af327Resolve;
 const snap=u=>[u.uid,u.x,u.lane,u.hp,u.frozenUntil||0,u.vulnUntil||0,u.vuln||0,u.stunUntil||0,!!u.isBarrier];
 af327Resolve=function(ev){
  if(!g||ev.sp?.id!=='no_seal')return resolve(ev);
  const before=g.tracked.map(snap),v=resolve(ev);
  g.acts.push({team:ev.side.team,now:elapsed,lane:ev.lane,target:ev.target?.uid??null,fizzle:!!ev.fizzled,before,after:g.tracked.map(snap)});
  return v;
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
   const side=make(team,'no_seal',lv,'noella'),other=make(foe,mode==='mixed'?'va_cyclone':'no_seal',7,mode==='mixed'?'valen':'noella');
   af327S=team==='ally'?side:other;af327E=team==='enemy'?side:other;af327E.think=af327E.laneThink=1e6;af327E.fx=af327S.fx;af332B={ally:null,enemy:null};
   const at=d=>team==='ally'?d:1-d,cross=(lane+1)%3;
   const troop=[.36,.63,.5,.33,.305,.703,.23].map((x,i)=>unit(i+1,foe,lane,at(x),700));troop[1].maxHp=930;troop[2].maxHp=810;
   const outside=unit(21,foe,cross,at(.45),617),friends=[unit(22,team,lane,at(.38),660),unit(23,team,lane,at(.59),630)];
   const tracked=[...troop,outside,...friends];units=tracked.slice();
   if(mode==='shield')for(const u of troop){u.absorb=300;u.absorbUntil=25;}
   if(mode==='immune')for(const u of troop)u.immuneUntil=20;
   if(mode==='kill')for(const u of troop)u.hp=4;
   if(mode==='barrier'){troop[0].isBarrier=1;troop[0].barrierKind='stone';}
   if(mode==='buried')troop[0]._afp179Buried=1;
   if(mode==='center')units=[troop[2],outside,...friends];
   if(mode==='empty')units=[outside,...friends];
   if(mode==='dead')troop[1].hp=0;
   if(mode==='pre'){troop[1].frozenUntil=19;troop[1].vulnUntil=19;troop[1].vuln=1.8;}
   if(mode==='cap')for(let j=0;j<7;j++){const u=unit(30+j,foe,lane,.325+j*.044,640);tracked.push(u);units.push(u);}
   side.abil[0].cd=other.abil[0].cd=0;if(mode==='blocked')side.abil[0].cd=7;
   if(mode==='mixed'||mode==='dual')af327Cast(0,lane,.5,other);
   const errors=window.__arenaForgeTickErrors||0,cx=mode==='clamp'?1.3:.5;
   const cast=af327Cast(0,lane,cx,side),event=side.events.filter(x=>x.sp).at(-1);
   g={cross,foe,team,lane,mode,side,other,tracked,errors,i:0,render:true,event,acts:[]};
   mesh=[];layer=atlas=failCount=0;draw(.016);last=performance.now();lastPresentedFrame=last;stop();
   return {cast,W,H,low:LOW_POWER_DEVICE,real:typeof afV310PullDraw==='function',sp:side.abil[0].sp.id,
    amount:24*af327SpellMul(side.type,0,side)*af332Mods(side).dmg};
  },
  step(full=false){
   const i=g.i++;g.render=full||i%3===0;mesh=[];atlas=layer=failCount=0;enemyClock=eventClock=0;af327E.think=af327E.laneThink=1e6;
   Object.assign(af222Fps,{last:0,ema:16,low:0,lvl:0});
   if(i===6&&g.mode==='shift')g.tracked[0].lane=g.cross;
   if(i===30&&g.mode==='refresh'){g.side.abil[0].cd=0;af327Cast(0,g.lane,.55,g.side);}
   tick(last+40);stop();
   if(i===14&&g.mode==='hit')af327DealDamage(g.tracked[1],40,{team:g.team,color:'#eefaff'});
   if(i===19&&g.mode==='fatal')af327DealDamage(g.tracked[1],3000,{team:g.team,color:'#eefaff'});
   const ev=x=>x?[x.sp.id,x.side.team,x.lane,x.t0,x.t1,x.done,x.dealt,x.hits,x.fizzled||0]:null;
   return {now:elapsed,render:g.render,mesh,layer,atlas,failCount,cast:ev(g.event),acts:g.acts.map(x=>({...x})),
    hp:g.tracked.map(u=>u.hp),status:g.tracked.map(u=>[u.x,u.lane,u.absorb||0,u.immuneUntil||0,u.slowUntil||0,u.frozenUntil||0,u.vulnUntil||0,u.vuln||0]),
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






const cases=[['ally',1,1,740,'hit'],['enemy',0,4,800,'hit'],['ally',2,7,800,'hit'],['enemy',1,1,740,'empty'],['enemy',2,7,800,'empty'],['ally',0,7,800,'pre'],['ally',2,1,800,'dead'],['enemy',1,4,740,'immune'],['ally',1,7,740,'fatal'],['enemy',2,7,800,'shield']];
let w=740;const rows=[];
for(const [side,lane,lv,width,mode] of cases.sort((a,b)=>a[3]-b[3])){
 if(width!==w){await p.setViewportSize({width,height:360});await p.waitForFunction(x=>innerWidth===x&&dotQA.layoutWidth()===x,width);w=width;}
 const pre=await p.evaluate(a=>dotQA.setup(...a),[side,lane,lv,mode]);assert.equal(pre.cast,mode!=='empty');assert.equal(pre.sp,'no_seal');
 const trace=await p.evaluate(()=>dotQA.steps(105,false,false)),last=trace.at(-1),a=last.acts[0],key=[side,lane,lv,width,mode].join('-');
 if(!pre.cast){assert.equal(last.acts.length,0,key);assert.deepEqual(last.hp.slice(7),[617,660,630]);rows.push({key,cast:false,hp:last.hp});console.log(JSON.stringify(rows.at(-1)));continue;}
 assert.equal(last.acts.length,1,key);assert.equal(a.lane,lane,key);
 if(lv<4&&mode!=='empty')assert.equal(a.target,mode==='dead'?3:2,key);
 if(mode==='empty'&&lv<4)assert.ok(a.fizzle,key);
 for(const [i,u] of a.before.entries()){
  const v=a.after[i],want=lv>=4?u[3]>0&&u[2]===lane&&u[0]<22&&mode!=='empty':u[0]===a.target&&!a.fizzle;
  assert.equal(v[3],u[3],key+' no direct damage');
  if(want){
    const duration=lv<4?2.5:3.2;
    assert.ok(Math.abs(v[4]-Math.max(u[4],a.now+duration))<.0001,key);
    if(mode!=='pre'||u[0]!==2){
      assert.ok(Math.abs(v[5]-a.now-duration)<.0001,key);
      assert.equal(v[6],lv>=7?1.5:.5,key);
    }
  }else {assert.deepEqual(v.slice(4,8),u.slice(4,8),key);}
 }
 if(mode==='hit')assert.equal(last.hp[1],lv>=7?600:640,key);
 if(mode==='fatal')assert.equal(last.hp[1],0,key);
 assert.deepEqual(last.hp.slice(7),[617,660,630],key);assert.deepEqual(last.portal,trace[0].portal,key);
 if(mode==='hit'&&lv===4){
  await p.evaluate(a=>dotQA.setup(...a),[side,lane,lv,mode]);
  for(let i=0;i<90;i++){await p.evaluate(()=>dotQA.step());if([9,12,18,42,85].includes(i))fs.writeFileSync(path.join(out,'stock-'+i+'.png'),Buffer.from(await p.evaluate(()=>dotQA.frame()),'base64'));}
 }
 rows.push({key,cast:a,hp:last.hp,atlas:trace.reduce((n,t)=>n+t.atlas,0)});
 console.log(JSON.stringify({key,nativeTarget:a.target,fizzle:a.fizzle,freeze:a.after.map(u=>u[4]),vuln:a.after.map(u=>u[6]),hp:last.hp}));
}
fs.writeFileSync(path.join(out,'stock.json'),JSON.stringify(rows));assert.deepEqual(errors,[]);
 } finally{if(b)await b.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
