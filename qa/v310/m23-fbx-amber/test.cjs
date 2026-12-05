'use strict';
const fs=require('fs'),{createServer}=require('http'),{chromium}=require('playwright'),A=require('assert/strict');
const [file,out]=process.argv.slice(2);fs.mkdirSync(out,{recursive:true});
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const low=process.env.LITE==='1';
const orig=fs.readFileSync(file,'utf8');A.equal(orig.split(marker).length,2);
const insert=`
window.M23Test=(()=>{
 const ID='afn_kehribar_sovalye';let g;
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};
 function unit(heroType,team,lane,x,uid){
  const s=heroStats(heroType),maxHp=10000;
  return {uid,heroType,team,lane,x,hp:maxHp,maxHp,atk:s.atk,speed:0,cd:1e6,attackPeriod:s.period,mass:s.mass,power:s.power,level:s.level,phase:0,isHero:false,isRoster:true,showLabelUntil:0,spawnedAt:elapsed,dots:{},facingDir:team==='ally'?1:-1};
 }
 let vfx=[];
 if(typeof afM23Amber==='function'){
  const f=afM23Amber;afM23Amber=function(a,b){const z=f(a,b),m=afM23Marks.get(a);if(z&&m&&g&&!vfx.some(r=>r.id===a.id))vfx.push({id:a.id,k:m.open?'open':m.cut?'counter':'block',t:a.t0});return z;}
 }
 const base=af285CoverDamage;
 af285CoverDamage=function(att,tgt,d,k){const b=base(att,tgt,d,k);if(g&&tgt===g.t&&b!==d)g.routed.push([elapsed,d,b,k]);return b};
 return {
  start(){af285Lite=()=>${low};window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;try{startGame('arena')}finally{window.__AFPQueueFallbackBypass=false;window.__afVsPass=false}stop();return playing},
  ready(){draw(.016);return !!battlefieldCacheCanvas&&!!battlefieldCacheKey&&window.__AFPBattleSceneFrameReady===true;},
  set(team,lane,variant){
   stop();playing=true;battlePaused=false;gameMode='arena';gameSpeed=1;elapsed=10;enemyClock=0;eventClock=0;af330State=0x310008;
   let seed=0x310008;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
   af285ResetBattleEffects();af323Shots=[];af323Resolved=[];shots=[];particles=[];combatTexts=[];fallenUnits=[];
   const dir=team==='ally'?1:-1,x=team==='ally'?.38:.62,foe=team==='ally'?'enemy':'ally';
   const u=unit(ID,team,lane,x,1),t=unit('af37_kilicli_asker',team,lane,x-dir*.045,2),e=unit('af37_kilicli_asker',foe,lane,x+dir*.050,3);
   t.hp-=400;
   vfx=[];units=[u,t,e];g={u,t,e,variant,routed:[],hits:[],expires:null};last=performance.now();lastPresentedFrame=last;draw(.016);
  },
  tick(){
   stop();enemyClock=0;eventClock=0;tick(last+40);stop();
   const {u,t,e,variant}=g;
   if(t._af285CoverUntil>0&&g.expires===null)g.expires=t._af285CoverUntil;
   const age=g.expires===null?-10:elapsed-(g.expires-2.8);
   const times=variant==='spell'?[.08]:[.08,.29,1.16,2.86];
   if(g.hits.length<times.length&&age>=times[g.hits.length]){
    const hp=[u.hp,t.hp,e.hp],k=variant==='spell'?'spell':'hit';
    const hit=af327DealDamage(t,100,{source:e,kind:k,team:e.team});
    g.hits.push({age,hit,k,hp:[u,t,e].map((z,i)=>hp[i]-z.hp)});
    draw(.016);
   }
   return {vfx,pose:window.__afM23Pose?.(u,elapsed)?.k??null,t:elapsed,x:u.x,team:u.team,targetX:t.x,covered:t._af285CoverBy===u,expires:g.expires,phase:u._af285S||0,vis:u._vis?.px||0,hits:g.hits,routed:g.routed,errors:window.__arenaForgeTickErrors||0};
  }
 }
})();
`;
(async()=>{
 const server=createServer((q,r)=>{r.setHeader('content-type','text/html; charset=utf-8');r.end(orig.replace(marker,insert+marker))});
 await new Promise(r=>server.listen(0,'127.0.0.1',r)); let browser;
 try{
 const page=await (browser=await chromium.launch({executablePath:process.env.B,args:['--no-sandbox']})).newPage({viewport:{width:740,height:360}}),err=[];
 page.on('pageerror',e=>err.push(e.message));await page.addInitScript(()=>localStorage.setItem('afpFtueOffV1','1'));
 await page.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());await page.goto('http://127.0.0.1:'+server.address().port,{timeout:120000});
 await page.waitForFunction(()=>window.afp309BootReady===true&&!!window.M23Test,{},{timeout:90000});
 const guest=page.locator('button[data-act="guest"]').first();await guest.click();await guest.waitFor({state:'hidden'});
 A.equal(await page.evaluate(()=>window.M23Test.start()),true);await page.waitForFunction(()=>window.M23Test.ready());
 const cases=process.env.QUICK==='1'?[['ally',0,'hit']]:['ally','enemy'].flatMap(team=>[0,1,2].flatMap(lane=>['hit','spell'].map(kind=>[team,lane,kind])));
 const result=[];
 for(const [team,lane,kind] of cases){
  await page.evaluate(([t,l,k])=>window.M23Test.set(t,l,k),[team,lane,kind]);const trace=[];
  const dir=out+'/'+[team,lane,kind].join('-');if(process.env.RECORD==='1')fs.mkdirSync(dir,{recursive:true});
  for(let i=0;i<130;i++){
   const t=await page.evaluate(()=>window.M23Test.tick());trace.push(t);
   if(process.env.RECORD==='1'&&team==='ally'&&lane===0&&kind==='hit'&&i<70){
    fs.writeFileSync(dir+'/'+String(i).padStart(4,'0')+'.jpg',Buffer.from(await page.evaluate(()=>(document.getElementById('gameCanvas')||[...document.querySelectorAll('canvas')].sort((a,b)=>b.width-a.width)[0]).toDataURL('image/jpeg',.91).split(',')[1]),'base64'));
   }
  }
  const t=trace.at(-1),land=trace.find(e=>e.covered);const poses=[...new Set(trace.map(c=>c.pose).filter(Boolean))];const row={team,lane,kind,t,land,poses};
  result.push(row);fs.writeFileSync(out+'/results.json',JSON.stringify(result,null,2));
  A.ok(land);A.ok(Math.abs(Math.abs(land.x-land.targetX)-.036)<1e-6);
  A.equal(t.errors,0);A.deepEqual(err,[]);
  if(kind==='hit'){
   A.equal(t.hits.length,4);A.equal(t.routed.length,3);
   A.ok(t.routed.every(([,a,b])=>Math.abs(b/a-.42)<1e-8));
   A.ok(t.hits[0].hp[2]>0&&t.hits[1].hp[2]===0&&t.hits[2].hp[2]>0);
   A.equal(t.hits[3].hp[0],0);
  }else{A.equal(t.hits[0].hp[0],0);A.equal(t.routed.length,0);}
  if(low){A.deepEqual(poses,[]);A.deepEqual(t.vfx,[]);}
  else if(process.env.CANDIDATE==='1'){
   A.ok(poses.includes('Dodge_Forward'));
   const list=t.vfx.map(v=>v.k).sort();
   if(kind==='spell'){A.deepEqual(list,['open']);}
   else{A.deepEqual(list,['block','counter','counter','open']);A.ok(poses.includes('Sword_Attack')&&poses.includes('Melee_Block_Hit'));}
  }
  console.log(JSON.stringify(row));
 }
 console.log('M23_STOCK_PASS',result.length);
 }finally{await browser?.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1});
