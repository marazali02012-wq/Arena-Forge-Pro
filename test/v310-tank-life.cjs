'use strict';
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const {createServer}=require('node:http'),{chromium}=require('playwright');
const [source,out='tank-life-evidence']=process.argv.slice(2);
fs.mkdirSync(out,{recursive:true});
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';

const probe=`
window.af310TankLifeQA=(()=>{
 let g=null;const id='af37_agir_zirhli';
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
  setup(team,lane,mode){
    stop();playing=true;battlePaused=false;gameMode='arena';gameSpeed=1;elapsed=10;
    enemyClock=0;eventClock=0;window.__AFPOnlineContext=null;window.__afSeed=0x310001;af330State=0x310001;
    af285ResetBattleEffects();af323Shots=[];af323Resolved=[];shots=[];particles=[];combatTexts=[];fallenUnits=[];units=[];
    const foe=team==='ally'?'enemy':'ally',dir=team==='ally'?1:-1,stats=heroStats(id);
    const walking=mode==='walk', tankTeam=walking?foe:team, swordTeam=walking?team:foe;
    // Tank is a single unit, not an AF214_SQUADS member. Use the original
    // single-unit spawn fields, keeping real stats and normal initialization.
    if(af214Squad(id)!==null)throw Error('unexpected tank group definition');
    const u={team:tankTeam,lane,x:walking?.5+dir*.24:.5-dir*.028,hp:stats.hp,maxHp:stats.hp,speed:(tankTeam==='ally'?1:-1)*stats.speed,mass:stats.mass,power:stats.power,atk:stats.atk,cd:.2,attackPeriod:stats.period,phase:Math.random()*7,heroType:id,level:stats.level,isHero:false,isRoster:true,spawnedAt:elapsed,showLabelUntil:elapsed+1.15,facingDir:tankTeam==='ally'?1:-1};
    units.push(u);af264Start(u);if(tankTeam==='ally')af332OnAllySpawn(u);
    const tank=[u];
    const ss=heroStats('af37_kilicli_asker');
    const sword=af214SpawnSquad('af37_kilicli_asker',swordTeam,lane,walking?[.5-dir*.12,.5-dir*.16]:[.5+dir*.012,.5+dir*.068],ss,ss.level);
    if(tank.length!==1||sword.length!==2)throw Error('unexpected squad size');
    const victims=walking?sword:tank,attackers=walking?tank:sword;
    // Near-death setup only; attacks, removal, fallen renderer and expiry are the real engine.
    for(const u of victims){u.hp=walking?10000:1;u.cd=1e6;u._af285R=Infinity;if(walking){u.maxHp=10000;u.speed=0;}}
    for(const u of attackers){u.cd=.10;u._af285R=Infinity;}
    g={victims,attackers,hits:[],mode,errors:window.__arenaForgeTickErrors||0,team,lane};
    last=performance.now();lastPresentedFrame=last;draw(.016);
    return {victims:victims.map(u=>({hp:u.hp,kind:af320Resolve(u).kind,heroType:u.heroType})),atlas:window.AFNewMinions.has(id),startX:attackers[0].x};
  },
  step(){
    stop();enemyClock=0;eventClock=0;tick(last+40);stop();
    return {t:elapsed,hits:g.hits.slice(),attackerX:g.attackers[0].x,living:g.victims.filter(v=>units.includes(v)).length,
      fallen:fallenUnits.filter(f=>f.team===g.team&&f.lane===g.lane).map(f=>({heroType:f.heroType,kind:f.ref?.kind,life:f.life,max:f.max,facing:f.facingDir})),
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
  await page.waitForFunction(()=>window.afp309BootReady===true&&!!window.af310TankLifeQA,{},{timeout:90000});
  const guest=page.locator('button[data-act="guest"]').first();await guest.waitFor({state:'visible'});await guest.click();await guest.waitFor({state:'hidden'});
  await page.evaluate(()=>window.af310TankLifeQA.begin());await page.waitForFunction(()=>window.af310TankLifeQA.ready(),{},{timeout:60000});
  for(const [width,lane] of [[740,0],[740,1],[740,2],[800,1]]){
   await page.setViewportSize({width,height:360});
   for(const team of ['ally','enemy'])for(const mode of ['walk','death']){
    const label=mode+'-'+width+'-'+team+'-'+lane,trace=[],dir=path.join(out,label);fs.mkdirSync(dir,{recursive:true});
    const init=await page.evaluate(({team,lane,mode})=>window.af310TankLifeQA.setup(team,lane,mode),{team,lane,mode});
    let seen=false,frame=0;
    await page.screenshot({path:path.join(dir,'before.png')});
    for(let i=0;i<200;i++){
     const r=await page.evaluate(()=>window.af310TankLifeQA.step());trace.push(r);
     if(mode==='walk'){
       if(width===740&&lane===1)await page.screenshot({path:path.join(dir,'walk-'+String(i).padStart(4,'0')+'.jpg'),type:'jpeg',quality:85});
       if(r.hits.length){await page.screenshot({path:path.join(dir,'hit.png')});break;}
       continue;
     }
     if(r.fallen.length){
       if(!seen||width===740&&lane===1)await page.screenshot({path:path.join(dir,'death-'+String(frame++).padStart(4,'0')+'.png')});
       seen=true;
     }
     if(seen&&r.living===0&&r.fallen.length===0){await page.screenshot({path:path.join(dir,'after.png')});break;}
    }
    const last=trace.at(-1),rec={label,init,trace,errors:errors.slice()};results.push(rec);
    fs.writeFileSync(path.join(out,'results.json'),JSON.stringify(results,null,2));
    if(mode==='walk'){
      assert.ok(last.hits.length>=1,label+' missing normal tank hit');
      assert.ok(last.hits.every(h=>h.attacker==='af37_agir_zirhli'&&h.target==='af37_kilicli_asker'&&h.before>h.after));
      assert.ok(Math.abs(last.attackerX-init.startX)>.01,label+' tank did not move');
      assert.ok((last.attackerX-init.startX)*(team==='ally'?-1:1)>0,label+' wrong movement direction');
      assert.ok(trace.every(r=>r.errors===0));assert.deepEqual(errors,[]);
      console.log(label,JSON.stringify({hits:last.hits,startX:init.startX,endX:last.attackerX}));continue;
    }
    assert.ok(last.hits.length>=1,label+' missing real lethal hit');
    assert.equal(last.living,0,label+' surviving victims');
    assert.equal(last.fallen.length,0,label+' fallen not expired');
    assert.ok(seen,label+' no actual fallen object');
    assert.ok(trace.every(r=>r.errors===0&&r.fallen.every(f=>f.heroType==='af37_agir_zirhli'&&init.victims.some(v=>v.kind===f.kind))),label+' wrong death identity or tick error');
    assert.deepEqual(errors,[]);console.log(label,JSON.stringify({hits:last.hits,fallenTicks:trace.filter(r=>r.fallen.length).length,atlas:init.atlas,errors}));
   }
  }
  assert.equal(results.length,16);await page.evaluate(()=>window.af310TankLifeQA.end());console.log('TANK_LIFE_MECHANICS_PASS; visual review required');
 }finally{await browser?.close();server.close();}
}
main().catch(e=>{console.error(e);fs.writeFileSync(path.join(out,'failure.txt'),String(e.stack||e));process.exitCode=1;});
