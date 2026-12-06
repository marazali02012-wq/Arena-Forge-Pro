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
 const pic=pack.afnew_te_bond?.src,tex=pic?.[0]==='@'?pack[pic.slice(1)]?.src:pic;
 const image=ctx.drawImage,drawGame=draw;
 if(typeof afV310BondDraw==='function'){
  const draw0=afV310BondDraw;
  afV310BondDraw=function(u0,t){
   const yes=draw0(u0,t);
   if(yes&&g){
    const s=afV310RealSpellSurface,{gl,u}=s,m=afV310BondMeshes.get(s),r=afV310BondReceipts.get(u0);
    mesh.push([u0._qaUnit,r.lane,r.x,...gl.getUniform(gl.getParameter(gl.CURRENT_PROGRAM),u.Center),m.count/3]);
   }
   return yes;
  };
 }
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
   gameMode='duel';af330Match.seen.clear();af330Match.log.length=0;af330Match.uid=0;af329Start();af329.think=1e6;af329.lv=mode==='lowlevel'?2:9;
   const make=(t,id,level)=>af332MakeSide(t,'terrin',12,t==='enemy'?{abil:2,lv:12}:null,[id,'te_circle'],{[id]:level,te_circle:1});
   const side=make(team,'te_bond',lv),other=make(foe,'te_bond',lv);
   af327S=team==='ally'?side:other;af327E=team==='enemy'?side:other;af327E.think=af327E.laneThink=1e6;af327E.fx=af327S.fx;af332B={ally:null,enemy:null};
   const type=mode==='floor'?'skeleton_clone':mode==='group'?'af37_orman_okcu':'af37_agir_zirhli',second='af37_kizil_duellocu';
   const types=[type,second,'warrior','guardian','archer','paladin','frostmage','golem','berserker'];
   for(const q of new Set(types))profile.heroLevels[q]=mode==='lowlevel'?2:9;
   const cards=types.map((type,i)=>({id:'test'+i,type}));
   const full=mode==='fullhand'||mode==='fullcap',k=full?af333HandSize():3;
   battleCardMap=Object.fromEntries(cards.map(x=>[x.id,x]));battleHandSlots=cards.slice(0,k).map(x=>x.id);battleDeckQueue=cards.slice(k).map(x=>x.id);battleDiscardPile=[];battleDrawCount=0;
   af329.hand=cards.slice(0,k);af329.queue=cards.slice(k);af329.discard=[];af329.drawAt=[];af329.cd={};
   units=[];gold=enemyEnergy=8;energyCap=enemyEnergyCap=mode==='fullcap'?MAX_BATTLE_ENERGY:8;
   if(mode==='prior-foreign')side.discount=4;
   side.abil[0].cd=other.abil[0].cd=0;side.abil[1].cd=mode==='cd-floor'?2:10;
   if(mode==='blocked')side.abil[0].cd=7;
   const errors=window.__arenaForgeTickErrors||0;
   const point=team==='ally'?.34:.66;
   const own=()=>team==='ally'?gold:enemyEnergy;
   const cap=()=>team==='ally'?energyCap:enemyEnergyCap;
   const hand=()=>team==='ally'?battleHandSlots.length:af329.hand.length;
   const state=()=>[side.discount||0,side.nextMinionLevelCap||0,own(),cap(),hand(),side.abil[1].cd];
   const initial=state();
   const cast=mode==='foreign'?{ok:false}:af330Command({type:'castAbility',side:team,slot:0,lane,x:point,commandId:'test-cast'});
   if(mode==='foreign')side.discount=2;
   if(mode==='dual')af330Command({type:'castAbility',side:foe,slot:0,lane,x:1-point,commandId:'test-dual'});
   const event=side.events.filter(x=>x.sp).at(-1);
   g={foe,team,lane,mode,side,other,errors,i:0,render:true,event,ops:[],state,type,second,point,tracked:[]};
   mesh=[];layer=atlas=failCount=0;draw(.016);last=performance.now();lastPresentedFrame=last;stop();
   return {cast:cast.ok,W,H,low:LOW_POWER_DEVICE,real:typeof afV310BondDraw==='function',sp:side.abil[0].sp.id,
    type,price:energyCost(type),secondPrice:energyCost(second),initial,capMax:MAX_BATTLE_ENERGY};
  },
  step(full=false){
   const i=g.i++;g.render=full||i<=32||i%11===0;mesh=[];atlas=layer=failCount=0;enemyClock=eventClock=0;af327E.think=af327E.laneThink=1e6;af329.think=1e6;
   Object.assign(af222Fps,{last:0,ema:16,low:0,lvl:0});
   const funds=(amount,team=g.team)=>{if(team==='ally')gold=amount;else enemyEnergy=amount;};
   const play=(id,lane,x,side=g.team,cmdId='test-'+i+'-'+side)=>{
    const before=g.state(),beforeU=new Set(units),res=af330Command({type:'playCard',side,lane,x,cardId:'test'+id,commandId:cmdId});
    const fresh=units.filter(u=>!beforeU.has(u));
    for(const u of fresh){u._qaUnit=g.tracked.length+1;g.tracked.push(u);u.speed=0;u.cd=1e6;}
    g.ops.push([i,side,id,res.ok,res.code,before,g.state(),fresh.map(u=>[u._qaUnit,u.level,u.x,u.lane,u.hp,u.maxHp,u.atk]),res.cost??null]);
   };
   if(i===2&&g.mode==='early')play(1,(g.lane+1)%3,g.point);
   if(i===6&&g.mode==='bad-lane')play(0,3,g.point);
   if(i===6&&g.mode==='bad-x')play(0,g.lane,g.point<.48?.88:.12);
   if(i===6&&g.mode==='bad-card')play(99,g.lane,g.point);
   if(i===6&&g.mode==='poor'){funds(0);play(0,g.lane,g.point);funds(8);}
   if(i===4&&g.mode==='refresh'){g.side.abil[0].cd=0;af330Command({type:'castAbility',side:g.team,slot:0,lane:g.lane,x:g.point,commandId:'test-recast'});}
   if(i===8&&g.mode!=='unused')play(0,g.mode==='cross'?(g.lane+1)%3:g.lane,g.point,g.team,'test-paid');
   if(i===9&&g.mode==='duplicate')play(0,g.lane,g.point,g.team,'test-paid');
   if(i===9&&g.mode==='dual')play(0,(g.lane+1)%3,1-g.point,g.foe,'test-paid-other');
   if(i===20&&g.mode!=='unused'&&g.mode!=='early'){funds(8);play(1,(g.lane+2)%3,g.point);}
   if(i===17&&g.mode==='move'&&g.tracked[0])g.tracked[0].x+=g.team==='ally'?.046:-.046;
   if(i===17&&g.mode==='kill'&&g.tracked[0])af327DealDamage(g.tracked[0],20000,{team:g.foe,key:'QA'});
   tick(last+40);stop();
   const ev=x=>x?[x.sp.id,x.side.team,x.lane,x.t0,x.t1,x.done]:null;
   return {now:elapsed,render:g.render,mesh,layer,atlas,failCount,cast:ev(g.event),ops:g.ops.map(x=>[...x]),state:g.state(),
    tracked:g.tracked.map(u=>[u._qaUnit,u.team,u.heroType,u.lane,u.x,u.hp,u.maxHp,u.atk,u.level]),
    portal:[allySharedHP,enemySharedHP],errors:(window.__arenaForgeTickErrors||0)-g.errors};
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
scenarios.push(['ally',1,4,740,'preview'],['enemy',2,7,800,'preview'],['ally',0,7,800,'fullhand'],['enemy',1,7,740,'dual'],
 ['ally',1,4,800,'fullcap'],['enemy',1,7,740,'unused'],['ally',0,7,740,'floor'],['enemy',2,1,800,'floor'],
 ['enemy',2,4,800,'prior-foreign'],['enemy',1,4,800,'blocked'],['ally',1,4,740,'bad-lane'],['enemy',0,4,800,'bad-x'],
 ['ally',2,7,740,'bad-card'],['ally',2,1,800,'kill'],['ally',1,1,740,'move'],['enemy',2,7,800,'poor'],
 ['ally',0,4,740,'group'],['enemy',2,7,800,'group'],['ally',0,1,800,'foreign'],['enemy',0,7,800,'early'],
 ['ally',0,7,740,'cd-floor'],['enemy',2,1,740,'lowlevel'],['ally',1,7,740,'cross'],['enemy',0,7,740,'duplicate'],['ally',2,4,800,'refresh']);
const rows=[];
for(const [team,lane,lv,width,mode] of scenarios.sort((a,b)=>a[3]-b[3])){
 const key=[team,lane,lv,width,mode].join('-');
 if(process.env.ONLY&&!new RegExp(process.env.ONLY).test(key))continue;
 await p.setViewportSize({width,height:360});await p.waitForFunction(w=>innerWidth===w&&dotQA.layoutWidth()===w,width);
 const pre=await p.evaluate(a=>dotQA.setup(...a),[team,lane,lv,mode]);
 assert.equal(pre.low,low);assert.equal(pre.W,width);assert.equal(pre.cast,!['foreign','blocked'].includes(mode));assert.equal(pre.real,changed);
 const shots=record&&mode==='preview'?Array.from({length:25},(_,i)=>i):[];
 const n=process.env.QUICK?29:40,LOSS=process.env.LOSS==='1',FAIL=process.env.FAIL==='1';
 const ind=[...new Set([n-1,...shots.filter(i=>i<n),...(LOSS?[14,16,19]:[]),...(FAIL?[13,14]:[])])].sort((a,b)=>a-b);
 let tr=[],idx=0;
 for(const i of ind){
  tr.push(...await p.evaluate(([n,d,s])=>dotQA.steps(n,d,s),[i+1-idx,LOSS||FAIL||process.env.DENSE==='1',shots.includes(i)]));idx=i+1;
  if(shots.includes(i))fs.writeFileSync(path.join(out,key+'-'+String(i).padStart(3,'0')+'.png'),Buffer.from(await p.evaluate(()=>dotQA.frame()),'base64'));
  if(LOSS&&i===14){assert.ok(await p.evaluate(()=>dotQA.lose()));await p.waitForFunction(()=>dotQA.gone());}
  if(LOSS&&i===16){await p.evaluate(()=>dotQA.restore());await p.waitForFunction(()=>dotQA.restored());}
  if(FAIL&&i===13)await p.evaluate(()=>dotQA.copyFail());
 }
 const last=tr.at(-1),first=tr.find(r=>r.cast?.[5]),play=last.ops.find(x=>x[0]===8&&x[1]===team);
 assert.ok(tr.every(r=>!r.errors&&r.layer<=1),key);assert.deepEqual(last.portal,tr[0].portal,key);
 if(pre.cast){
  assert.ok(first,key);
  assert.deepEqual(first.state.slice(0,2),[mode==='prior-foreign'?4:2,3],key);
  const delta=lv>=7?4:0;
  assert.ok(Math.abs(first.state[5]-Math.max(0,pre.initial[5]-(first.now-10)-delta))<.09,key+' cooldown');
  if(lv>=4&&mode!=='early'){
   const isFull=['fullhand','fullcap'].includes(mode);
   assert.equal(first.state[4],pre.initial[4]+(isFull?0:1),key+' native bonus draw');
   assert.equal(first.state[3],Math.min(pre.capMax,pre.initial[3]+(isFull?1:0)),key+' native energy cap');
  }
 }else assert.ok(!first,key);
 if(mode==='unused')assert.ok(!play&&last.state[0]===2,key);
 else{
  assert.ok(play?.[3]&&play[7].length,key+JSON.stringify(last.ops));
  const paid=play[5][2]-play[6][2];
  const d=mode==='blocked'?0:mode==='prior-foreign'?4:2;
  assert.equal(paid,d?Math.max(1,pre.price-d):pre.price,key+JSON.stringify(play));
  assert.deepEqual(play[6].slice(0,2),[0,0],key);
  if(pre.cast)assert.equal(play[7][0][1],mode==='lowlevel'?2:3,key+' level limit');
  if(mode==='group')assert.ok(play[7].length>1&&play[7].slice(1).every(u=>u[1]>3),key+' native applies cap only to first member');
  if(['poor','bad-card','bad-lane','bad-x'].includes(mode)){
   const fail=last.ops.find(a=>a[0]===6);assert.ok(fail&&!fail[3]&&fail[5][0]===2&&fail[6][0]===2&&!fail[7].length,key);
  }
  if(mode==='duplicate')assert.ok(last.ops.some(x=>x[0]===9&&!x[3]&&x[4]==='duplicate'),key);
  const later=last.ops.find(x=>x[0]===20);
  if(later)assert.ok(later[3]&&later[5][2]-later[6][2]===pre.secondPrice&&later[7][0][1]===(mode==='lowlevel'?2:9),key+' no reuse');
 }
 let ever=0;
 for(const [i,r] of tr.entries())if(r.render){
  const bad=!!process.env.NOGL||LOSS&&i>14&&i<=16||FAIL&&i>13;
  const allowed=changed&&pre.cast&&pre.price>1&&mode!=='prior-foreign'&&(!bad||FAIL&&i===14);
  if(!allowed)assert.equal(r.mesh.length,0,key);
  for(const [id,ln,wx,X,Y,N] of r.mesh){
   const f=r.ops.find(o=>o[7].some(u=>u[0]===id));
   assert.ok(f&&[8,9].includes(f[0])&&f[7][0][0]===id&&f[7][0][2]===wx&&f[7][0][3]===ln&&N===(low?248:576),key+JSON.stringify(r.mesh));
   assert.ok(Math.abs(X-(.08+.84*wx)*width)<.001&&Number.isFinite(Y),key);
  }
  if(r.mesh.length&&!bad)assert.equal(r.layer,1,key);
  ever+=r.mesh.length;
 }
 if(changed&&play&&pre.cast&&pre.price>1&&mode!=='prior-foreign'&&!process.env.NOGL)assert.ok(ever>0,key);
 if(FAIL){const r=tr[14];assert.ok(r.failCount===1&&r.mesh.length&&r.layer===0,JSON.stringify(r));}
 rows.push({key,pre,trace:tr});fs.writeFileSync(path.join(out,'result.json'),JSON.stringify({low,rows}));
 console.log(key,JSON.stringify({state:last.state,ops:last.ops.map(o=>[o[0],o[3],o[5][2]-o[6][2],o[7].map(u=>u[1])]),mesh:ever,atlas:tr.reduce((s,x)=>s+x.atlas,0)}));
}
assert.ok(rows.length);assert.deepEqual(errors,[]);
 } finally{if(b)await b.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
