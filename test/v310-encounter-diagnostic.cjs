'use strict';
// Diagnostic only: observes the real combat loop; never substitutes attack() for gameplay.
const assert = require('node:assert/strict');
const {createServer} = require('node:http');
const {readFileSync,writeFileSync,mkdirSync} = require('node:fs');
const path = require('node:path');
const {chromium} = require('playwright');
const out=process.argv[2]||'v310-combat-evidence';
mkdirSync(out,{recursive:true});
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const base=readFileSync(path.resolve(__dirname,'../app/src/main/assets/www/index.html'),'utf8');
assert.equal(base.split(marker).length,2,'combat scope marker must be unique');
// Save actual combat source (inspection only; redact embedded art data).
const scripts = [...base.matchAll(/<script\b[^>]*>[\s\S]*?<\/script\s*>/gi)];
const selected = scripts.filter(m => /data-bundled="afp_motor\.js"/.test(m[0].slice(0,200)) ||
  /\bfunction\s+(?:attack|unitAttackRange|startGame|updateUnits|spawnUnit|tick)\s*\(/.test(m[0]) ||
  (m[0].includes('AF59_SELECTED_IDS')&&m[0].includes('units')));
writeFileSync(path.join(out,'combat-source-inspection.txt'),selected.map(m=>m[0].replace(/[A-Za-z0-9+/=]{1024,}/g,'REDACTED_ASSET')).join('\n\n'));
assert.ok(selected.length,'no source selected');
const probe = `
window.af310EncounterProbe=(()=>{
  let ids=new WeakMap(),next=1, samples=[],active=false,last=-1,moves=0,opposedMoves=0,ordinaryCrossings=[];
  const id=u=>{if(!ids.has(u))ids.set(u,next++);return ids.get(u);};
  // Record ordinary movement at its actual call boundary, not just after a rendered frame.
  const originalMove=moveUnitWithSpacing;
  moveUnitWithSpacing=function(u,delta){
    if(!active||!u||!Number.isFinite(delta))return originalMove.apply(this,arguments);
    const from=u.x,lane=u.lane;
    const excluded=v=>af264Hidden(v)||af264Buried(v)||afp179IsBuried(v)||v._afp177CaptiveBy;
    const rivals=excluded(u)?[]:units.filter(v=>v!==u&&v.hp>0&&v.team!==u.team&&v.lane===lane&&!v.isBarrier&&!excluded(v))
      .map(v=>({id:id(v),x:v.x,type:v.heroType||v.enemyType}));
    const result=originalMove.apply(this,arguments);
    moves++;
    if(rivals.length)opposedMoves++;
    for(const v of rivals){
      if((v.x-from)*(v.x-u.x)<0)
        ordinaryCrossings.push({t:elapsed,id:id(u),type:u.heroType||u.enemyType,lane,from,to:u.x,delta,rival:v});
    }
    return result;
  };
  const capture=()=>{
    if(active&&playing&&elapsed>last){
      last=elapsed;
      samples.push({t:elapsed,units:units.filter(u=>u.hp>0).map(u=>({
        id:id(u),team:u.team,type:u.heroType||u.enemyType||null,lane:u.lane,
        x:u.x,hp:u.hp,range:unitAttackRange(u),target:u._afTgt?id(u._afTgt):null,
        hits:u._afHits||0,boss:!!(u.isBoss||u._af205Boss)
      }))});
    }
    if(active)requestAnimationFrame(capture);
  };
  return {
    start(){samples=[];last=-1;ids=new WeakMap();next=1;moves=0;opposedMoves=0;ordinaryCrossings=[];active=true;
      requestAnimationFrame(capture);},
    beginArena(){window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;try{startGame('arena');}finally{window.__afVsPass=false;}},
    state(){return {playing,elapsed,mode:gameMode,units:units.length};},
    stop(){active=false;return {frames:samples,moves,opposedMoves,ordinaryCrossings};}
  };
})();
`;
const html=base.replace(marker,probe+marker);
async function main(){
  const server=createServer((req,res)=>{
    res.writeHead(200,{'Content-Type':'text/html; charset=utf-8','Cache-Control':'no-store'});
    res.end(html);
  });
  await new Promise(resolve=>server.listen(0,'127.0.0.1',resolve));
  let browser;
  try{
    browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH,args:['--no-sandbox']});
    const page=await browser.newPage({viewport:{width:800,height:360}});
    await page.addInitScript(()=>localStorage.setItem('afpFtueOffV1','1'));
    const errors=[];page.on('pageerror',e=>errors.push(String(e)));
    await page.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
    await page.goto('http://127.0.0.1:'+server.address().port,{waitUntil:'load',timeout:120000});
    await page.waitForFunction(()=>window.afp309BootReady===true&&!!window.af310EncounterProbe,{},{timeout:60000});
    const guest=page.getByText('Misafir olarak oyna',{exact:true});
    if(await guest.count()&&await guest.first().isVisible())await guest.first().click();
    // Use the existing QA-only intro bypass on an isolated guest profile.
    // Never disable enemies or alter the production tutorial.
    await page.evaluate(()=>window.af310EncounterProbe.beginArena());
    await page.waitForFunction(()=>window.af310EncounterProbe.state().playing&&window.af310EncounterProbe.state().mode==='arena',{},{timeout:30000});
    assert.equal(await page.locator('#afpFtue').count(),0,'FTUE still covers combat');
    await page.evaluate(()=>window.af310EncounterProbe.start());
    await page.screenshot({path:path.join(out,'battle-start.png')});
    const commands=[];
    for(let i=0;i<45;i++){
      const lane=i%3;
      const result=await page.evaluate(lane=>{
        const state=AFP.state('ally');
        for(const c of state.sides.ally.hand||[]){
          const r=AFP.command({side:'ally',type:'playCard',cardId:c.id,lane});
          if(r.ok)return {lane,card:c.id,ok:true};
        }
        return {lane,ok:false};
      },lane);
      commands.push(result);
      if(i===10||i===25||i===40)await page.screenshot({path:path.join(out,'battle-'+i+'.png')});
      await page.waitForTimeout(1000);
    }
    const {frames,moves,opposedMoves,ordinaryCrossings}=await page.evaluate(()=>window.af310EncounterProbe.stop());
    const crossings=[], order=new Map(), contacts=new Set(), seen=new Set();
    let encounterFrames=0;
    for(let i=1;i<frames.length;i++){
      const a=frames[i-1],b=frames[i],before=new Map(a.units.map(u=>[u.id,u]));
      let contact=false;
      for(const u of b.units)seen.add(u.team+':'+u.type);
      for(const u of b.units.filter(u=>u.team==='ally')){
        for(const v of b.units.filter(v=>v.team==='enemy'&&v.lane===u.lane)){
          const p=before.get(u.id),q=before.get(v.id);
          if(!p||!q||p.lane!==u.lane||q.lane!==v.lane)continue;
          const key=u.id+':'+v.id+':'+u.lane;
          const old=Math.sign(q.x-p.x),now=Math.sign(v.x-u.x);
          const prior=old||order.get(key)||0;
          if(prior&&now&&prior!==now)crossings.push({t:b.t,ally:u,enemy:v,previous:{ally:p,enemy:q}});
          if(now)order.set(key,now);
          if(Math.abs(u.x-v.x)<=Math.max(u.range,v.range)){contacts.add(key);contact=true;}
        }
      }
      if(contact)encounterFrames++;
    }
    writeFileSync(path.join(out,'trace.json'),JSON.stringify({frames,commands,crossings,errors,moves,opposedMoves,ordinaryCrossings,coverage:{encounterFrames,contactPairs:contacts.size,types:[...seen]}}));
    assert.ok(frames.length>20,'real combat did not run: no usable evidence');
    assert.ok(commands.some(c=>c.ok),'no card played: encounter test inconclusive');
    assert.ok(contacts.size>0,'no opposing units met in attack range');
    assert.ok(opposedMoves>0,'ordinary movement near enemies was not exercised');
    assert.equal(ordinaryCrossings.length,0,'ordinary movement crossed a living opponent');
    assert.deepEqual(errors,[]);
    console.log(JSON.stringify({frames:frames.length,successfulPlays:commands.filter(c=>c.ok).length,crossingCandidates:crossings.length,moves,opposedMoves,ordinaryCrossings:ordinaryCrossings.length,encounterFrames,contactPairs:contacts.size,types:[...seen],
      note:'Crossings require review for legal dash/jump/pass-through abilities; diagnostic is not a fix.'}));
  }finally{await browser?.close();server.close();}
}
main().catch(e=>{console.error(e);process.exitCode=1;});
