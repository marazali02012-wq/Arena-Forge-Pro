'use strict';
// V328 Ajan 4: natural local BOT match with one target minion forced first in the real deck.
// Real deck/hand/energy, real af330Command plays, natural enemy AI, 40 ms engine steps with rendering (tick).
// Captures canvas crops of the target's own units (walk/attack/hurt/death) and per-step tick cost.
// usage: node natural.cjs HTML OUTDIR CARDTYPE [WIDTH] [SEED] [CHROME]
const fs=require('fs'),path=require('path'),{createServer}=require('http'),{chromium}=require('/opt/node-tools/node_modules/playwright');
const [file,outDir,card,width='740',seed='3101',exe='/tmp/chromium']=process.argv.slice(2);
fs.mkdirSync(outDir,{recursive:true});
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const probe=`
window.__mm=(()=>{const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf)};const want=${JSON.stringify(card)};
 let plays=[],ts=0,costs=[],seen=new Map(),deaths=[];
 const keyOf=u=>{if(!u.__v328id)u.__v328id=1+seen.size+deaths.length*0+Math.floor(Math.random()*0);return u.__v328id};
 return {
  launch(seed){let r=seed>>>0;Math.random=()=>{r=(Math.imul(r,1664525)+1013904223)>>>0;return r/4294967296};
   window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;
   profile.unlocked=profile.unlocked||{};profile.unlocked[want]=true;
   const fill=(Array.isArray(preparedDeckTypes)?preparedDeckTypes:[]).filter(t=>t!==want&&isUnlocked(t)).slice(0,10);preparedDeckTypes=[want,...fill];
   try{if(Array.isArray(preparedDeckPresets))preparedDeckPresets[activeDeckPresetIndex]=[...preparedDeckTypes];profile.preparedDeckTypes=[...preparedDeckTypes];}catch(_){}
   try{startGame('arena')}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false}stop();ts=performance.now();last=ts;lastPresentedFrame=ts;
   return {deck:preparedDeckTypes.slice(),hand:battleHandSlots.map(id=>battleCardMap[id]&&battleCardMap[id].type),playing};},
  step(n,every){const caps=[];for(let j=0;j<n&&playing;j++){
    if(j%5===0){const full=battleHandSlots.map(id=>({id,t:battleCardMap[id]&&battleCardMap[id].type})).filter(c=>c.t),hand=full.filter(c=>af334CardCost(c.t,'ally')<=gold+1e-6);
      hand.sort((a,b)=>(b.t===want?1:0)-(a.t===want?1:0));const saving=full.some(h=>h.t===want&&af334CardCost(h.t,'ally')-gold<=2.5);
      for(const c of hand){if(c.t!==want&&saving&&gold<9.5)continue;const lane=[1,0,2][plays.length%3];const rr=af330Command({type:'playCard',side:'ally',cardId:c.id,lane,x:.3});if(rr&&rr.ok!==false){plays.push({t:+elapsed.toFixed(2),type:c.t,lane});break;}}}
    const t0=performance.now();ts+=40;tick(ts);stop();costs.push(performance.now()-t0);
    const mine=units.filter(u=>u.heroType===want&&u.team==='ally');
    for(const u of mine){if(!u.__v328)u.__v328={id:seen.size+1,n:0,born:+elapsed.toFixed(2)};const st=u.__v328;if(!seen.has(st.id))seen.set(st.id,u);
      st.n++;if(st.n%every===0&&u.hp>0){const at=af285At(u.lane,u.x);caps.push({id:st.id,t:+elapsed.toFixed(2),x:at.x,y:at.y,px:at.px,hp:+u.hp.toFixed(1),state:Object.keys(u).filter(k=>/att|anim|hit|hurt|cast|swing|recoil|pose/i.test(k)&&u[k]!=null&&u[k]!==0&&u[k]!==false).slice(0,8).join(',')});}}
    for(const [id,u] of seen){if(!u.__v328dead&&(u.hp<=0||!units.includes(u))){u.__v328dead=1;if(!(u.hp<=0)&&!playing)continue;const at=af285At(u.lane,u.x);deaths.push({id,t:+elapsed.toFixed(2),hp:u.hp});caps.push({id,t:+elapsed.toFixed(2),x:at.x,y:at.y,px:at.px,death:1});}}
    if(caps.length)break;}
   return {caps,elapsed:+elapsed.toFixed(2),playing};},
  keys(){const u=[...seen.values()][0];return u?Object.keys(u):[]},
  result(){const c=costs.slice().sort((a,b)=>a-b),q=p=>+c[Math.min(c.length-1,Math.floor(p*c.length))].toFixed(2);
   return {plays,elapsed:+elapsed.toFixed(2),playing,enemyHP:[...enemyHP],allyTowerHP:[...allyTowerHP],units:seen.size,deaths:deaths.length,
    steps:c.length,tickMs:{p50:q(.5),p95:q(.95),max:q(1)},errors:(window.__arenaForgeTickErrors||0)+(window.__afDrawErrors||0)}}
 };})();`;
