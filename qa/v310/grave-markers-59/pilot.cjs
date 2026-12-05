'use strict';
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const {createServer}=require('node:http'),{chromium}=require('playwright');
const [source,out='sword-death-evidence']=process.argv.slice(2);
fs.mkdirSync(out,{recursive:true});
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';

const probe=`
window.af310SwordDeathQA=(()=>{
 let g=null;const id='af37_kilicli_asker';
 const originalHit=af323ApplyHit;
 let pending=[],atlasKeys=null;
 const raw=CanvasRenderingContext2D.prototype.drawImage;
 CanvasRenderingContext2D.prototype.drawImage=function(...a){
   if(g&&this===ctx&&a.length===9){
     const im=a[0], w=im.naturalWidth,h=im.naturalHeight, n=atlasKeys?.get(im.src)||null;
     if(n||w===576&&h===72||w===544&&h===68||w===576&&h===576){
      const m=this.getTransform(); pending.push({kind:n||(h===576?'grave':h===72?'new-entry':'new-death'),frame:a[1]/a[3],x:m.e,y:m.f,px:a[7]});
     }
   }
   return raw.apply(this,a);
 };
 function mapAtlas(){
   const e=JSON.parse(document.getElementById('afxAssets').textContent).sheets;
   return new Map(['death_dissolve','death_dissolve_necro','summon_circle','summon_circle_red'].flatMap(k=>{
     let src=e[k]?.src;if(src?.startsWith('@'))src=e[src.slice(1)]?.src;
     return src?[[src,k]]:[];
   }));
 }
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
  setup(team,lane,type){
    stop();playing=true;battlePaused=false;gameMode='arena';gameSpeed=1;elapsed=10;
    enemyClock=0;eventClock=0;window.__AFPOnlineContext=null;window.__afSeed=0x310001;af330State=0x310001;let q=0x310001;Math.random=()=>{q=(Math.imul(q,1664525)+1013904223)>>>0;return q/4294967296;};
    af285ResetBattleEffects();af323Shots=[];af323Resolved=[];shots=[];particles=[];combatTexts=[];fallenUnits=[];units=[];AFX.clear();
    const foe=team==='ally'?'enemy':'ally',dir=team==='ally'?1:-1,stats=heroStats(type);
    const victims=af214SpawnSquad(type,team,lane,[.5-dir*.028,.5-dir*.084,.5-dir*.132],stats,stats.level);
    const attackers=af214SpawnSquad(type,foe,lane,[.5+dir*.012,.5+dir*.068,.5+dir*.115],stats,stats.level);
    if(type!==id){
      victims.splice(1);attackers.splice(1);units=[...victims,...attackers];
      victims[0].x=.5-dir*.007;attackers[0].x=.5+dir*.007;
    }
    // Near-death setup only; attacks, removal, fallen renderer and expiry are the real engine.
    for(const u of victims){u.hp=1;u.cd=1e6;u._af285R=Infinity;}
    for(const u of attackers){u.cd=.45;u._af285R=Infinity;}
    g={victims,attackers,hits:[],errors:window.__arenaForgeTickErrors||0,team,lane};
    atlasKeys||=mapAtlas();pending=[];last=performance.now();lastPresentedFrame=last;draw(.016);
    return {victims:victims.map(u=>({hp:u.hp,kind:af320Resolve(u).kind,heroType:u.heroType})),atlas:window.AFNewMinions.has(type),initialPaint:pending.slice(),units:units.map(u=>[u.team,u.x,u.hp])};
  },
  step(){
    pending=[];stop();enemyClock=0;eventClock=0;tick(last+40);stop();
    return {visuals:pending.slice(),positions:units.map(u=>[u.team,u.x,u.hp]),t:elapsed,hits:g.hits.slice(),living:g.victims.filter(v=>units.includes(v)).length,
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
  browser=await chromium.launch({executablePath:process.env.B,args:['--no-sandbox']});
  const page=await browser.newPage({viewport:{width:740,height:360}}),errors=[];
  page.on('pageerror',e=>errors.push(String(e)));
  await page.addInitScript(()=>localStorage.setItem('afpFtueOffV1','1'));
  await page.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
  await page.goto('http://127.0.0.1:'+server.address().port+'/',{waitUntil:'load',timeout:120000});
  await page.waitForFunction(()=>window.afp309BootReady===true&&!!window.af310SwordDeathQA,{},{timeout:90000});
  const guest=page.locator('button[data-act="guest"]').first();await guest.waitFor({state:'visible'});await guest.click();await guest.waitFor({state:'hidden'});
  await page.evaluate(()=>window.af310SwordDeathQA.begin());await page.waitForFunction(()=>window.af310SwordDeathQA.ready(),{},{timeout:60000});
  for(const [width,lane,team,type] of [[740,1,'ally','af37_kilicli_asker'],[740,0,'enemy','af37_kilicli_asker'],[800,2,'ally','af37_kilicli_asker'],[800,1,'enemy','af37_kilicli_asker'],[740,1,'ally','af37_iskelet_savasci']].filter((x,i)=>process.env.QA_OTHER?i===4:process.env.QA_ONE?i===0:true)){
   await page.setViewportSize({width,height:360});
   const label=width+'-'+team+'-'+lane+'-'+type,trace=[],dir=path.join(out,label);fs.mkdirSync(dir,{recursive:true});
   const init=await page.evaluate(a=>window.af310SwordDeathQA.setup(...a),[team,lane,type]);
   if(lane===1&&type==='af37_kilicli_asker')await page.screenshot({path:path.join(dir,'f000.png'),clip:{x:243,y:65,width:270,height:125}});
   for(let i=1;i<=(type==='af37_kilicli_asker'?52:105);i++){
     const r=await page.evaluate(()=>window.af310SwordDeathQA.step());trace.push(r);
     if(i<=42&&lane===1&&type==='af37_kilicli_asker')await page.screenshot({path:path.join(dir,'f'+String(i).padStart(3,'0')+'.png'),clip:{x:243,y:65,width:270,height:125}});
   }
   const last=trace.at(-1);

   results.push({label,init,trace,errors:errors.slice()});
   fs.writeFileSync(path.join(out,'results.json'),JSON.stringify(results,null,2));
   assert.ok(last.hits.length>=1&&last.living===0&&last.fallen.length===0,label+' death not complete');
   assert.deepEqual(errors,[]);console.log(label,last.hits.length,trace.reduce((s,r)=>s+r.visuals.length,0));
  }
  assert.equal(results.length,process.env.QA_OTHER||process.env.QA_ONE?1:5);await page.evaluate(()=>window.af310SwordDeathQA.end());
 }finally{await browser?.close();server.close();}
}
main().catch(e=>{console.error(e);fs.writeFileSync(path.join(out,'failure.txt'),String(e.stack||e));process.exitCode=1;});
