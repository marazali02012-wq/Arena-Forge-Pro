'use strict';
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const {createServer}=require('node:http'),{chromium}=require('playwright');
const [source,out='sword-death-evidence']=process.argv.slice(2);
fs.mkdirSync(out,{recursive:true});
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';

const probe=`
window.af310SwordDeathQA=(()=>{
 let g=null;let drawn=0;let recorded=null;
 if(typeof af311DrawGrave==='function'){
  const original=af311DrawGrave;
  af311DrawGrave=function(f,x,y,a){drawn++;recorded={x,y,unit:f.graveId};return original(f,x,y,a);};
 }
 const id='af37_kilicli_asker';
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
    stop();drawn=0;recorded=null;playing=true;battlePaused=false;gameMode='arena';gameSpeed=1;elapsed=10;
    enemyClock=0;eventClock=0;window.__AFPOnlineContext=null;window.__afSeed=0x310001;af330State=0x310001;
    af285ResetBattleEffects();af323Shots=[];af323Resolved=[];shots=[];particles=[];combatTexts=[];fallenUnits=[];units=[];
    const foe=team==='ally'?'enemy':'ally',dir=team==='ally'?1:-1,stats=heroStats(id);
    const victims=af214SpawnSquad(id,team,lane,[.5-dir*.028,.5-dir*.084],stats,stats.level);
    const attackers=af214SpawnSquad(id,foe,lane,[.5+dir*.012,.5+dir*.068],stats,stats.level);
    // Near-death setup only; attacks, removal, fallen renderer and expiry are the real engine.
    for(const u of victims){u.hp=1;u.cd=1e6;u._af285R=Infinity;}
    for(const u of attackers){u.cd=.10;u._af285R=Infinity;}
    g={victims,attackers,hits:[],errors:window.__arenaForgeTickErrors||0,team,lane};
    last=performance.now();lastPresentedFrame=last;draw(.016);
    return {victims:victims.map(u=>({hp:u.hp,kind:af320Resolve(u).kind,heroType:u.heroType})),atlas:window.AFNewMinions.has(id)};
  },
  step(){
    stop();enemyClock=0;eventClock=0;tick(last+40);stop();
    return {drawn,recorded,t:elapsed,hits:g.hits.slice(),living:g.victims.filter(v=>units.includes(v)).length,
      fallen:fallenUnits.filter(f=>f.team===g.team&&f.lane===g.lane).map(f=>({heroType:f.heroType,kind:f.ref?.kind,life:f.life,max:f.max,facing:f.facingDir})),
      errors:(window.__arenaForgeTickErrors||0)-g.errors};
  },
  fallback(){
   stop();const old=drawAF342ArenaArt;drawAF342ArenaArt=()=>false;
   battlefieldCacheCanvas=null;battlefieldCacheKey='';window.__AFPBattleSceneFrameReady=false;
   stage.classList.add('afp-entry-wait');
   try{draw(0);const css=getComputedStyle(canvas);return {ready:window.__AFPBattleSceneFrameReady,visibility:css.visibility,opacity:css.opacity,opaque:ctx.getImageData(Math.round(canvas.width*.25),Math.round(canvas.height*.1),1,1).data[3]};}
   finally{drawAF342ArenaArt=old;}
  },
  stress(){
   stop();units=[];fallenUnits=[];elapsed=30;draw(0);AFX.clear();
   const id='af37_kilicli_asker',stats=heroStats(id),a=af214SpawnSquad(id,'ally',0,[.38],stats,stats.level)[0];
   const victims=Array.from({length:30},(_,i)=>af214SpawnSquad(id,'enemy',i%3,[.46+i*.012],stats,stats.level)[0]);
   units=[a,...victims];draw(0);AFX.clear();AFX.draw(0);elapsed+=1;AFX.draw(0);
   for(const u of victims)AFX.hit(a,u,false);
   return {...AFX.stats(),unitCount:units.length,low:LOW_POWER_DEVICE};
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
  browser=await chromium.launch({executablePath:process.env.CHROMIUM||'/usr/bin/chromium',args:['--no-sandbox']});
  const page=await browser.newPage({viewport:{width:740,height:360}}),errors=[];
  page.on('pageerror',e=>errors.push(String(e)));
  await page.addInitScript(()=>localStorage.setItem('afpFtueOffV1','1'));
  await page.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
  await page.goto('http://127.0.0.1:'+server.address().port+'/',{waitUntil:'load',timeout:120000});
  await page.waitForFunction(()=>window.afp309BootReady===true&&!!window.af310SwordDeathQA,{},{timeout:90000});
  const guest=page.locator('button[data-act="guest"]').first();await guest.waitFor({state:'visible'});await guest.click();await guest.waitFor({state:'hidden'});
  await page.evaluate(()=>window.af310SwordDeathQA.begin());await page.waitForFunction(()=>window.af310SwordDeathQA.ready(),{},{timeout:60000});
  const checks={fallback:await page.evaluate(()=>window.af310SwordDeathQA.fallback()),
                stress:await page.evaluate(()=>window.af310SwordDeathQA.stress())};
  console.log(JSON.stringify(checks));fs.writeFileSync(path.join(out,'extra.json'),JSON.stringify(checks,null,2));
  assert.equal(checks.fallback.opaque,255);
  if(process.env.EXPECT_GRAVE==='1'){
    assert.equal(checks.fallback.visibility,'visible');assert.equal(checks.fallback.ready,true);
    assert.ok(checks.stress.active<= (checks.stress.low?3:6)&&checks.stress.active>0);
  }
  for(const [width,lane] of [[740,0],[740,1],[740,2],[800,1]]){
   await page.setViewportSize({width,height:360});
   for(const team of ['ally','enemy']){
    const label=width+'-'+team+'-'+lane,trace=[],dir=path.join(out,label);fs.mkdirSync(dir,{recursive:true});
    const init=await page.evaluate(({team,lane})=>window.af310SwordDeathQA.setup(team,lane),{team,lane});
    let seen=false,frame=0;
    await page.screenshot({path:path.join(dir,'before.png')});
    for(let i=0;i<200;i++){
     const r=await page.evaluate(()=>window.af310SwordDeathQA.step());trace.push(r);
     if(r.fallen.length){
       if(!seen||frame<2&&width===740&&lane===1)await page.screenshot({path:path.join(dir,'death-'+String(frame++).padStart(4,'0')+'.png')});
       seen=true;
     }
     if(seen&&r.living===0&&r.fallen.length===0){await page.screenshot({path:path.join(dir,'after.png')});break;}
    }
    const last=trace.at(-1),rec={label,init,trace,errors:errors.slice()};results.push(rec);
    fs.writeFileSync(path.join(out,'results.json'),JSON.stringify(results,null,2));
    assert.ok(last.hits.length>=2,label+' missing real lethal hits');
    if(process.env.EXPECT_GRAVE==='1'){
      assert.ok(last.drawn>0,label+' missing tombstone draw');
      assert.equal(last.recorded.unit,'af37_kilicli_asker');
    }
    assert.equal(last.living,0,label+' surviving victims');
    assert.equal(last.fallen.length,0,label+' fallen not expired');
    assert.ok(seen,label+' no actual fallen object');
    assert.ok(trace.every(r=>r.errors===0&&r.fallen.every(f=>f.heroType==='af37_kilicli_asker'&&init.victims.some(v=>v.kind===f.kind))),label+' wrong death identity or tick error');
    assert.deepEqual(errors,[]);console.log(label,JSON.stringify({hits:last.hits,fallenTicks:trace.filter(r=>r.fallen.length).length,atlas:init.atlas,errors}));
   }
  }
  assert.equal(results.length,8);await page.evaluate(()=>window.af310SwordDeathQA.end());console.log('V311_DEATH_MECHANICS_PASS');
 }finally{await browser?.close();server.close();}
}
main().catch(e=>{console.error(e);fs.writeFileSync(path.join(out,'failure.txt'),String(e.stack||e));process.exitCode=1;});
