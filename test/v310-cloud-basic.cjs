'use strict';
// Controlled real-engine M06 baseline; no production changes.
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const {createServer}=require('node:http'),{chromium}=require('playwright');
const [html,out='cloud-basic-evidence',card='afn_bulut_dalgici']=process.argv.slice(2);
fs.mkdirSync(out,{recursive:true});
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const probe=`
window.af310CloudBasicQA=(()=>{
 const id=${JSON.stringify(card)};let g=null;
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};
 const dmg=af323ApplyHit;
 af323ApplyHit=function(u,v,amount,...args){const before=v.hp,ret=dmg.call(this,u,v,amount,...args);
   if(g&&u===g.actor)g.hits.push({uid:v.uid,before,after:v.hp,t:elapsed,amount,actorX:u.x,targetX:v.x,atk:u.atk,lane:v.lane});return ret;};
 function make(card,team,lane,x,uid){
   const s=heroStats(card),hp=uid===1||uid===6?s.hp:10000;
   return {uid,team,lane,x,hp,maxHp:hp,speed:0,mass:s.mass,power:s.power,atk:s.atk,cd:100000,attackPeriod:s.period,
     phase:0,heroType:card,level:s.level,isHero:false,isRoster:true,spawnedAt:elapsed,showLabelUntil:0,
     facingDir:team==='ally'?1:-1,dots:{},_af285R:uid===1?10:Infinity};
 }
 function status(u){return {uid:u.uid,x:u.x,hp:u.hp,dr:u.dr||0,drUntil:u.drUntil||0,absorb:u.absorb||0,absorbUntil:u.absorbUntil||0};}
 return {
  begin(){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;
    try{startGame('arena');}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false;}
    stop();if(!playing)throw Error('no engine');},
  ready(){draw(.016);return !!battlefieldCacheCanvas&&!!battlefieldCacheKey&&window.__AFPBattleSceneFrameReady===true;},
  setup(team,lane){
    stop();playing=true;battlePaused=false;gameMode='arena';gameSpeed=1;elapsed=10;
    let seed=0x310004;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};enemyClock=0;eventClock=0;window.__AFPOnlineContext=null;window.__afSeed=0x310002;af330State=0x310002;
    af285ResetBattleEffects();af323Shots=[];af323Resolved=[];shots=[];particles=[];combatTexts=[];fallenUnits=[];
    const dir=team==='ally'?1:-1,foe=team==='ally'?'enemy':'ally',x=.5;
    units=[];
    const st=heroStats(id);
    if(af214Squad(id))throw Error('cloud must be a single unit');
    const actor=make(id,team,lane,team==='ally'?.25:.75,1);
    actor.speed=dir*st.speed;actor.cd=.2;actor.phase=Math.random()*7;
    units.push(actor);af264Start(actor);
    actor._af285R=Infinity;
    const target=make('af37_kilicli_asker',foe,lane,team==='ally'?.70:.30,2);
    target.hp=10000;target.maxHp=10000;target._af285R=Infinity;
    units.push(target);g={actor,target,hits:[],errors:window.__arenaForgeTickErrors||0};
    last=performance.now();lastPresentedFrame=last;draw(.016);
    return {actor:status(actor),atk:actor.atk,speed:actor.speed,kind:af320Resolve(actor).kind,atlas:window.AFNewMinions.has(id),target:status(target)};
  },
  step(){stop();enemyClock=0;eventClock=0;tick(last+40);stop();
    const u=g.actor,v=u._vis;
    return {t:elapsed,actor:status(u),target:status(g.target),hits:g.hits.slice(),vis:v?{x:v.x,y:v.y,px:v.px}:null,errors:(window.__arenaForgeTickErrors||0)-g.errors};
  },
  end(){stop();g=null;playing=false;}
 };
})();
`;
async function main(){
 const s=fs.readFileSync(html,'utf8');assert.equal(s.split(marker).length,2);
 const pageHtml=s.replace(marker,probe+marker);
 const server=createServer((req,res)=>{res.writeHead(200,{'Content-Type':'text/html; charset=utf-8'});res.end(pageHtml);});
 await new Promise(r=>server.listen(0,'127.0.0.1',r));let browser;const results=[];
 try{
  browser=await chromium.launch({args:['--no-sandbox']});
  const page=await browser.newPage({viewport:{width:740,height:360}}),errors=[];
  page.on('pageerror',e=>errors.push(String(e)));
  await page.addInitScript(()=>localStorage.setItem('afpFtueOffV1','1'));
  await page.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
  await page.goto('http://127.0.0.1:'+server.address().port,{waitUntil:'load',timeout:120000});
  await page.waitForFunction(()=>window.afp309BootReady===true&&!!window.af310CloudBasicQA,{},{timeout:90000});
  const guest=page.locator('button[data-act="guest"]').first();await guest.waitFor({state:'visible'});await guest.click();await guest.waitFor({state:'hidden'});
  await page.evaluate(()=>window.af310CloudBasicQA.begin());await page.waitForFunction(()=>window.af310CloudBasicQA.ready(),{},{timeout:60000});
  for(const [width,lane] of [[740,0],[740,1],[740,2],[800,1]]){
   await page.setViewportSize({width,height:360});
   for(const team of ['ally','enemy']){
    const label=width+'-'+team+'-'+lane,init=await page.evaluate(({team,lane})=>window.af310CloudBasicQA.setup(team,lane),{team,lane});
    await page.waitForFunction(()=>window.af310CloudBasicQA.ready(),{},{timeout:60000});
    const trace=[],seen=new Set();
    const motion=width===740&&lane===1,motionDir=path.join(out,'motion',team);
    if(motion)fs.mkdirSync(motionDir,{recursive:true});
    for(let i=0;i<300;i++){
     const row=await page.evaluate(()=>window.af310CloudBasicQA.step());trace.push(row);
     if(motion&&i%2===0)await page.screenshot({path:path.join(motionDir,String(i).padStart(4,'0')+'.jpg'),type:'jpeg',quality:85,timeout:20000});
     const key=i===0?'start':row.hits.length?'hit-'+Math.min(2,row.hits.length):Math.abs(row.actor.x-init.actor.x)>.04?'walk':null;
     if(key&&!seen.has(key)){seen.add(key);await page.screenshot({path:path.join(out,label+'-'+key+'.png')});}
     if(row.hits.length>=2&&row.hits.every(h=>h.before>h.after))break;
    }
    results.push({label,init,trace,errors:errors.slice()});fs.writeFileSync(path.join(out,'results.json'),JSON.stringify(results,null,2));
   }
  }
  assert.equal(results.length,8);
  for(const r of results){
   const last=r.trace.at(-1);
   assert.ok(Math.abs(r.init.speed)>0&&r.trace.some(x=>Math.abs(x.actor.x-r.init.actor.x)>.04),r.label+' no real walk');
   assert.ok(last.hits.length>=2&&last.hits.every(h=>h.before>h.after),r.label+' no basic hit');
   assert.ok(r.init.kind===card&&r.init.atlas,r.label+' wrong live identity');
   assert.ok(r.trace.some(x=>x.vis&&x.vis.px>0),r.label+' missing renderer');
   assert.ok(r.trace.every(x=>x.errors===0));assert.deepEqual(r.errors,[]);
   console.log('M06_BASIC',r.label,JSON.stringify({init:r.init,hits:last.hits,position:last.actor.x}));
  }
  console.log(card+' basic scenarios passed; visual review required');
 }finally{await browser?.close();server.close();}
}
main().catch(e=>{console.error(e);fs.writeFileSync(path.join(out,'failure.txt'),String(e.stack||e));process.exitCode=1;});
