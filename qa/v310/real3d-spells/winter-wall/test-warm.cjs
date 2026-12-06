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
 const pic=pack.afnew_no_rewind?.src,tex=pic?.[0]==='@'?pack[pic.slice(1)]?.src:pic;
 const image=ctx.drawImage,drawGame=draw,resolve=af327Resolve;
 const wall=u=>[u.uid,u.team,u.lane,u.x,u.hp,u.maxHp,u.summonUntil,!!u._expired,!!u._boomed,units.includes(u)];
 const snap=u=>[u.uid,u.x,u.lane,u.hp,u.stunUntil||0,u.absorb||0,!!u.isBarrier];
 af327Resolve=function(ev){
  if(!g||ev.sp?.id!=='no_rewind')return resolve(ev);
  const before=g.tracked.map(snap),v=resolve(ev);
  const bs=(ev.side.barriers||[]).filter(b=>!g.tracked.includes(b));g.own=[...new Set([...g.own,...bs])];
  g.acts.push({team:ev.side.team,now:elapsed,lane:ev.lane,before,after:g.tracked.map(snap),barriers:bs.map(wall)});
  return v;
 };
 if(typeof afV310WallMesh==='function'){
  const original=afV310WallMesh,seen=new WeakSet();
  afV310WallMesh=function(s){
   const m=original(s),{gl,u}=s;
   if(!seen.has(m)){seen.add(m);const draw=gl.drawArrays;
    gl.drawArrays=function(...argv){
     if(g&&gl.getParameter(gl.ARRAY_BUFFER_BINDING)===m.buffer){
      const p=gl.getParameter(gl.CURRENT_PROGRAM),xy=gl.getUniform(p,u.Center),q=gl.getUniform(p,u.FrozenWall);
      const e=afV310WallFx.find(a=>a.phase===q[1]&&a.side===(q[2]===1?'ally':'enemy')&&
        Math.abs(laneX(a.x)-xy[0])<.01&&Math.abs((elapsed-a.time)/(a.phase===0?.68:a.phase===1?.51:.56)-q[0])<.001);
      mesh.push([argv[2]/3,...xy,...q,e?{...e}:null]);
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
   const side=make(team,'no_rewind',lv,'noella'),other=make(foe,mode==='mixed'?'no_blink':'no_rewind',7,mode==='mixed'?'noella':'noella');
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
   g={cross,foe,team,lane,mode,side,other,tracked,errors,i:0,render:true,event,acts:[],own:[],breaks:0};
   mesh=[];layer=atlas=failCount=0;draw(.016);last=performance.now();lastPresentedFrame=last;stop();
   return {cast,W,H,low:LOW_POWER_DEVICE,real:typeof afV310WallDraw==='function',sp:side.abil[0].sp.id,
    amount:24*af327SpellMul(side.type,0,side)*af332Mods(side).dmg};
  },
  step(full=false){
   const i=g.i++;g.render=full||i<34&&i%2===0||i%30===0;mesh=[];atlas=layer=failCount=0;enemyClock=eventClock=0;af327E.think=af327E.laneThink=1e6;
   Object.assign(af222Fps,{last:0,ema:16,low:0,lvl:0});
   if(i===6&&g.mode==='shift')g.tracked[0].lane=g.cross;
   if(i===30&&g.mode==='refresh'){g.side.abil[0].cd=0;af327Cast(0,g.lane,.55,g.side);}
   tick(last+40);stop();
   if(i===11&&g.own.length){
     const w=g.own.find(b=>b.team===g.team)||g.own[0],q=g.team==='ally'?1:-1;
     const near=[0,.035,.072,.14,.18,.21,.24];
     for(let j=0;j<7;j++)g.tracked[j].x=Math.max(.035,Math.min(.965,w.x+near[j]*q));
     g.tracked[7].x=w.x;
   }
   if((i===16&&(g.mode==='break'||g.mode==='preview')||i===17&&g.mode==='double'||i===23&&g.mode==='double')&&g.own.length){
     const w=g.own[g.breaks++];if(w)af327DealDamage(w,w.hp+500,{team:g.foe,color:'#c0ffff'});
   }
   if(i===16&&g.mode==='tap'&&g.own.length){af327DealDamage(g.own[0],28,{team:g.foe,color:'#c0ffff'});}
   const ev=x=>x?[x.sp.id,x.side.team,x.lane,x.t0,x.t1,x.done,x.dealt,x.hits,x.fizzled||0]:null;
   return {now:elapsed,walls:g.own.map(wall),render:g.render,mesh,layer,atlas,failCount,cast:ev(g.event),acts:g.acts.map(x=>({...x})),
    hp:g.tracked.map(u=>u.hp),status:g.tracked.map(u=>[u.x,u.lane,u.absorb||0,u.immuneUntil||0,u.slowUntil||0,u.stunUntil||0]),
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
 const page=src.replace(marker,probe+marker).replace(hook,"window.__qaWallAtlas=()=>!!sheet('afnew_no_rewind')?.ok;"+hook),server=createServer((req,res)=>{res.setHeader('Content-Type','text/html; charset=utf-8');res.end(page);});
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
  await p.evaluate(()=>dotQA.start());await p.waitForFunction(()=>dotQA.ready()&&window.__qaWallAtlas());







const scenarios=Array.from({length:18},(_,i)=>[i<9?'ally':'enemy',i%3,[1,4,7][Math.floor(i%9/3)],i%2?800:740,'plain']);
scenarios.push(['ally',1,4,740,'preview'],['enemy',2,7,800,'preview'],['enemy',2,7,800,'natural'],['ally',0,1,740,'natural'],['enemy',0,4,800,'break'],['ally',1,7,740,'double'],['ally',1,4,740,'tap'],['enemy',1,4,800,'blocked'],['ally',2,7,800,'empty'],['enemy',1,7,740,'dual'],['ally',0,7,800,'mixed'],['enemy',0,7,800,'barrier']);
let w=740;const rows=[];
for(const [side,lane,lv,width,mode] of scenarios.sort((a,b)=>a[3]-b[3])){
 const key=[side,lane,lv,width,mode].join('-');
 if(process.env.ONLY&&!new RegExp(process.env.ONLY).test(key))continue;
 if(w!==width){await p.setViewportSize({width,height:360});await p.waitForFunction(x=>innerWidth===x&&dotQA.layoutWidth()===x,width);w=width;}
 const pre=await p.evaluate(a=>dotQA.setup(...a),[side,lane,lv,mode]);
 assert.equal(pre.cast,mode!=='blocked');assert.equal(pre.real,changed);assert.equal(pre.low,low);
 const movie=record&&mode==='preview'&&(low?side==='enemy':side==='ally'),n=mode==='natural'?375:55;
 const shots=movie?Array.from({length:36},(_,i)=>i):[];
 const t=[],ids=[...new Set([n-1,...shots,...(mode==='natural'?[358,359,360,361,362]:[]),...(process.env.LOSS?[12,15,19]:[]),...(process.env.FAIL?[12,13]:[])])].sort((a,b)=>a-b);
 let j=0;
 for(const i of ids){
  t.push(...await p.evaluate(([d,b,z])=>dotQA.steps(d,b,z),[i+1-j,!!process.env.LOSS||!!process.env.FAIL||process.env.DENSE==='1',shots.includes(i)||(mode==='natural'&&i>=358&&i<=362)]));j=i+1;
  if(movie&&shots.includes(i))fs.writeFileSync(path.join(out,key+'-'+String(i).padStart(3,'0')+'.jpg'),Buffer.from(await p.evaluate(()=>dotQA.frame()),'base64'));
  if(process.env.LOSS&&i===12){assert.ok(await p.evaluate(()=>dotQA.lose()));await p.waitForFunction(()=>dotQA.gone());}
  if(process.env.LOSS&&i===15){await p.evaluate(()=>dotQA.restore());await p.waitForFunction(()=>dotQA.restored());}
  if(process.env.FAIL&&i===12)await p.evaluate(()=>dotQA.copyFail());
 }
 const last=t.at(-1),a=last.acts.find(x=>x.team===side),realWalls=last.walls.filter(x=>x[1]===side);
 assert.equal(last.acts.length,mode==='blocked'?0:mode==='dual'?2:1,key);
 if(a){
  assert.equal(a.lane,lane);assert.equal(a.barriers.length,lv>=7?2:1);
  assert.ok(a.barriers.every(b=>b[1]===side&&b[2]===lane&&b[4]===b[5]&&Math.abs(b[6]-a.now-14)<.0001),key);
 }
 if(mode==='natural'){assert.ok(realWalls.every(x=>x[7]&&!x[8]),key);assert.equal(last.hp[0],700,key);}
 if(mode==='double'||mode==='break'){assert.ok(realWalls.every(x=>!x[7]&&x[8]),key);assert.ok(last.hp[0]<700,key);}
 if(mode==='preview'){assert.ok(realWalls[0][8]&&!realWalls[0][7],key);}
 if(mode==='tap'){assert.ok(realWalls.every(x=>!x[7]&&!x[8]&&x[4]>0),key);assert.ok(realWalls[0][4]<a.barriers[0][4],key);}
 assert.equal(last.hp[7],617,key);assert.deepEqual(last.portal,t[0].portal,key);
 if(mode!=='dual'&&mode!=='mixed')assert.deepEqual(last.hp.slice(8),[660,630],key);
 assert.ok(t.every(r=>!r.errors&&r.layer<=1));
 let draws=0,atlas=0,ph=new Set();
 for(const [i,r] of t.entries()){
  const {mesh}=r;draws+=mesh.length;atlas+=r.atlas;
  if(!changed||process.env.NOGL||process.env.LOSS&&i>12&&i<=15||mode==='blocked')assert.equal(mesh.length,0,key);
  assert.ok(mesh.length<=(low?6:10));
  for(const f of mesh){
   assert.ok(Number.isInteger(f[6]?.key)&&f[6].key>0,key+' owned barrier');
   assert.ok(!mesh.some(g=>g[6]?.key===f[6].key&&g[4]!==f[4]),key+' old phase remained after transition');
  }
  for(const [num,x,y,q,phase,dir,e] of mesh){
   assert.equal(num,low?164:336,key);assert.ok(Number.isFinite(y)&&q>=-.000002&&q<=1.000002,key);
   assert.ok(e&&e.phase===phase&&e.side===(dir===1?'ally':'enemy'),key+' native origin');
   assert.ok(Math.abs(x-width*(.08+.84*e.x))<.01,key+' actual world point');
   const w=r.walls.find(w=>w[1]===e.side&&w[2]===e.lane&&Math.abs(w[3]-e.x)<1e-6&&(phase===0||phase===1&&w[8]&&!w[7]||phase===2&&w[7]&&!w[8]));
   assert.ok(w,key+' actual phase '+JSON.stringify(e));ph.add(phase);
  }
 }
 if(changed&&pre.cast&&!process.env.NOGL){
  assert.ok(draws>0&&ph.has(0),key);
  if(!process.env.FAIL&&['preview','break','double'].includes(mode))assert.ok(ph.has(1),key);
  if(!process.env.FAIL&&mode==='natural')assert.ok(ph.has(2)&&!ph.has(1),key);
 }
 if(process.env.FAIL)assert.ok(t[13].failCount===1&&t[13].layer===0&&t[13].mesh.length>0,key);
 rows.push({key,pre,trace:t});
 fs.writeFileSync(path.join(out,'result.json'),JSON.stringify({low,rows}));
 console.log(key,JSON.stringify({hp:last.hp,walls:realWalls,phases:[...ph],draws,atlas}));
}
assert.ok(rows.length);assert.deepEqual(errors,[]);
 } finally{if(b)await b.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