(async()=>{
  const src=fs.readFileSync(file,'utf8');if(src.split(marker).length!==2)throw Error('marker');
  const page=src.replace(marker,probe+marker);
  const s=createServer((q,r)=>{r.setHeader('Content-Type','text/html; charset=utf-8');r.end(page)});await new Promise(r=>s.listen(0,'127.0.0.1',r));
  const b=await chromium.launch({executablePath:exe,args:['--no-sandbox','--disable-dev-shm-usage','--disable-gpu','--use-gl=swiftshader','--enable-unsafe-swiftshader']});
  const log={file:path.basename(file),card,width:+width,seed:+seed,captures:[]};
  try{
    const p=await b.newPage({viewport:{width:+width,height:360},deviceScaleFactor:2});const pe=[];
    p.on('pageerror',e=>pe.push(String(e).slice(0,200)));
    await p.addInitScript(()=>{localStorage.setItem('afpFtueOffV1','1');localStorage.setItem('arenaForgeProSettingsV274',JSON.stringify({lowGraphics:false,sound:false,music:false}));});
    await p.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());if(p.routeWebSocket)await p.routeWebSocket(/.*/,w=>w.close());
    await p.goto('http://127.0.0.1:'+s.address().port,{waitUntil:'domcontentloaded',timeout:180000});
    await p.waitForFunction(()=>window.afp309BootReady&&window.__mm,null,{timeout:180000});
    const btn=p.locator('button[data-act="guest"]').first();await btn.waitFor({state:'visible'});await btn.click();await btn.waitFor({state:'hidden'});
    log.launch=await p.evaluate(sd=>__mm.launch(sd),+seed);
    let shots=0;
    for(let k=0;k<3000;k++){
      const st=await p.evaluate(()=>__mm.step(40,3));
      for(const c of st.caps){ if(shots>=260&&!c.death)continue;
        const w=Math.max(96,c.px*2.4),h=Math.max(84,c.px*2.0);
        const clip={x:Math.max(0,c.x-w/2),y:Math.max(0,c.y-h*.78),width:w,height:h};
        const name=`u${c.id}-${c.death?'death':'f'}-t${String(c.t).padStart(6,'0')}.png`;
        await p.screenshot({path:path.join(outDir,name),clip});c.file=name;log.captures.push(c);shots++;
        if(c.death){for(const dt of [6,14]){await p.evaluate(n=>__mm.step(n,999),dt);await p.screenshot({path:path.join(outDir,name.replace('.png',`+${dt}.png`)),clip});}}
      }
      if(!st.playing)break;
    }
    log.unitKeys=await p.evaluate(()=>__mm.keys());
    log.result=await p.evaluate(()=>__mm.result());log.pageErrors=pe;
    await p.screenshot({path:path.join(outDir,'end.png')});
  }finally{fs.writeFileSync(path.join(outDir,'log.json'),JSON.stringify(log,null,1));await b.close();s.close();}
  console.log(JSON.stringify({captures:log.captures.length,result:log.result,pageErrors:(log.pageErrors||[]).length}));
})().catch(e=>{console.error(e);process.exit(1)});
