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
 const pic=pack.afnew_al_drain?.src,tex=pic?.[0]==='@'?pack[pic.slice(1)]?.src:pic;
 const image=ctx.drawImage,drawGame=draw,resolve=af327Resolve;
 const snap=u=>[u.uid,u.team,u.lane,u.x,u.hp,u.maxHp,u.absorb||0,u.immuneUntil||0,u.stunUntil||0,units.includes(u),!!u.isBarrier];
 const nativePush=af327Push;
 af327Push=function(u,d,team){
  const x=u?.x,t=elapsed,ret=nativePush(u,d,team);
  if(g&&u&&u.x!==x)g.pushes.push([u.uid,team,u.lane,x,u.x,t]);
  return ret;
 };
 af327Resolve=function(ev){
  if(!g||ev.sp?.id!=='al_drain')return resolve(ev);
  const before=g.tracked.map(snap),was=af378InLoop,ql=af378Pushes.length;let v;
  try{if(g.mode==='defer')af378InLoop=true;v=resolve(ev);}finally{af378InLoop=was;}
  g.acts.push({team:ev.side.team,now:elapsed,lane:ev.lane,queued:af378Pushes.length-ql,hits:ev.hits,before,after:g.tracked.map(snap)});
  return v;
 };
 if(typeof afV310HornMesh==='function'){
  const original=afV310HornMesh,seen=new WeakSet();
  afV310HornMesh=function(s){
   const m=original(s),{gl,u}=s;
   if(!seen.has(m)){seen.add(m);const draw=gl.drawArrays;
    gl.drawArrays=function(...argv){
     if(g&&gl.getParameter(gl.ARRAY_BUFFER_BINDING)===m.buffer){
      const p=gl.getParameter(gl.CURRENT_PROGRAM),xy=gl.getUniform(p,u.Center),q=gl.getUniform(p,u.Horn);
      const ee=afV310Horns.filter(a=>a.ev.side.team===(q[2]===1?'ally':'enemy'));
      const a=ee.find(a=>q[1]===0?!a.ev.done:Math.abs(a.ev.t1-elapsed)<2&&Array.from(a.hits.values()).some(r=>r.flags===q[3]&&Math.abs(laneX(q[1]===1?r.x:(r.from+r.to)/2)-xy[0])<.015));
      const e=a&&q[1]!==0?Array.from(a.hits.values()).find(r=>r.flags===q[3]&&Math.abs(laneX(q[1]===1?r.x:(r.from+r.to)/2)-xy[0])<.015):null;
      mesh.push([argv[2]/3,...xy,...q,a?[a.ev.lane,a.ev.t0,a.ev.t1]:null,e?[e.e.uid,e.x,e.from??null,e.to,e.t,e.flags]:null,a?laneY(a.ev.lane,xy[0])-4:null]);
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
   const side=make(team,'al_drain',lv,'alayna'),other=make(foe,mode==='mixed'?'ru_spirit':'al_drain',7,mode==='mixed'?'ruul':'alayna');
   af327S=team==='ally'?side:other;af327E=team==='enemy'?side:other;af327E.think=af327E.laneThink=1e6;af327E.fx=af327S.fx;af332B={ally:null,enemy:null};
   const at=d=>team==='ally'?d:1-d,cross=(lane+1)%3;
   const friends=[.24,.42,.61].map((x,i)=>unit(i+1,team,lane,at(x),640));
   const foes=[.35,.41,.47,.64,.78].map((x,i)=>unit(i+11,foe,lane,at(x),636));
   const across=unit(21,foe,cross,at(.36),617),tracked=[...friends,...foes,across];
   units=tracked.slice();
   if(mode==='empty')units=[...friends,across];
   if(mode==='dead')foes[0].hp=0;
   if(mode==='shield')Object.assign(foes[0],{absorb:600,absorbUntil:25});
   if(mode==='immune')foes[0].immuneUntil=24;
   if(mode==='edge'){foes[0].x=at(.965);foes[1].x=at(.86);foes[2].x=at(.918);foes[3].x=at(.94);foes[4].x=at(.934);}
   if(mode==='barrier')Object.assign(foes[0],{isBarrier:true,barrierKind:'stone',speed:0});
   if(mode==='prior')for(const f of foes)f.stunUntil=22;
   side.abil[0].cd=other.abil[0].cd=0;if(mode==='blocked')side.abil[0].cd=7;
   if(mode==='mixed'||mode==='dual')af327Cast(0,lane,.5,other);
   const errors=window.__arenaForgeTickErrors||0,cx=at(.355);
   const cast=af327Cast(0,lane,cx,side),event=side.events.filter(x=>x.sp).at(-1);
   g={cross,foe,team,lane,mode,side,other,tracked,foes,errors,i:0,render:true,event,acts:[],pushes:[]};
   mesh=[];layer=atlas=failCount=0;draw(.016);last=performance.now();lastPresentedFrame=last;stop();
   return {cast,W,H,low:LOW_POWER_DEVICE,real:typeof afV310HornDraw==='function',sp:side.abil[0].sp.id};
  },
  step(full=false){
   const i=g.i++;g.render=full||i<34&&i%2===0||i%20===0||i>=106&&i<=116;mesh=[];atlas=layer=failCount=0;enemyClock=eventClock=0;af327E.think=af327E.laneThink=1e6;
   Object.assign(af222Fps,{last:0,ema:16,low:0,lvl:0});
   if(i===6&&g.mode==='shiftbefore')g.foes[0].lane=g.cross;
   if(i===7&&g.mode==='kill')af327DealDamage(g.foes[0],1400,{team:g.team,color:'#c0ffff'});
   if(i===20&&g.mode==='move')g.foes[0].x=.65;
   if(i===27&&g.mode==='refresh'){g.side.abil[0].cd=0;af327Cast(0,g.lane,.5,g.side);}
   tick(last+40);stop();
   const zone=z=>[z.lane,z.x,z.r,z.until,z.dps,z.acc,z.tick];
   return {now:elapsed,render:g.render,mesh,layer,atlas,failCount,acts:g.acts.slice(),units:g.tracked.map(snap),
    pushes:g.pushes.slice(),zones:[af327S.zones.map(zone),af327E.zones.map(zone)],cd:[af327S.abil[0].cd,af327E.abil[0].cd],
    portal:[allySharedHP,enemySharedHP],errors:(window.__arenaForgeTickErrors||0)-g.errors};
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
scenarios.push(['ally',1,4,740,'preview'],['enemy',2,7,800,'preview'],['enemy',2,7,800,'defer'],['ally',0,1,740,'prior'],['enemy',0,4,800,'kill'],['ally',1,7,740,'barrier'],['ally',1,4,740,'refresh'],['enemy',1,4,800,'blocked'],['ally',2,7,800,'empty'],['enemy',1,7,740,'dual'],['ally',0,7,800,'mixed'],['enemy',0,7,800,'immune'],['ally',0,1,800,'dead'],['enemy',1,4,740,'shield'],['ally',0,7,740,'edge'],['enemy',2,7,800,'shiftbefore']);
let w=740;const rows=[];
for(const [side,lane,lv,width,mode] of scenarios.sort((a,b)=>a[3]-b[3])){
 const key=[side,lane,lv,width,mode].join('-');
 if(process.env.ONLY&&!new RegExp(process.env.ONLY).test(key))continue;
 if(w!==width){await p.setViewportSize({width,height:360});await p.waitForFunction(x=>innerWidth===x&&dotQA.layoutWidth()===x,width);w=width;}
 const pre=await p.evaluate(a=>dotQA.setup(...a),[side,lane,lv,mode]);
 assert.equal(pre.cast,mode!=='blocked');assert.equal(pre.real,changed);assert.equal(pre.low,low);
 const movie=record&&mode==='preview'&&(low?side==='enemy':side==='ally'),n=mode==='natural'||mode==='refresh'?165:54;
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
 for(const A of last.acts){
  const foes=A.before.filter(e=>e[1]!==A.team&&e[2]===lane&&e[4]>0&&e[9]);
  if(!foes.length){assert.equal(A.hits,0,key);continue;}
  const others=A.after.filter(e=>!foes.some(f=>f[0]===e[0]));
  assert.deepEqual(others,A.before.filter(e=>!foes.some(f=>f[0]===e[0])),key+' other allies and lanes');
  if(A.team===side){
   for(const e of foes){
    const after=A.after.find(v=>v[0]===e[0]);
    assert.ok(after[8]>=e[8],key);
    if(mode==='prior')assert.equal(after[8],22,key);
    else assert.ok(after[8]>A.now,key+' stun');
    if(lv===1)assert.equal(after[4],e[4],key+' no low-level damage');
   }
   if(mode==='defer')assert.ok(A.queued>=1,key+' queued path covered');
  }
 }
 assert.equal(last.units[8][4],617,key);assert.deepEqual(last.portal,t[0].portal,key);
 assert.ok(t.every(r=>!r.errors&&r.layer<=1));
 let draws=0,atlas=0;const phases=new Set();
 for(const [i,r] of t.entries()){
  const {mesh}=r;draws+=mesh.length;atlas+=r.atlas;
  if(!changed||process.env.NOGL||process.env.LOSS&&i>12&&i<=15||mode==='blocked')assert.equal(mesh.length,0,key);
  for(const [count,x,y,age,phase,dir,flags,event,hit] of mesh){
   assert.equal(count,(low?[236,24,8]:[284,40,14])[phase],key);
   assert.ok(event&&Number.isFinite(y)&&age>=-.00001&&age<=1.0001,key+' mesh bounds');
   const team=dir===1?'ally':'enemy';
   if(phase!==0){
    assert.ok(hit,key+' real receipt');
    const [uid,cx,from,to,at,f]=hit;
    const A=r.acts.find(v=>v.team===team&&v.lane===event[0]&&Math.abs(v.now-at)<.05);
    assert.ok(A,key+' owner native event');
    const before=A.before.find(v=>v[0]===uid),after=A.after.find(v=>v[0]===uid);
    if(phase===1){
     assert.ok((flags&1)&&after[8]>before[8]||(flags&2)&&(after[4]<before[4]||after[6]<before[6]),key+' native effect');
     assert.ok(Math.abs(x-width*(.08+.84*cx))<.012,key+' impact anchor');
    }else{
     assert.ok((flags&4)&&r.pushes.some(v=>v[0]===uid&&v[1]===team&&v[3]===from&&v[4]===to&&v[5]>=at-.05),key+' actual movement');
     assert.ok(Math.abs(x-width*(.08+.84*(from+to)/2))<.012,key+' native push anchor');
    }
   }else assert.ok(r.now<=event[2]+.00001,key+' charge ends');
   phases.add(phase);
  }
 }
 if(mode==='empty'||mode==='prior')assert.ok(!phases.has(1)&&!phases.has(2),key+' no fake contact');
 if(changed&&pre.cast&&!process.env.NOGL){
  assert.ok(phases.has(0),key+' charge');
  if(!['empty','prior'].includes(mode))assert.ok(phases.has(1),key+' impact');
  if(lv===7&&!['empty'].includes(mode)&&!process.env.FAIL)assert.ok(phases.has(2),key+' push');
 }
 if(process.env.FAIL)assert.ok(t[13].failCount===1&&t[13].layer===0&&t[13].mesh.length>0,key);
 rows.push({key,pre,trace:t});
 fs.writeFileSync(path.join(out,'result.json'),JSON.stringify({low,rows}));
 console.log(key,JSON.stringify({hits:a?.hits,pushes:last.pushes.length,queued:a?.queued,phases:[...phases],draws,atlas}));
}
assert.ok(rows.length);assert.deepEqual(errors,[]);
 } finally{if(b)await b.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
