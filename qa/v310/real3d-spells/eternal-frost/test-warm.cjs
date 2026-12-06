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
 if(typeof afV310SealMesh==='function'){
  const original=afV310SealMesh,seen=new WeakSet();
  afV310SealMesh=function(s){
   const m=original(s),{gl,u}=s;
   if(!seen.has(m)){seen.add(m);const draw=gl.drawArrays;
    gl.drawArrays=function(...argv){
     if(g&&gl.getParameter(gl.ARRAY_BUFFER_BINDING)===m.buffer){
      const p=gl.getParameter(gl.CURRENT_PROGRAM),xy=gl.getUniform(p,u.Center),q=gl.getUniform(p,u.EternalSeal);
      const a=afV310SealShapes.find(a=>a.phase===q[1]&&a.team===(q[2]===1?'ally':'enemy')&&Math.abs(laneX(a.x)-xy[0])<.01&&Math.abs((a.phase?(elapsed-a.t)/.39:elapsed-a.t)-q[0])<.001);
      const e=a?{uid:a.u.uid,t:a.t,end:a.end,team:a.team,phase:a.phase,x:a.x,lane:a.lane,hp:a.u.hp,frozen:a.u.frozenUntil||0}:null;
      mesh.push([argv[2]/3,...xy,...q,e]);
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
   const side=make(team,'no_seal',lv,'noella'),other=make(foe,mode==='mixed'?'no_rewind':'no_seal',7,mode==='mixed'?'noella':'noella');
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
   if(mode==='cap')for(let i=0;i<7;i++){const u=unit(31+i,foe,lane,.26+i*.073,680);tracked.push(u);units.push(u);}
   if(mode==='onlybarrier'){troop[0].isBarrier=1;troop[0].barrierKind='stone';units=[troop[0],outside,...friends];}
   side.abil[0].cd=other.abil[0].cd=0;if(mode==='blocked')side.abil[0].cd=7;
   if(mode==='mixed'||mode==='dual')af327Cast(0,lane,.5,other);
   const errors=window.__arenaForgeTickErrors||0,cx=mode==='clamp'?1.3:.5;
   const cast=af327Cast(0,lane,cx,side),event=side.events.filter(x=>x.sp).at(-1);
   g={cross,foe,team,lane,mode,side,other,tracked,errors,i:0,render:true,event,acts:[]};
   mesh=[];layer=atlas=failCount=0;draw(.016);last=performance.now();lastPresentedFrame=last;stop();
   return {cast,W,H,low:LOW_POWER_DEVICE,real:typeof afV310SealDraw==='function',sp:side.abil[0].sp.id,
    amount:24*af327SpellMul(side.type,0,side)*af332Mods(side).dmg};
  },
  step(full=false){
   const i=g.i++;g.render=full||i%3===0;mesh=[];atlas=layer=failCount=0;enemyClock=eventClock=0;af327E.think=af327E.laneThink=1e6;
   Object.assign(af222Fps,{last:0,ema:16,low:0,lvl:0});
   if(i===6&&g.mode==='shift')g.tracked[0].lane=g.cross;
   if(i===30&&g.mode==='refresh'){g.side.abil[0].cd=0;af327Cast(0,g.lane,.55,g.side);}
   tick(last+40);stop();
   if(i===31&&g.mode==='extended'){for(const u of g.tracked)if(u.team===g.foe&&u.lane===g.lane&&u.frozenUntil>elapsed)u.frozenUntil=elapsed+5;}
   if(i===14&&g.mode==='hit')af327DealDamage(g.tracked[1],40,{team:g.team,color:'#eefaff'});
   if(i===19&&g.mode==='fatal')af327DealDamage(g.tracked[1],3000,{team:g.team,color:'#eefaff'});
   const ev=x=>x?[x.sp.id,x.side.team,x.lane,x.t0,x.t1,x.done,x.dealt,x.hits,x.fizzled||0]:null;
   return {now:elapsed,render:g.render,mesh,layer,atlas,failCount,cast:ev(g.event),acts:g.acts.map(x=>({...x})),
    hp:g.tracked.map(u=>u.hp),status:g.tracked.map(u=>[u.x,u.lane,u.absorb||0,u.immuneUntil||0,u.slowUntil||0,u.frozenUntil||0,u.vulnUntil||0,u.vuln||0]),
    cd:[af327S.abil[0].cd,af327E.abil[0].cd],portal:[allySharedHP,enemySharedHP],errors:(window.__arenaForgeTickErrors||0)-g.errors};
  },
  steps(n,all,shot){return Array.from({length:n},(_,i)=>this.step(all||(shot&&i===n-1)));},
  frame(){return ctx.canvas.toDataURL('image/jpeg',.87).split(',')[1];},
  lose(){this.ref=afV310RealSpellSurface;this.ext=this.ref.gl.getExtension('WEBGL_lose_context');if(!this.ext)return false;this.ext.loseContext();return true;},
  gone(){return !!this.ref?.lost();},restore(){this.ext.restoreContext();},restored(){return afV310RealSpellSurface===undefined;},
  copyFail(){g.fault=true;}
 };
})();
`;
(async()=>{
 const src=fs.readFileSync(file,'utf8');assert.equal(src.split(marker).length,2);
 const hook='return {hit,death,portal,spell,shot,power,draw,clear,stats,travel,resolved,pulse,spear,portalShield,barrier,ready:';
 assert.equal(src.split(hook).length,2);
 const page=src.replace(marker,probe+marker).replace(hook,"window.__qaSealAtlas=()=>!!sheet('afnew_no_seal')?.ok;"+hook),server=createServer((req,res)=>{res.setHeader('Content-Type','text/html; charset=utf-8');res.end(page);});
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
  await p.evaluate(()=>dotQA.start());await p.waitForFunction(()=>dotQA.ready()&&window.__qaSealAtlas());







const scenarios=Array.from({length:18},(_,i)=>[i<9?'ally':'enemy',i%3,[1,4,7][Math.floor(i%9/3)],i%2?800:740,'plain']);
scenarios.push(['ally',1,1,740,'preview'],['enemy',2,7,800,'preview'],['enemy',2,7,800,'empty'],['ally',0,1,740,'empty'],['enemy',0,4,800,'shield'],['ally',1,7,740,'extended'],['ally',1,4,740,'immune'],['enemy',1,4,800,'blocked'],['ally',2,7,800,'fatal'],['enemy',1,7,740,'dual'],['ally',0,7,800,'mixed'],['enemy',0,7,800,'cap'],['ally',2,1,800,'dead'],['enemy',1,7,740,'pre'],['enemy',2,1,800,'onlybarrier'],['ally',1,7,740,'hit']);
let w=740;const rows=[];
for(const [side,lane,lv,width,mode] of scenarios.sort((a,b)=>a[3]-b[3])){
 const key=[side,lane,lv,width,mode].join('-');
 if(process.env.ONLY&&!new RegExp(process.env.ONLY).test(key))continue;
 if(w!==width){await p.setViewportSize({width,height:360});await p.waitForFunction(x=>innerWidth===x&&dotQA.layoutWidth()===x,width);w=width;}
 const pre=await p.evaluate(a=>dotQA.setup(...a),[side,lane,lv,mode]);
 assert.equal(pre.cast,mode!=='blocked'&&mode!=='empty');assert.equal(pre.real,changed);assert.equal(pre.low,low);
 const movie=record&&mode==='preview'&&(low?side==='enemy':side==='ally'),n=109;
 const shots=movie?[...Array.from({length:20},(_,i)=>i),...Array.from({length:19},(_,i)=>i+((lv===7)?79:62))]:[];
 const t=[],ids=[...new Set([n-1,...shots,...(mode==='extended'?[80,86,93]:[]),...(process.env.LOSS?[12,15,19]:[]),...(process.env.FAIL?[12,13]:[])])].sort((a,b)=>a-b);
 let j=0;
 for(const i of ids){
  t.push(...await p.evaluate(([d,b,z])=>dotQA.steps(d,b,z),[i+1-j,!!process.env.LOSS||!!process.env.FAIL||process.env.DENSE==='1',shots.includes(i)]));j=i+1;
  if(movie&&shots.includes(i))fs.writeFileSync(path.join(out,key+'-'+String(shots.indexOf(i)).padStart(3,'0')+'.jpg'),Buffer.from(await p.evaluate(()=>dotQA.frame()),'base64'));
  if(process.env.LOSS&&i===12){assert.ok(await p.evaluate(()=>dotQA.lose()));await p.waitForFunction(()=>dotQA.gone());}
  if(process.env.LOSS&&i===15){await p.evaluate(()=>dotQA.restore());await p.waitForFunction(()=>dotQA.restored());}
  if(process.env.FAIL&&i===12)await p.evaluate(()=>dotQA.copyFail());
 }
 const last=t.at(-1),a=last.acts.find(x=>x.team===side);
 assert.equal(last.acts.length,pre.cast?(mode==='dual'?2:1):0,key);
 if(a){
  assert.equal(a.lane,lane);assert.ok(!a.fizzle,key);
  if(lv===1)assert.equal(a.target,mode==='dead'?3:mode==='onlybarrier'?1:2,key);
  for(const [i,u] of a.before.entries()){
   const v=a.after[i],want=lv>=4?u[3]>0&&u[2]===lane&&(u[0]<22||u[0]>=31):u[0]===a.target;
   assert.equal(v[3],u[3],key);
   if(want){
    const d=lv<4?2.5:3.2;
    assert.ok(Math.abs(v[4]-Math.max(u[4],a.now+d))<.0001,key+' freeze');
    if(mode!=='pre'||u[0]!==2){assert.ok(Math.abs(v[5]-a.now-d)<.0001,key+' vulnerability');assert.equal(v[6],lv>=7?1.5:.5);}
   }else assert.deepEqual(v.slice(4,8),u.slice(4,8),key);
  }
 }
 if(mode==='hit')assert.equal(last.hp[1],600,key);
 if(mode==='fatal')assert.equal(last.hp[1],0,key);
 assert.equal(last.hp[7],617,key);assert.deepEqual(last.portal,t[0].portal,key);
 if(mode!=='dual'&&mode!=='mixed')assert.deepEqual(last.hp.slice(8,10),[660,630],key);
 assert.ok(t.every(r=>!r.errors&&r.layer<=1));
 let draws=0,atlas=0;
 for(const [i,r] of t.entries()){
  const {mesh}=r;draws+=mesh.length;atlas+=r.atlas;
  if(!changed||process.env.NOGL||process.env.LOSS&&i>12&&i<=15||!pre.cast)assert.equal(mesh.length,0,key);
  assert.ok(mesh.length<=(low?8:13));
  for(const [num,x,y,q,phase,dir,e] of mesh){
   assert.equal(num,low?176:232,key);assert.ok(Number.isFinite(y)&&q>=-.000002,key);
   assert.ok(e&&e.phase===phase&&e.hp>0,key+' authentic living freeze');
   assert.ok(Math.abs(x-width*(.08+.84*e.x))<.01,key+' native unit anchor');
   const cast=r.acts.find(p=>p.team===e.team&&p.before.some((u,j)=>u[0]===e.uid&&p.after[j][4]>u[4]&&Math.abs(p.after[j][4]-e.end)<.001));
   assert.ok(cast,key+' receipt');
   if(!phase)assert.ok(r.now<Math.min(e.end,e.frozen)+.00001,key+' shell outside native hold');
   else assert.ok(r.now>=e.frozen&&q<=1.00001,key+' false thaw');
   if(mode==='pre')assert.notEqual(e.uid,2,key+' other source');
   if(mode==='extended')assert.equal(phase,0,key+' other freeze still active');
  }
 }
 if(changed&&pre.cast&&!process.env.NOGL)assert.ok(draws>0,key);
 if(process.env.FAIL)assert.ok(t[13].failCount===1&&t[13].layer===0&&t[13].mesh.length>0,key);
 rows.push({key,pre,trace:t});
 fs.writeFileSync(path.join(out,'result.json'),JSON.stringify({low,rows}));
 console.log(key,JSON.stringify({hp:last.hp,freeze:a?.after.map(u=>u[4]),draws,atlas}));
}
assert.ok(rows.length);assert.deepEqual(errors,[]);
 } finally{if(b)await b.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
