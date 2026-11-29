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
const probe = `
window.af310EncounterProbe=(()=>{
  let ids=new WeakMap(),next=1, samples=[],active=false,last=-1;
  const id=u=>{if(!ids.has(u))ids.set(u,next++);return ids.get(u);};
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
    start(){samples=[];last=-1;ids=new WeakMap();next=1;active=true;
      window.__AFPQueueFallbackBypass=true;startGame('arena');requestAnimationFrame(capture);},
    stop(){active=false;return samples;}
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
    const errors=[];page.on('pageerror',e=>errors.push(String(e)));
    await page.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
    await page.goto('http://127.0.0.1:'+server.address().port,{waitUntil:'load',timeout:120000});
    await page.waitForFunction(()=>window.afp309BootReady===true&&!!window.af310EncounterProbe,{},{timeout:60000});
    const guest=page.getByText('Misafir olarak oyna',{exact:true});
    if(await guest.count()&&await guest.first().isVisible())await guest.first().click();
    await page.evaluate(()=>window.af310EncounterProbe.start());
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
    const frames=await page.evaluate(()=>window.af310EncounterProbe.stop());
    const crossings=[];
    for(let i=1;i<frames.length;i++){
      const a=frames[i-1],b=frames[i],before=new Map(a.units.map(u=>[u.id,u]));
      for(const u of b.units.filter(u=>u.team==='ally')){
        for(const v of b.units.filter(v=>v.team==='enemy'&&v.lane===u.lane)){
          const p=before.get(u.id),q=before.get(v.id);
          if(!p||!q||p.lane!==u.lane||q.lane!==v.lane)continue;
          if(p.x<q.x&&u.x>v.x||p.x>q.x&&u.x<v.x)
            crossings.push({t:b.t,ally:u,enemy:v,previous:{ally:p,enemy:q}});
        }
      }
    }
    writeFileSync(path.join(out,'trace.json'),JSON.stringify({frames,commands,crossings,errors}));
    assert.ok(frames.length>20,'real combat did not run: no usable evidence');
    assert.ok(commands.some(c=>c.ok),'no card played: encounter test inconclusive');
    assert.deepEqual(errors,[]);
    console.log(JSON.stringify({frames:frames.length,successfulPlays:commands.filter(c=>c.ok).length,crossingCandidates:crossings.length,
      note:'Crossings require review for legal dash/jump/pass-through abilities; diagnostic is not a fix.'}));
  }finally{await browser?.close();server.close();}
}
main().catch(e=>{console.error(e);process.exitCode=1;});
