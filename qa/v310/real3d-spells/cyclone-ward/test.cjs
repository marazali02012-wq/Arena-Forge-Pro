'use strict';
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const {createServer}=require('node:http'),{chromium}=require('playwright');
const [file,out]=process.argv.slice(2),low=process.env.LOW==='1',changed=process.env.NEW==='1',record=process.env.MOVIE==='1';
fs.mkdirSync(out,{recursive:true});
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const probe=`
window.dotQA=(()=>{
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};


 let g,mesh,layer,atlas,failCount,oldPortals,labels;
 const pack=JSON.parse(document.getElementById('afxAssets').textContent).sheets;
 const pic=pack.afnew_va_cyclone?.src,tex=pic?.[0]==='@'?pack[pic.slice(1)]?.src:pic;
 if(typeof afV310CycloneDraw==='function'){
  const draw0=afV310CycloneDraw;
  afV310CycloneDraw=function(g0,p,t,left,lane){
   const yes=draw0(g0,p,t,left,lane);
   if(yes&&g){
    const s=afV310RealSpellSurface,{gl,u}=s,m=afV310CycloneMeshes.get(s);
    mesh.push([g0.enemy,g0.cx,g0.cy,...gl.getUniform(gl.getParameter(gl.CURRENT_PROGRAM),u.Center),m.count/3]);
   }
   return yes;
  };
 }
 const image=ctx.drawImage,portalShield=AFX.portalShield,txt=ctx.fillText,drawGame=draw;
 ctx.drawImage=function(...a){
  if(g&&a[0]===afV310RealSpellSurface?.canvas){
   if(g.fault){failCount++;throw Error('injected composite failure');}
   layer++;
  }else if(g&&tex&&a[0]?.src===tex)atlas++;
  return image.apply(this,a);
 };
 AFX.portalShield=function(...p){if(g)oldPortals.push([p[0],p[1],p[4]._afxId??null]);return portalShield(...p);};
 ctx.fillText=function(...a){if(g&&typeof a[0]==='string'&&a[0].startsWith('-%'))labels.push(a);return txt.apply(this,a);};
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
   const side=make(team,'va_cyclone',lv,'valen'),other=make(foe,mode==='meteor'?'ru_lava':'va_cyclone',7,mode==='meteor'?'ruul':'valen');
   af327S=team==='ally'?side:other;af327E=team==='enemy'?side:other;af327E.think=af327E.laneThink=1e6;af327E.fx=af327S.fx;af332B={ally:null,enemy:null};
   const at=d=>team==='ally'?d:1-d,cross=(lane+1)%3;
   const units0=[unit(1,foe,lane,at(.137),700),unit(2,foe,lane,at(.159),700),unit(3,foe,lane,at(.215),700),
     unit(4,foe,cross,at(.14),700),unit(5,team,lane,at(.46),700),unit(6,team,cross,at(.38),700)];
   if(mode==='empty')units0.length=0;
   units=units0.slice();const own=af327Own(side),prior=[...own];
   if(mode==='dead')own[lane]=0;
   if(mode==='destroy')own[lane]=450;
   if(mode==='foreign')side.ps[cross]={until:20,pct:.25};
   side.abil[0].cd=other.abil[0].cd=0;if(mode==='blocked')side.abil[0].cd=7;
   const errors=window.__arenaForgeTickErrors||0;
   const cast=af327Cast(0,lane,.5,side),event=side.events.filter(x=>x.sp).at(-1);
   if(mode==='both')af327Cast(0,(lane+2)%3,.5,other);
   if(mode==='meteor')af327Cast(0,lane,team==='ally'?.08:.92,other);
   g={cross,foe,team,lane,mode,side,other,tracked:units0,errors,i:0,render:true,event,mixedEvent:other.events.find(x=>x.sp),shell:[]};
   mesh=[];oldPortals=[];labels=[];layer=atlas=failCount=0;draw(.016);last=performance.now();lastPresentedFrame=last;stop();
   return {cast,W,H,low:LOW_POWER_DEVICE,real:typeof afV310CycloneDraw==='function',sp:side.abil[0].sp.id,prior};
  },
  step(full=false){
   const i=g.i++;g.render=full||i<=28||i%11===0;mesh=[];oldPortals=[];labels=[];atlas=layer=failCount=0;enemyClock=eventClock=0;af327E.think=af327E.laneThink=1e6;
   Object.assign(af222Fps,{last:0,ema:16,low:0,lvl:0});
   function siege(l,damage){
    const side=g.side,factor=(g.team==='ally'?af327PortalFactor(l):af327EnemyPortalFactor(l))*(+window.__AF36PortalScale||1);
    const hp=af327Own(side),before=hp[l],n=af265ShellPortal({team:g.foe,lane:l,atX:g.foe==='ally'?.965:.035,damage,portalOnly:true});
    g.shell.push([i,l,before,hp[l],n,factor,af310PortalAmount(Math.round(damage*factor)),HEROIC_PORTAL_DAMAGE_SCALE]);
   }
   if(playing&&i===23&&!['dead','meteor'].includes(g.mode))siege(g.lane,g.mode==='destroy'?120:20);
   if(playing&&i===41&&['preview','both','plain','blocked','foreign'].includes(g.mode))siege(g.cross,20);
   if(playing&&i===72&&g.mode==='refresh'){g.side.abil[0].cd=0;af327Cast(0,g.lane,.5,g.side);}
   if(playing&&i===35&&g.mode==='replace')g.side.ps[g.lane]={until:elapsed+3,pct:.18};
   if(playing){tick(last+40);stop();}else if(g.render)draw(.016);
   const ev=x=>x?[x.sp.id,x.side.team,x.lane,x.t0,x.t1,x.done,x.dealt,x.hits]:null;
   const snapshot=s=>[...Array(3)].map((_,l)=>[s.ps[l]?{...s.ps[l]}:null,s.reflect?.[l]?{...s.reflect[l]}:null]);
   const eligible=[af327S,af327E].flatMap((s,k)=>Array.from({length:3},(_,l)=>{
    const q=s.ps[l],h=af327Own(s)[l],geom=afPortalGeom(k,l);
    return !q||q.until<=elapsed||h<=0?null:[k===1,l,geom.cx,geom.cy,geom.base,q._afxId??null,q._afxStart??null];
   }).filter(Boolean));
   return {now:elapsed,playing,render:g.render,mesh,layer,atlas,failCount,oldPortals,labels,eligible,
    states:[snapshot(af327S),snapshot(af327E)],casts:[ev(g.event),ev(g.mixedEvent)],
    hp:g.tracked.map(u=>u.hp),pos:g.tracked.map(u=>[u.x,u.lane,u.hitFlash||0,u.stunUntil||0]),
    cd:[af327S.abil[0].cd,af327E.abil[0].cd],shell:g.shell.map(x=>[...x]),reflected:[af327S.reflected||0,af327E.reflected||0],
    portal:[allySharedHP,enemySharedHP],lanes:[[...allyTowerHP],[...enemyHP]],errors:(window.__arenaForgeTickErrors||0)-g.errors};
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
scenarios.push(['ally',1,4,740,'preview'],['enemy',2,7,800,'preview'],['ally',0,7,800,'both'],['enemy',1,7,740,'both'],
 ['ally',1,1,800,'dead'],['enemy',1,7,740,'dead'],['ally',0,7,740,'foreign'],['ally',2,1,800,'foreign'],
 ['enemy',2,4,800,'replace'],['ally',1,1,740,'empty'],['enemy',1,4,800,'blocked'],['ally',1,4,740,'meteor'],
 ['enemy',2,7,740,'refresh'],['ally',2,1,800,'destroy']);
const rows=[];
for(const [team,lane,lv,width,mode] of scenarios.sort((a,b)=>a[3]-b[3])){
 const key=[team,lane,lv,width,mode].join('-');
 if(process.env.ONLY&&!new RegExp(process.env.ONLY).test(key))continue;
 await p.setViewportSize({width,height:360});await p.waitForFunction(w=>innerWidth===w&&dotQA.layoutWidth()===w,width);
 const pre=await p.evaluate(a=>dotQA.setup(...a),[team,lane,lv,mode]);
 assert.equal(pre.low,low);assert.equal(pre.W,width);assert.equal(pre.cast,!['blocked','dead'].includes(mode));assert.equal(pre.real,changed);
 const shots=record&&mode==='preview'?Array.from({length:29},(_,i)=>i*2):[];
 const n=process.env.QUICK?46:mode==='refresh'?293:mode==='plain'||mode==='preview'?Math.max(66,shots.at(-1)||0):222;
 const LOSS=process.env.LOSS==='1',FAIL=process.env.FAIL==='1';
 const ind=[...new Set([n-1,...shots.filter(i=>i<n),...(LOSS?[23,25,30]:[]),...(FAIL?[22,23]:[])])].sort((a,b)=>a-b);
 let tr=[],idx=0;
 for(const i of ind){
  tr.push(...await p.evaluate(([n,d,s])=>dotQA.steps(n,d,s),[i+1-idx,LOSS||FAIL||process.env.DENSE==='1',shots.includes(i)]));idx=i+1;
  if(shots.includes(i))fs.writeFileSync(path.join(out,key+'-'+String(i).padStart(3,'0')+'.png'),Buffer.from(await p.evaluate(()=>dotQA.frame()),'base64'));
  if(LOSS&&i===23){assert.ok(await p.evaluate(()=>dotQA.lose()));await p.waitForFunction(()=>dotQA.gone());}
  if(LOSS&&i===25){await p.evaluate(()=>dotQA.restore());await p.waitForFunction(()=>dotQA.restored());}
  if(FAIL&&i===22)await p.evaluate(()=>dotQA.copyFail());
 }
 const last=tr.at(-1),k=team==='ally'?0:1,first=tr.find(r=>r.casts[0]?.[5]);
 assert.ok(tr.every(r=>!r.errors&&r.layer<=1),key);
 if(pre.cast){
   assert.ok(first,key);
   const allowed=lv>=7?[0,1,2]:[lane];
   for(const i of [0,1,2]){
    const [p,x]=first.states[k][i];
    if(allowed.includes(i)){
     assert.deepEqual(p,{until:first.now+8,pct:.5,_afxId:'va_cyclone',_afxStart:first.now},key);
     assert.equal(!!x,lv>=4,key);if(x)assert.equal(x.pct,.3,key);
    }else assert.ok(!p||p._afxId!=='va_cyclone',key);
   }
   const shell=last.shell[0];
   if(shell){assert.equal(shell[4],Math.min(shell[2],shell[6]),key);assert.equal(shell[1],lane,key);}
   if(shell&&lv>=4&&mode!=='empty'){
    assert.ok(last.reflected[k]>0&&last.hp[0]<700&&last.hp[1]<700&&last.hp[2]===700,key+JSON.stringify({r:last.reflected,hp:last.hp}));
   }else assert.equal(last.reflected[k],0,key);
   if(mode==='meteor')assert.ok(last.portal[k]<pre.prior[0],key+' meteor actually hit');
   if(!process.env.QUICK&&['replace','destroy'].includes(mode))assert.ok(tr.some(r=>(mode==='destroy'?r.portal[k]===0:r.now>=11.44)&&!r.eligible.some(a=>a[0]===(k===1)&&a[1]===lane&&a[5]==='va_cyclone')),key);
   if(!process.env.QUICK&&mode==='refresh')assert.ok(tr.some(r=>(r.states[k][lane][0]?._afxStart||0)>first.now),key);
 }else assert.ok(!first,key);
 for(const [i,r] of tr.entries())if(r.render&&r.playing){
  const target=r.eligible.filter(a=>a[5]==='va_cyclone'&&r.now-a[6]>=.22);
  const bad=!!process.env.NOGL||LOSS&&i>23&&i<=25||FAIL&&i>22;
  assert.equal(r.mesh.length,changed&&(!bad||FAIL&&i===23)?target.length:0,JSON.stringify({key,i,target,mesh:r.mesh}));
  assert.equal(r.labels.length,r.eligible.length,key+' legacy status text');
  assert.equal(r.oldPortals.length,changed&&!bad?r.eligible.length-target.length:r.eligible.length,JSON.stringify({key,i,bad,target,old:r.oldPortals}));
  for(const [side,x,y,X,Y,n] of r.mesh){
   assert.ok(Math.abs(x-X)<.001&&Math.abs(Y-y-1.25)<.001&&n===(low?364:622),key+JSON.stringify({side,x,y,X,Y,n}));
  }
  if(r.mesh.length&&!bad)assert.equal(r.layer,1,key);
 }
 if(FAIL){const r=tr[23];assert.ok(r.failCount===1&&r.mesh.length&&r.layer===0,JSON.stringify(r));}
 rows.push({key,pre,trace:tr});fs.writeFileSync(path.join(out,'result.json'),JSON.stringify({low,rows}));
 console.log(key,JSON.stringify({shell:last.shell,reflected:last.reflected,portal:last.portal,mesh:tr.reduce((s,x)=>s+x.mesh.length,0),atlas:tr.reduce((s,x)=>s+x.atlas,0)}));
}
assert.ok(rows.length);assert.deepEqual(errors,[]);
 } finally{if(b)await b.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
