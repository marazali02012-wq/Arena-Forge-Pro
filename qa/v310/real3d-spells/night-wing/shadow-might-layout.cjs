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
 const pic=pack.afnew_al_dark?.src,tex=pic?.[0]==='@'?pack[pic.slice(1)]?.src:pic;
 const image=ctx.drawImage,drawGame=draw,resolve=af327Resolve;
 const snap=u=>[u.uid,u.team,u.lane,u.x,u.hp,u.maxHp,u.absorb||0,u.absorbUntil||0,u.buffDamage||0,u.buffPeriod||0,u.buffUntil||0,u.growUntil||0,units.includes(u)];
 af327Resolve=function(ev){
  if(!g||ev.sp?.id!=='al_dark')return resolve(ev);
  const before=g.tracked.map(snap),v=resolve(ev);
  g.acts.push({team:ev.side.team,now:elapsed,lane:ev.lane,x:ev.x,r:ev.sp.r,aim:ev.sp.aim,affected:(ev._afxUnits||[]).map(a=>a.uid),before,after:g.tracked.map(snap)});
  return v;
 };
 if(typeof afV310MightMesh==='function'){
  const original=afV310MightMesh,seen=new WeakSet();
  afV310MightMesh=function(s){
   const m=original(s),{gl,u}=s;
   if(!seen.has(m)){seen.add(m);const draw=gl.drawArrays;
    gl.drawArrays=function(...argv){
     if(g&&gl.getParameter(gl.ARRAY_BUFFER_BINDING)===m.buffer){
      const p=gl.getParameter(gl.CURRENT_PROGRAM),xy=gl.getUniform(p,u.Center),q=gl.getUniform(p,u.Might);
      const e=units.find(a=>{const r=afV310MightOwn.get(a);return r&&a.hp>0&&r.end>elapsed&&a.team===(q[2]===1?'ally':'enemy')&&Math.abs(laneX(a.x)-xy[0])<.01&&Math.abs(laneY(a.lane,laneX(a.x))-1-xy[1])<.02&&Math.abs(elapsed-r.born-q[0])<.002;});
      mesh.push([argv[2]/3,...xy,...q,e?snap(e):null,e?laneY(e.lane,laneX(e.x))-1:null]);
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
   const side=make(team,'al_dark',lv,'alayna'),other=make(foe,mode==='mixed'?'ru_spirit':'al_dark',7,mode==='mixed'?'ruul':'alayna');
   af327S=team==='ally'?side:other;af327E=team==='enemy'?side:other;af327E.think=af327E.laneThink=1e6;af327E.fx=af327S.fx;af332B={ally:null,enemy:null};
   const at=d=>team==='ally'?d:1-d,cross=(lane+1)%3;
   const friends=[.32,.44,.54,.65,.76].map((x,i)=>unit(i+1,team,lane,at(x),640));
   const foes=[.35,.57,.72].map((x,i)=>unit(i+11,foe,lane,at(x),636));
   const across=unit(21,team,cross,at(.36),617),tracked=[...friends,...foes,across];
   units=tracked.slice();
   if(mode==='empty')units=[...foes,across];
   if(mode==='dead')friends[0].hp=0;
   if(mode==='shield')Object.assign(friends[0],{absorb:600,absorbUntil:25});
   if(mode==='immune')friends[0].immuneUntil=24;
   if(mode==='cap')for(let j=0;j<8;j++){const e=unit(30+j,team,lane,.07+(.83*j/8),640);tracked.push(e);units.push(e);}
   side.abil[0].cd=other.abil[0].cd=0;if(mode==='blocked')side.abil[0].cd=7;
   if(mode==='mixed'||mode==='dual')af327Cast(0,lane,.5,other);
   const errors=window.__arenaForgeTickErrors||0,cx=at(.355);
   const cast=af327Cast(0,lane,cx,side),event=side.events.filter(x=>x.sp).at(-1);
   g={cross,foe,team,lane,mode,side,other,tracked,friends,errors,i:0,render:true,event,acts:[]};
   mesh=[];layer=atlas=failCount=0;draw(.016);last=performance.now();lastPresentedFrame=last;stop();
   return {cast,W,H,low:LOW_POWER_DEVICE,real:typeof afV310MightDraw==='function',sp:side.abil[0].sp.id,scale:af327SpellMul(side.type,0,side)*af332Mods(side).sup};
  },
  step(full=false){
   const i=g.i++;g.render=full||i<34&&i%2===0||i%30===0||i>=202&&i<=212;mesh=[];atlas=layer=failCount=0;enemyClock=eventClock=0;af327E.think=af327E.laneThink=1e6;
   Object.assign(af222Fps,{last:0,ema:16,low:0,lvl:0});
   if(i===16&&g.mode==='move'){g.friends[0].x=.53;g.friends[0].lane=g.cross;}
   if(i===4&&g.mode==='shiftbefore')g.friends[0].lane=g.cross;
   if(i===16&&g.mode==='kill')af327DealDamage(g.friends[0],1400,{team:g.foe,color:'#c0ffff'});
   if(i===30&&g.mode==='refresh'){g.side.abil[0].cd=0;af327Cast(0,g.lane,g.team==='ally'?.355:.645,g.side);}
   tick(last+40);stop();
   return {now:elapsed,render:g.render,mesh,layer,atlas,failCount,acts:g.acts.slice(),units:g.tracked.map(snap),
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








const scenarios=Array.from({length:18},(_,i)=>[i<9?'ally':'enemy',i%3,[1,4,7][Math.floor(i%9/3)],i%2?800:740,'plain']);
scenarios.push(['ally',1,4,740,'preview'],['enemy',2,7,800,'preview'],['enemy',2,7,800,'natural'],['ally',0,1,740,'natural'],['enemy',0,4,800,'kill'],['ally',1,4,740,'move'],['ally',1,4,740,'refresh'],['enemy',1,4,800,'blocked'],['ally',2,7,800,'empty'],['enemy',1,7,740,'dual'],['ally',0,7,800,'mixed'],['enemy',0,7,800,'immune'],['ally',0,1,800,'dead'],['enemy',1,4,740,'shield'],['ally',0,7,740,'cap'],['enemy',2,7,800,'shiftbefore']);
let w=740;const rows=[];
for(const [side,lane,lv,width,mode] of scenarios.sort((a,b)=>a[3]-b[3])){
 const key=[side,lane,lv,width,mode].join('-');
 if(process.env.ONLY&&!new RegExp(process.env.ONLY).test(key))continue;
 if(w!==width){await p.setViewportSize({width,height:360});await p.waitForFunction(x=>innerWidth===x&&dotQA.layoutWidth()===x,width);w=width;}
 const pre=await p.evaluate(a=>dotQA.setup(...a),[side,lane,lv,mode]);
 assert.equal(pre.cast,mode!=='blocked');assert.equal(pre.real,changed);assert.equal(pre.low,low);
 const movie=record&&mode==='preview'&&(low?side==='enemy':side==='ally'),n=mode==='natural'||mode==='refresh'?255:54;
 const shots=movie?Array.from({length:34},(_,i)=>i):[];
 const t=[],ids=[...new Set([n-1,...shots,...(process.env.LOSS?[12,15,19]:[]),...(process.env.FAIL?[12,13]:[])])].sort((a,b)=>a-b);
 let j=0;
 for(const i of ids){
  t.push(...await p.evaluate(([d,b,z])=>dotQA.steps(d,b,z),[i+1-j,!!process.env.LOSS||!!process.env.FAIL||process.env.DENSE==='1',shots.includes(i)]));j=i+1;
  if(movie&&shots.includes(i))fs.writeFileSync(path.join(out,key+'-'+String(i).padStart(3,'0')+'.jpg'),Buffer.from(await p.evaluate(()=>dotQA.frame()),'base64'));
  if(process.env.LOSS&&i===12){assert.ok(await p.evaluate(()=>dotQA.lose()));await p.waitForFunction(()=>dotQA.gone());}
  if(process.env.LOSS&&i===15){await p.evaluate(()=>dotQA.restore());await p.waitForFunction(()=>dotQA.restored());}
  if(process.env.FAIL&&i===12)await p.evaluate(()=>dotQA.copyFail());
 }
 const last=t.at(-1),a=last.acts.find(x=>x.team===side);
 assert.equal(last.acts.length,['dual','refresh'].includes(mode)?2:mode==='blocked'?0:1,key);
 if(a){
  const expected=a.before.filter(e=>e[1]===side&&e[2]===lane&&e[4]>0&&e[12]&&(lv===7||Math.abs(e[3]-a.x)<=a.r)).map(e=>e[0]);
  assert.deepEqual([...a.affected].sort((x,y)=>x-y),expected,key+' targets');
  for(const e of a.after){
   const was=a.before.find(x=>x[0]===e[0]);
   if(!expected.includes(e[0]))assert.deepEqual(e,was,key+' untouched unit');
   else {
    assert.equal(e[4],was[4],key);assert.equal(e[5],was[5],key);
    assert.ok(Math.abs(e[6]-Math.max(was[7]>a.now?was[6]:0,e[5]*.3*pre.scale))<.001,key+' absorb');
    assert.equal(e[8],1.3,key+' damage');assert.equal(e[11],a.now+8,key+' duration');
   }
  }
 }
 assert.equal(last.units[8][4],617,key);assert.deepEqual(last.portal,t[0].portal,key);
 assert.ok(t.every(r=>!r.errors&&r.layer<=1));
 let draws=0,atlas=0;
 for(const [i,r] of t.entries()){
  const {mesh}=r;draws+=mesh.length;atlas+=r.atlas;
  if(!changed||process.env.NOGL||process.env.LOSS&&i>12&&i<=15||mode==='blocked'||mode==='empty')assert.equal(mesh.length,0,key);
  assert.ok(mesh.length<=(low?4:7));
  for(const [num,x,y,age,hot,dir,e] of mesh){
   assert.equal(num,low?112:156,key);assert.ok(Number.isFinite(y)&&age>=-.000002&&age<=8.001&&hot>=0&&hot<=1,key);
   assert.ok(e&&e[1]===(dir===1?'ally':'enemy'),key+' attached to unit');
   const receipt=r.acts.find(a=>a.team===e[1]&&a.affected.includes(e[0])&&Math.abs(r.now-a.now-age)<.002);
   assert.ok(receipt,key+' native receipt');
   assert.ok(Math.abs(x-width*(.08+.84*e[3]))<.01,key+' follows actual x');
  }
 }
 if(changed&&a?.affected.length&&!process.env.NOGL)assert.ok(draws>0,key);if(changed&&a?.affected.length&&!process.env.NOGL&&!process.env.FAIL&&!process.env.LOSS)assert.ok(t.slice(20,24).some(r=>r.mesh.length),key+" remains in effect");
 if(mode==='natural')assert.ok(last.now>a.now+8&&last.mesh.length===0,key);
 if(mode==='refresh'&&changed&&!process.env.NOGL&&!process.env.FAIL)assert.ok(t.some(r=>r.now>a.now+8&&r.mesh.length),key);
 if(mode==='kill')assert.ok(last.units[0][4]<=0&&!t.slice(17).some(r=>r.mesh.some(e=>e[6][0]===1)),key);
 if(process.env.FAIL)assert.ok(t[13].failCount===1&&t[13].layer===0&&t[13].mesh.length>0,key);
 rows.push({key,pre,trace:t});
 fs.writeFileSync(path.join(out,'result.json'),JSON.stringify({low,rows}));
 console.log(key,JSON.stringify({hits:a?.affected,draws,atlas}));
}
assert.ok(rows.length);assert.deepEqual(errors,[]);
 } finally{if(b)await b.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
