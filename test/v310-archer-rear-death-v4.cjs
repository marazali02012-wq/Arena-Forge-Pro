'use strict';
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const {createServer}=require('node:http'),{chromium}=require('playwright');
const [source,out='archer-death-evidence']=process.argv.slice(2);
fs.mkdirSync(out,{recursive:true});
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';

const probe=`
window.af310ArcherDeathQA=(()=>{
 let g=null;const id='af37_orman_okcu';
 const originalHit=af323ApplyHit;
 af323ApplyHit=function(u,v,...args){
   const before=v.hp,ret=originalHit.call(this,u,v,...args);
   if(g&&g.attackers.includes(u)&&g.victims.includes(v)&&before>v.hp)
      g.hits.push({time:elapsed,attacker:u.heroType,target:v.heroType,before,after:v.hp});
   return ret;
 };
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};
 return {
  begin(){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;
    try{startGame('arena');}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false;}
    stop();if(!playing)throw Error('no engine');},
  ready(){draw(.016);return !!battlefieldCacheCanvas&&!!battlefieldCacheKey&&window.__AFPBattleSceneFrameReady===true;},
  setup(team,lane){
    stop();playing=true;battlePaused=false;gameMode='arena';gameSpeed=1;elapsed=10;
    let seed=0x310003;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
    enemyClock=0;eventClock=0;window.__AFPOnlineContext=null;window.__afSeed=0x310001;af330State=0x310001;
    af285ResetBattleEffects();af323Shots=[];af323Resolved=[];shots=[];particles=[];combatTexts=[];fallenUnits=[];units=[];
    const foe=team==='ally'?'enemy':'ally',dir=team==='ally'?1:-1,stats=heroStats(id);
    const victims=af214SpawnSquad(id,team,lane,[.5-dir*.075,.5-dir*.028],stats,stats.level);
    const ss=heroStats('af37_kilicli_asker');
    const attackers=af214SpawnSquad('af37_kilicli_asker',foe,lane,[.5+dir*.012,.5+dir*.068],ss,ss.level);
    // Near-death setup only; attacks, removal, fallen renderer and expiry are the real engine.
    for(const u of victims){u.hp=u._afSkeletonCloneSide===1?1:20;u.cd=1e6;u._af285R=Infinity;}
    for(const u of attackers){u.cd=.10;u._af285R=Infinity;}
    g={victims,attackers,hits:[],errors:window.__arenaForgeTickErrors||0,team,lane};
    last=performance.now();lastPresentedFrame=last;draw(.016);
    return {victims:victims.map(u=>({hp:u.hp,kind:af320Resolve(u).kind,heroType:u.heroType,side:u._afSkeletonCloneSide})),atlas:window.AFNewMinions.has(id)};
  },
  step(){
    stop();enemyClock=0;eventClock=0;tick(last+40);stop();
    return {t:elapsed,hits:g.hits.slice(),living:g.victims.filter(v=>units.includes(v)).length,
      liveVisual:g.victims.map(v=>({alive:units.includes(v),x:v.x,vis:v._vis?.x??null,side:v._afSkeletonCloneSide,hp:v.hp})),
      fallen:fallenUnits.filter(f=>f.team===g.team&&f.lane===g.lane).map(f=>({heroType:f.heroType,kind:f.ref?.kind,life:f.life,max:f.max,facing:f.facingDir,x:f.x,vis:laneX(f.x+(f._af310VisualDX||0))})),
      errors:(window.__arenaForgeTickErrors||0)-g.errors};
  },
  end(){stop();g=null;playing=false;}
 };
})();
`;
function prepare(p){const s=fs.readFileSync(p,'utf8');assert.equal(s.split(marker).length,2);return s.replace(marker,probe+marker);}

async function main(){
 const html=prepare(source),results=[];
 const server=createServer((req,res)=>{res.writeHead(200,{'Content-Type':'text/html; charset=utf-8'});res.end(html);});
 await new Promise(r=>server.listen(0,'127.0.0.1',r));let browser;
 try{
  browser=await chromium.launch({args:['--no-sandbox']});
  const page=await browser.newPage({viewport:{width:740,height:360}}),errors=[];
  page.on('pageerror',e=>errors.push(String(e)));
  await page.addInitScript(()=>localStorage.setItem('afpFtueOffV1','1'));
  await page.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
  await page.goto('http://127.0.0.1:'+server.address().port+'/',{waitUntil:'load',timeout:120000});
  await page.waitForFunction(()=>window.afp309BootReady===true&&!!window.af310ArcherDeathQA,{},{timeout:90000});
  const guest=page.locator('button[data-act="guest"]').first();await guest.waitFor({state:'visible'});await guest.click();await guest.waitFor({state:'hidden'});
  await page.evaluate(()=>window.af310ArcherDeathQA.begin());await page.waitForFunction(()=>window.af310ArcherDeathQA.ready(),{},{timeout:60000});
  for(const [width,lane] of [[740,0],[740,1],[740,2],[800,1]]){
   await page.setViewportSize({width,height:360});
   for(const team of ['ally','enemy']){
    const label=width+'-'+team+'-'+lane,trace=[],dir=path.join(out,label);fs.mkdirSync(dir,{recursive:true});
    const init=await page.evaluate(({team,lane})=>window.af310ArcherDeathQA.setup(team,lane),{team,lane});
    let seen=false,frame=0;
    await page.screenshot({path:path.join(dir,'before.png')});
    for(let i=0;i<200;i++){
     const r=await page.evaluate(()=>window.af310ArcherDeathQA.step());trace.push(r);
     if(r.fallen.length){
       if(!seen||width===740&&lane===1)await page.screenshot({path:path.join(dir,'death-'+String(frame++).padStart(4,'0')+'.png')});
       seen=true;
     }
     if(seen&&r.living===0&&r.fallen.length===0){await page.screenshot({path:path.join(dir,'after.png')});break;}
    }
    const last=trace.at(-1),rec={label,init,trace,errors:errors.slice()};results.push(rec);
    fs.writeFileSync(path.join(out,'results.json'),JSON.stringify(results,null,2));
    assert.ok(last.hits.filter(h=>h.after===0).length>=2,label+' missing real lethal hits');
    const first=trace.find(r=>r.living===1);assert.ok(first&&first.liveVisual.some(v=>v.side===-1&&v.alive)&&first.liveVisual.some(v=>v.side===1&&!v.alive),label+' rear-first fixture not achieved');
    assert.equal(last.living,0,label+' surviving victims');
    assert.equal(last.fallen.length,0,label+' fallen not expired');
    assert.ok(seen,label+' no actual fallen object');
    assert.ok(trace.every(r=>r.errors===0&&r.fallen.every(f=>f.heroType==='af37_orman_okcu'&&init.victims.some(v=>v.kind===f.kind))),label+' wrong death identity or tick error');
    assert.deepEqual(errors,[]);console.log(label,JSON.stringify({hits:last.hits,fallenTicks:trace.filter(r=>r.fallen.length).length,atlas:init.atlas,errors}));
   }
  }
  assert.equal(results.length,8);await page.evaluate(()=>window.af310ArcherDeathQA.end());console.log('ARCHER_DEATH_MECHANICS_PASS; visual review required');
 }finally{await browser?.close();server.close();}
}
main().catch(e=>{console.error(e);fs.writeFileSync(path.join(out,'failure.txt'),String(e.stack||e));process.exitCode=1;});
