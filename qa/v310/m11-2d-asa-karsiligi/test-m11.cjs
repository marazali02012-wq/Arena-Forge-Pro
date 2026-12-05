'use strict';
const assert=require('node:assert/strict'),fs=require('node:fs'),{createServer}=require('node:http'),{chromium}=require('playwright');
const [html,out,variant]=process.argv.slice(2),candidate=variant==='try';fs.mkdirSync(out,{recursive:true});
const source=fs.readFileSync(html,'utf8'), mark='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
assert.equal(source.split(mark).length,2);
const probe="window.__staffQA=(()=>{\nconst ID='af37_dovus_ustasi';let g;\nconst stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf)};\nconst ev=af264CombatEvent;\naf264CombatEvent=function(e,u,v,d,k){\n if(g&&e==='damaged'&&(v===g.a||u===g.a))g.hits.push({uid:u.uid,source:v.uid,amount:d,kind:k,x:u.x,from:v.x,t:elapsed,\n   protected:u===g.a&&(u.drUntil||0)>elapsed?u.dr||0:0});\n return ev.call(this,e,u,v,d,k);\n};\nconst delay=af285Delay;\naf285Delay=function(a,b,s){if(g&&a===g.a)g.delays.push([b.uid,s,elapsed,b.hp]);return delay.call(this,a,b,s);};\nfunction unit(id,team,lane,x,uid){\n const z=heroStats(id);\n return {heroType:id,x,uid,team,lane,hp:500,maxHp:500,speed:0,mass:z.mass,power:z.power,atk:z.atk,cd:1e6,attackPeriod:z.period,phase:.31,level:z.level,isRoster:true,dots:{},facingDir:team==='ally'?1:-1,_af285R:Infinity};\n}\nreturn {\n begin(){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;\n try{startGame('arena');}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false;}\n stop();if(!playing)throw Error('no arena');},\n ready(){draw(.016);return !!battlefieldCacheCanvas&&!!battlefieldCacheKey&&window.__AFPBattleSceneFrameReady===true;},\n setup(team,lane,mode){\n  stop();playing=true;battlePaused=false;gameMode='arena';gameSpeed=1;elapsed=10;\n  let seed=0x51af;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};\n  window.__AFPOnlineContext=null;window.__afSeed=0x51af;af330State=0x51af;\n  af285ResetBattleEffects();af323Shots=[];af323Resolved=[];shots=[];particles=[];combatTexts=[];fallenUnits=[];\n  const dir=team==='ally'?1:-1,foe=team==='ally'?'enemy':'ally',x=team==='ally'?.43:.57;\n  const a=unit(ID,team,lane,x,11);a._af285R=mode==='no-skill'?Infinity:10;\n  const b=unit(mode==='ranged'?'af37_orman_okcu':'af37_kilicli_asker',foe,lane,x+dir*.033,91);\n  const outside=unit('af37_kilicli_asker',foe,(lane+1)%3,x+dir*.06,92);\n  b._afTgt=a;\n  if(mode==='absorbed'){b.absorb=600;b.absorbUntil=20;}\n  if(mode==='lethal')b.hp=1;\n  units=[a,b,outside];g={a,b,outside,mode,dir,x,changed:false,fire:false,hits:[],delays:[],fx:[],err:window.__arenaForgeTickErrors||0};\n  last=performance.now();lastPresentedFrame=last;draw(.016);\n  return {dir,x,atk:a.atk,foeX:b.x,rig:af320Resolve(a).kind,mode};\n },\n step(){\n  stop();enemyClock=0;eventClock=0;tick(last+40);stop();\n  const {a,b,outside}=g,P=af285PoseOf(a),st=a._af321,at=u=>typeof afRVisual==='function'?afRVisual(u,50):null;\n  if(!g.fire&&elapsed>=10.20&&['normal','no-skill'].includes(g.mode)){g.fire=true;b.cd=0;}\n  if(g.fire&&g.hits.some(h=>h.uid===a.uid))b.cd=1e6;\n  if(!g.changed){\n   if(g.mode==='cancel'&&P?.s===1){g.changed=true;a.stunUntil=elapsed+4;}\n   if(g.mode==='lost'&&P?.s===2){g.changed=true;b.hp=0;}\n  }\n  for(const f of af285Fx)if(f.card===ID&&!g.fx.some(e=>e.id===f.id))g.fx.push({id:f.id,k:f.k,t:f.t0,life:f.life,x:f.x0,x1:f.x1,a:f.a,b:f.b});\n  const tip=st?.K&&st?.V&&st?.M?AF321.tipPoint(st.K,st.M,st.V):null;\n  const vis=a._vis;\n  return {t:elapsed,x:a.x,phase:P?.s||0,p:P?.p||0,tau:st?.tau??null,\n    tipForward:tip&&vis?(tip[0]-vis.x)*g.dir/vis.px:null,staffTop:tip&&vis?(tip[1]-vis.y)/vis.px:null,\n    root:st?.K&&st?.P?.rx!=null?st.P.rx/st.K.Hs:null,\n    w:st?.K?.rig?.w?.some(w=>w.t==='staff')||false,rx:[at(a),at(b),at(outside)],fx:g.fx.slice(),hits:g.hits.slice(),\n    targetX:b.x,hp:[a.hp,b.hp,outside.hp],cd:b.cd,delay:g.delays.slice(),dr:a.dr||0,until:a.drUntil||0,ready:a._af285R,\n    errors:(window.__arenaForgeTickErrors||0)-g.err};\n }\n};})();\n";
const body=source.replace(mark,probe+mark);
const srv=createServer((_,r)=>{r.setHeader('Content-Type','text/html; charset=utf-8');r.end(body);});
(async()=>{await new Promise(f=>srv.listen(0,'127.0.0.1',f));let browser;
try{
 browser=await chromium.launch({executablePath:process.env.B,args:['--no-sandbox','--disable-dev-shm-usage']});
 const pg=await browser.newPage({viewport:{width:740,height:360}}),errors=[],results=[];
 pg.on('pageerror',e=>errors.push(String(e)));pg.on('console',m=>{if(/\[AF285\].*(etki|hata)|savaş döngüsü hatası/i.test(m.text()))errors.push(m.text())});
 await pg.addInitScript(()=>{localStorage.setItem('afpFtueOffV1','1');let z=0x51af;Math.random=()=>{z=(Math.imul(z,1664525)+1013904223)>>>0;return z/4294967296;}});
 await pg.route(/https?:\/\/(?!127\.0\.0\.1)/,q=>q.abort());
 await pg.goto('http://127.0.0.1:'+srv.address().port,{waitUntil:'load',timeout:120000});
 await pg.waitForFunction(()=>window.afp309BootReady===true&&window.__staffQA,{},{timeout:90000});
 const guest=pg.locator('button[data-act="guest"]').first();await guest.waitFor({state:'visible'});await guest.click();await guest.waitFor({state:'hidden'});
 await pg.evaluate(()=>window.__staffQA.begin());await pg.waitForFunction(()=>window.__staffQA.ready(),{},{timeout:60000});
 const scenarios=[];
 for(const [W,lane] of [[740,0],[740,1],[740,2],[800,1]])for(const team of ['ally','enemy'])scenarios.push([W,lane,team,'normal']);
 scenarios.push([740,1,'ally','no-skill'],[740,1,'enemy','no-skill'],[740,1,'ally','lethal'],[740,1,'enemy','absorbed'],[740,1,'ally','lost'],[740,1,'ally','cancel'],[740,1,'ally','ranged']);
 for(const [W,lane,team,mode] of scenarios.filter(s=>!process.env.ONLY||process.env.ONLY.split(',').includes(s[3]))){
   const label=[W,lane,team,mode].join('-');await pg.setViewportSize({width:W,height:360});
   const init=await pg.evaluate(v=>window.__staffQA.setup(...v),[team,lane,mode]),trace=[];
   await pg.evaluate(()=>window.__staffQA.ready());
   const record=W===740&&lane===1&&mode==='normal';if(record)fs.mkdirSync(out+'/'+label,{recursive:true});
   for(let i=0;i<40;i++){
     const r=await pg.evaluate(()=>window.__staffQA.step());trace.push(r);
     if(record)await pg.screenshot({path:out+'/'+label+'/'+String(i).padStart(3,'0')+'.png'});
   }
   const last=trace.at(-1),hit=trace.find(r=>r.hits.some(h=>h.source===11)),impact=last.fx.find(f=>f.k==='counter_strike');
   const incoming=last.hits.find(h=>h.uid===11);
   results.push({label,init,trace,errors:errors.slice()});fs.writeFileSync(out+'/traces.json',JSON.stringify(results));
   assert.ok(init.rig==='af37_dovus_ustasi'&&trace.some(r=>r.w)&&last.hp[2]===500&&trace.every(r=>r.errors===0),label);
   if(mode==='normal'||mode==='lethal'){
     assert.equal(last.hits.filter(h=>h.source===11).length,1,label);
     assert.ok(impact&&hit.phase===3&&impact.t===hit.t,label+' wrong counter timing');
     if(mode==='normal'){
       assert.ok(incoming?.protected===.4&&incoming.t<hit.t,label+' no protected incoming hit');
       const wind=trace.find(x=>x.phase===1);
       assert.ok(wind?.dr===.4&&Math.abs(wind.until-wind.t-.42)<1e-6,label+' wrong guard duration');
       assert.ok(hit.targetX!==init.foeX&&hit.delay[0]?.[1]===.3,label+' missing push/delay');
     }
     if(candidate){
       assert.ok(trace.filter(r=>r.phase===1||r.phase===2).every(r=>r.tau<0),label+' early staff swing');
       assert.ok(hit.tau===0&&hit.w&&Number.isFinite(hit.tipForward)&&hit.root>.055,label+' no real staff counter pose');
       if(mode==='lethal') assert.ok(last.hp[1]===0&&trace.every(r=>!r.rx[1]),label+' lethal reaction');
       else assert.ok(hit.rx[1]?.name==='staffCounter'&&hit.rx[1]?.p===0&&hit.rx[1].direction===init.dir,label+' missing recoil');
     }
   }else if(mode==='no-skill'){
     assert.ok(incoming&&incoming.protected===0&&!impact,label+' missing reference hit');
   }else{
     assert.ok(!hit&&trace.every(r=>r.rx[1]===null&&r.rx[2]===null),label+' phantom hit/recoil');
     if(mode==='absorbed')assert.ok(impact&&last.hp[1]===500&&last.delay.length===1,label+' original shield/knock behavior changed');
     else assert.ok(!impact&&!last.delay.length,label+' phantom counter');
     if(mode==='ranged')assert.ok(trace.every(r=>!r.phase&&!r.dr),label+' incorrectly triggered on ranged');
     if(candidate&&mode==='lost')assert.ok(trace.filter(r=>r.phase===3).every(r=>r.tau===null),label+' hit pose after lost target');
   }
   console.log(label,last.hits.map(h=>[h.uid,h.amount,h.protected]),hit?.tau,hit?.tipForward,errors);
 }
 assert.deepEqual(errors,[]);console.log('PASS',variant);
}finally{await browser?.close();srv.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
