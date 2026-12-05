'use strict';
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const {createServer}=require('node:http'),{chromium}=require('playwright');
const [source,out='evidence']=process.argv.slice(2);
fs.mkdirSync(out,{recursive:true});
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const probe=`
window.afRamEntryQA=(()=>{
 let g=null,painted=[],arts=null,hits=[],parts=[];
 if(typeof afM16Facet==='function'){
  const f=afM16Facet;
  afM16Facet=function(...args){if(g&&args[4]>=0&&args[4]<1)parts.push(args.slice());return f(...args);};
 }
 const stock=af285Dmg;
 af285Dmg=function(u,t,n,...rest){
  const hp=t.hp,result=stock.call(this,u,t,n,...rest);
  if(g&&u===g.u)hits.push({uid:t.uid,raw:n,before:hp,after:t.hp,t:elapsed,x:t.x});
  return result;
 };
 const original=CanvasRenderingContext2D.prototype.drawImage;
 CanvasRenderingContext2D.prototype.drawImage=function(...a){
  if(g&&this===ctx&&a.length===9){
    const im=a[0],w=im.naturalWidth,h=im.naturalHeight;
    const key=w===576&&h===56?'needle':w===656&&h===82?'iron':w===576&&h===72?'swordEntry':w===576&&h===576?'grave':arts?.get(im.src);
    if(key){const m=ctx.getTransform();painted.push({key,frame:a[1]/a[3],w:a[7],h:a[8],dir:Math.sign(m.a),x:m.e,y:m.f});}
  }
  return original.apply(this,a);
 };
 function source(){
   const a=JSON.parse(document.getElementById('afxAssets').textContent).sheets;
   return new Map(['summon_circle','summon_circle_red','dagger_stab'].map(k=>[a[k].src.startsWith('@')?a[a[k].src.slice(1)].src:a[k].src,k]));
 }
 function stop(){if(af316Raf)cancelAnimationFrame(af316Raf);}
 function state(u){return [u.team,u.heroType,u.lane,u.x,u.hp,u.maxHp,u.spawnedAt,u.facingDir||0];}
 return {
  effects(lite){af285Lite=()=>lite;},
  begin(){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;
    try{startGame('arena');}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false;}
    stop();if(!playing)throw Error('no engine');},
  ready(){draw(.016);return !!battlefieldCacheCanvas&&!!battlefieldCacheKey&&window.__AFPBattleSceneFrameReady===true;},
  setup(team,lane,kind){
   stop();playing=true;battlePaused=false;gameMode='duel';gameSpeed=1;elapsed=10;
   window.__AFPOnlineContext=null;window.__afSeed=0x310056;af330State=0x310056;
   let q=0x310056;Math.random=()=>{q=(Math.imul(q,1664525)+1013904223)>>>0;return q/4294967296;};
   enemyClock=0;eventClock=0;af285ResetBattleEffects();af323Shots=[];af323Resolved=[];shots=[];particles=[];combatTexts=[];fallenUnits=[];units=[];
   AFX.clear();arts||=source();
   const type='af37_iskelet_savasci',x=team==='ally'?.34:.66;
   af329Start();
   af329Decide=()=>null;
   if(team==='ally'){
    if(!spawnSelectedHero(type,lane,x))throw Error('ally never placed');
   }else{
    enemyEnergy=10;af329.hand=[{id:'qaCard',type}];af329.cd[type]=0;
    const o=af329Command({type:'playCard',cardId:'qaCard',lane,x,peerLevel:1});
    if(!o.ok)throw Error('enemy never placed '+JSON.stringify(o));
   }
   const u=units.find(v=>v.team===team&&v.heroType===type);
   if(!u)throw Error('no deployed unit');
   u.speed=0;u._af285R=Infinity;
   const dir=team==='ally'?1:-1;
   const target=['grave','miss','behind'].includes(kind);
   const r=Math.max(.045,unitAttackRange(u)+.01), foe=team==='ally'?'enemy':'ally';
   const soldier=(uid,lane,x)=>({uid,team:foe,heroType:'af37_kilicli_asker',lane,x,hp:10000,maxHp:10000,atk:0,speed:0,cd:1000,attackPeriod:1,mass:160,level:1,phase:0,isRoster:true,dots:{},spawnedAt:elapsed,_af285R:Infinity});
   if(target){
    const a=soldier(901,kind==='miss'?(lane+1)%3:lane,u.x+dir*r*(kind==='behind'?-.54:.56));
    const b=soldier(902,lane,u.x+dir*r*(kind==='miss'?2.7:kind==='behind'?.82:1.15));
    units.push(a,b);
   }
   hits=[];
   g={u,kind,errors:window.__arenaForgeTickErrors||0,team,lastHit:null};
   last=performance.now();lastPresentedFrame=last;
   return {unit:state(u),atk:u.atk,r,count:units.length,enemyEnergy,portals:[af327Own(af327S).slice(),af327FoePortal(af327S).slice()]};
  },
  step(){
   stop();painted=[];parts=[];enemyClock=0;eventClock=0;tick(last+40);stop();
   return {t:elapsed,parts:parts.slice(),hits:hits.slice(),fx:af285Fx.filter(e=>e.k==='bone_wall'&&e.card===g.u.heroType).map(e=>[e.id,e.x0,e.t0]),visuals:painted.slice(),units:units.map(state),fallen:fallenUnits.map(f=>[f.heroType,f.graveTile,f.life,f.x]),
     hidden:af264Hidden(g.u),hasArt:!!g.u._vis,stealth:g.u._af264Stealth||0,first:g.u._af264First||0,alive:units.includes(g.u),errors:(window.__arenaForgeTickErrors||0)-g.errors};
  },
  kill(){
    g.lastHit=af327DealDamage(g.u,1e5,{team:g.team==='ally'?'enemy':'ally',kind:'spell',text:false});
    if(g.u.hp>0)throw Error('controlled damage did not reach zero');
  }
 };
})();
`;
async function main(){
 const s=fs.readFileSync(source,'utf8');assert.equal(s.split(marker).length,2);
 const h=s.replace(marker,probe+marker),server=createServer((_,r)=>{r.setHeader('Content-Type','text/html; charset=utf-8');r.end(h);});
 await new Promise(r=>server.listen(0,'127.0.0.1',r));let b;
 try{
  b=await chromium.launch({executablePath:process.env.B,args:['--no-sandbox']});
  const pg=await b.newPage({viewport:{width:740,height:360}}),errors=[];
  pg.on('pageerror',e=>errors.push(String(e)));
  await pg.addInitScript(()=>localStorage.setItem('afpFtueOffV1','1'));
  await pg.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
  await pg.goto('http://127.0.0.1:'+server.address().port,{waitUntil:'load',timeout:120000});
  await pg.waitForFunction(()=>window.afp309BootReady===true&&window.afRamEntryQA,{},{timeout:90000});
  const guest=pg.locator('button[data-act="guest"]').first();await guest.waitFor({state:'visible'});await guest.click();await guest.waitFor({state:'hidden'});
  await pg.evaluate(()=>window.afRamEntryQA.begin());await pg.waitForFunction(()=>window.afRamEntryQA.ready(),{},{timeout:60000});
  const cases=[[740,'ally',1,'entry'],[740,'enemy',1,'entry'],[740,'ally',0,'idle'],[800,'enemy',2,'idle'],[800,'ally',2,'grave'],[740,'enemy',0,'grave'],[740,'ally',1,'miss'],[800,'enemy',2,'miss'],[740,'ally',0,'behind'],[800,'enemy',1,'behind']];
  if(!process.env.NATIVE)await pg.evaluate(flag=>window.afRamEntryQA.effects(flag),process.env.LITE==='1');
  const results=[];
  for(const [w,team,lane,kind] of cases){
   if(process.env.ONE&&kind!=='grave')continue;
   if(process.env.ONE&&results.length)break;
   await pg.setViewportSize({width:w,height:360});
   await pg.evaluate(()=>window.afRamEntryQA.ready());
   const init=await pg.evaluate(a=>window.afRamEntryQA.setup(...a),[team,lane,kind]);
   const trace=[];
   for(let i=0;i<69;i++){
    if(i===17&&['grave','miss','behind'].includes(kind))await pg.evaluate(()=>window.afRamEntryQA.kill());
    trace.push(await pg.evaluate(()=>window.afRamEntryQA.step()));
    if(process.env.RECORD==='1'&&['grave','miss','behind'].includes(kind)&&i>=4&&i<=40){
     const b64=await pg.evaluate(()=>(document.getElementById('gameCanvas')||[...document.querySelectorAll('canvas')].sort((a,b)=>b.width-a.width)[0]).toDataURL('image/jpeg',.92).split(',')[1]);
     const d=path.join(out,'motion',team+'-'+lane+'-'+kind);fs.mkdirSync(d,{recursive:true});fs.writeFileSync(path.join(d,String(i).padStart(4,'0')+'.jpg'),Buffer.from(b64,'base64'));
    }
    if(lane===1&&kind==='entry'&&(i===0||i===9)){
     const x=Math.round(w*(team==='ally'?.32:.67))-130;
     await pg.screenshot({path:path.join(out,team+'-'+i+'.png'),clip:{x,y:55,width:260,height:140}});
    }
   }
   assert.ok(trace.every(x=>!x.hidden&&x.errors===0),kind);
   assert.ok(trace.some(x=>x.visuals.some(o=>o.key==='summon_circle'||o.key==='summon_circle_red')),kind);
   if(['grave','miss','behind'].includes(kind)){
     const hits=trace.at(-1).hits;
     assert.equal(hits.length,kind==='miss'?0:1,JSON.stringify(hits));
     if(hits.length){
      assert.equal(hits[0].uid,901);assert.ok(Math.abs(hits[0].raw-init.atk*.65)<.001);
      assert.equal(hits[0].before-hits[0].after,Math.round(init.atk*.65));
      assert.ok(trace.some(x=>x.fx.length===1));
     }else assert.ok(trace.every(x=>x.fx.length===0));
     const effects=trace.flatMap(x=>x.parts.filter(z=>z[5]===true));
     if(kind==='miss'||process.env.LITE==='1'||process.env.CAND!=='1')assert.equal(effects.length,0);
     else {
       assert.ok(effects.length>=5&&effects.length<=10,JSON.stringify(effects));
       assert.ok(effects.every(e=>e[5]===true&&e[3]===(team==='ally'?1:-1)*(kind==='behind'?-1:1)));
       assert.ok(trace.filter(x=>x.t<hits[0].t).every(x=>x.parts.every(z=>z[5]===false)));
     }
     assert.ok(trace.some(x=>x.fallen.some(r=>r[0]==='af37_iskelet_savasci'))&&!trace.at(-1).alive,kind);
     assert.ok(trace.some(x=>x.visuals.some(o=>o.key==='grave')),kind);
     assert.ok(trace.at(-1).fallen.length===0,kind);
   } else assert.ok(trace.at(-1).alive&&trace.every(x=>x.fallen.length===0),kind);
   results.push({w,team,lane,kind,init,trace});
   fs.writeFileSync(path.join(out,'results.json'),JSON.stringify(results,null,2));
   assert.deepEqual(errors,[]);
   console.log(w,team,lane,kind,trace.flatMap(x=>x.visuals).filter(x=>x.key==='summon_circle'||x.key==='summon_circle_red').length);
  }
  assert.equal(results.length,process.env.ONE?1:10);console.log('M16_DEATH_REAL_PASS');
 }finally{await b?.close();server.close();}
}
main().catch(x=>{console.error(x);process.exitCode=1;});
