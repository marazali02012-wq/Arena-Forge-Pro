'use strict';
// Controlled real-engine baseline, no modifications to the tank.
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const {createServer}=require('node:http'),{chromium}=require('playwright');
const [html,out='tank-evidence']=process.argv.slice(2);
fs.mkdirSync(out,{recursive:true});
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const probe=`
window.af310TankQA=(()=>{
 const id='af37_agir_zirhli';let g=null;
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};
 const dmg=af285Dmg;
 af285Dmg=function(u,v,amount,...args){const before=v.hp,ret=dmg.call(this,u,v,amount,...args);
   if(g&&u===g.actor)g.hits.push({uid:v.uid,before,after:v.hp,t:elapsed,amount});return ret;};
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
    enemyClock=0;eventClock=0;window.__AFPOnlineContext=null;window.__afSeed=0x310002;af330State=0x310002;
    af285ResetBattleEffects();af323Shots=[];af323Resolved=[];shots=[];particles=[];combatTexts=[];fallenUnits=[];
    const dir=team==='ally'?1:-1,foe=team==='ally'?'enemy':'ally',x=.5;
    const actor=make(id,team,lane,x,1);
    const targets=[.032,.050,.069,.080].map((d,i)=>make('af37_kilicli_asker',foe,lane,x+dir*d,i+2));
    const ally=make('af37_kilicli_asker',team,lane,x-dir*.09,6);
    const other=make('af37_kilicli_asker',foe,(lane+1)%3,x+dir*.05,7);
    units=[actor,...targets,ally,other];g={actor,targets,ally,other,hits:[],errors:window.__arenaForgeTickErrors||0};
    last=performance.now();lastPresentedFrame=last;return {actor:status(actor),ally:status(ally),targets:targets.map(status),other:status(other)};
  },
  step(){stop();enemyClock=0;eventClock=0;tick(last+40);stop();
    const u=g.actor,P=af285PoseOf(u),f=af285Fx.find(f=>f.card===id&&f.k==='steel_slam');
    return {t:elapsed,phase:P?.s||0,p:P?.p||0,ward:u._af285Ward||0,
      event:f?{t:f.t0,life:f.life,x0:f.x0,x1:f.x1}:null,hits:g.hits.slice(),actor:status(u),ally:status(g.ally),
      targets:g.targets.map(status),other:status(g.other),errors:(window.__arenaForgeTickErrors||0)-g.errors};
  },
  damageProbe(stage){
    const rows=[];
    for(const v of [g.actor,g.ally]){
      for(const amount of stage==='active'?[5,100,10]:[10]){
        const before=status(v),source=g.targets[0];
        const dealt=af327DealDamage(v,amount,{team:source.team,source,key:source.heroType,kind:'spell'});
        const after=status(v);
        rows.push({uid:v.uid,stage,amount,before,after,dealt,t:elapsed});
      }
    }
    draw(.016);return rows;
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
  await page.waitForFunction(()=>window.afp309BootReady===true&&!!window.af310TankQA,{},{timeout:90000});
  const guest=page.locator('button[data-act="guest"]').first();await guest.waitFor({state:'visible'});await guest.click();await guest.waitFor({state:'hidden'});
  await page.evaluate(()=>window.af310TankQA.begin());await page.waitForFunction(()=>window.af310TankQA.ready(),{},{timeout:60000});
  for(const [width,lane] of [[740,0],[740,1],[740,2],[800,1]]){
   await page.setViewportSize({width,height:360});
   for(const team of ['ally','enemy']){
    const label=width+'-'+team+'-'+lane,init=await page.evaluate(({team,lane})=>window.af310TankQA.setup(team,lane),{team,lane});
    const trace=[],seen=new Set(),probes=[];
    const motion=false,motionDir=path.join(out,'motion',team);
    if(motion)fs.mkdirSync(motionDir,{recursive:true});
    for(let i=0;i<160;i++){
     const row=await page.evaluate(()=>window.af310TankQA.step());trace.push(row);
     if(motion)await page.screenshot({path:path.join(motionDir,String(i).padStart(4,'0')+'.jpg'),type:'jpeg',quality:85,timeout:20000});
     const key=i===0?'start':row.event?'impact':row.ward>row.t?(row.ward-row.t<1?'ward-late':'ward'):row.ward&&row.t>row.ward?'expired':row.phase===1&&row.p>.5?'wind':null;
     if(key&&!seen.has(key)){seen.add(key);await page.screenshot({path:path.join(out,label+'-'+key+'.png')});}
     if(row.event&&row.hits.length===3&&!probes.length){
       probes.push(...await page.evaluate(()=>window.af310TankQA.damageProbe('active')));
       await page.screenshot({path:path.join(out,label+'-shield-hit.png')});
     }
     if(key==='expired'){
       probes.push(...await page.evaluate(()=>window.af310TankQA.damageProbe('expired')));
       await page.screenshot({path:path.join(out,label+'-expired-hit.png')});break;
     }
    }
    results.push({label,init,trace,probes,errors:errors.slice()});fs.writeFileSync(path.join(out,'results.json'),JSON.stringify(results,null,2));
   }
  }
  assert.equal(results.length,8);
  for(const r of results){
   const hit=r.trace.find(x=>x.event&&x.hits.length),last=r.trace.at(-1);
   assert.ok(hit,r.label+' no skill impact');
   assert.equal(hit.hits.length,3,r.label+' expected three target cap');
   assert.ok(hit.hits.every(h=>h.before>h.after&&h.uid>=2&&h.uid<=5),r.label+' invalid damage');
   assert.equal(hit.other.hp,r.init.other.hp);
   assert.equal(hit.actor.dr,.40);assert.equal(hit.ally.dr,.22);
   assert.ok(hit.actor.absorb>0&&hit.ally.absorb>0);
   assert.ok(Math.abs(hit.ward-hit.event.t-4)<1e-6);
   assert.ok(last.t>hit.ward&&last.t>hit.actor.drUntil&&last.t>hit.ally.drUntil);
   assert.equal(r.probes.length,8,r.label+' missing damage probes');
   for(const uid of [1,6]){
     const [small,large,active,expired]=r.probes.filter(p=>p.uid===uid);
     assert.equal(small.dealt,0,r.label+' small damage penetrated shield');
     assert.equal(small.before.hp,small.after.hp);
     assert.ok(small.before.absorb>small.after.absorb&&small.after.absorb>0);
     assert.equal(large.after.absorb,0);
     assert.ok(large.dealt>0&&large.dealt<large.amount);
     assert.equal(large.before.hp-large.after.hp,large.dealt);
     assert.ok(active.dealt>0&&active.dealt<expired.dealt,r.label+' temporary damage reduction not effective');
     assert.ok(expired.t>expired.before.drUntil&&expired.t>expired.before.absorbUntil);
     assert.equal(expired.before.hp-expired.after.hp,expired.dealt);
   }
   assert.ok(r.trace.every(x=>x.errors===0));assert.deepEqual(r.errors,[]);
   console.log(r.label,JSON.stringify({hits:hit.hits,ward:hit.ward,actor:hit.actor,ally:hit.ally,expired:last.t}));
  }
  console.log('TANK_SHIELD_DAMAGE_SINK_PASS; controlled incoming spell probes');
 }finally{await browser?.close();server.close();}
}
main().catch(e=>{console.error(e);fs.writeFileSync(path.join(out,'failure.txt'),String(e.stack||e));process.exitCode=1;});
