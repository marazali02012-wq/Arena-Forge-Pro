'use strict';
const assert=require('node:assert/strict'),fs=require('node:fs'),{createServer}=require('node:http'),{chromium}=require('playwright');
const [html,out,variant]=process.argv.slice(2),candidate=variant==='try';fs.mkdirSync(out,{recursive:true});
const source=fs.readFileSync(html,'utf8'), mark='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
assert.equal(source.split(mark).length,2);
const probe="window.__hammerQA=(()=>{\nconst ID='af37_cuce_savasci';let g;\nconst stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf)};\nconst ev=af264CombatEvent;\naf264CombatEvent=function(e,u,v,d,k){\n if(g&&e==='damaged'&&v===g.a)g.hits.push({uid:u.uid,amount:d,kind:k,x:u.x,from:v.x,t:elapsed});\n return ev.call(this,e,u,v,d,k);\n};\nconst stun=af285Stun;\naf285Stun=function(a,b,d){const ok=stun.call(this,a,b,d);if(g&&a===g.a)g.stuns.push([b.uid,ok,elapsed,b.stunUntil||0,b._af285StunGate||0]);return ok;};\nfunction unit(id,team,lane,x,uid){\n const z=heroStats(id);\n return {heroType:id,x,uid,team,lane,hp:500,maxHp:500,speed:0,mass:z.mass,power:z.power,atk:z.atk,cd:1e6,attackPeriod:z.period,phase:.31,level:z.level,isRoster:true,dots:{},facingDir:team==='ally'?1:-1,_af285R:Infinity};\n}\nreturn {\n begin(){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;\n try{startGame('arena');}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false;}\n stop();if(!playing)throw Error('no arena');},\n ready(){draw(.016);return !!battlefieldCacheCanvas&&!!battlefieldCacheKey&&window.__AFPBattleSceneFrameReady===true;},\n setup(team,lane,mode){\n  stop();playing=true;battlePaused=false;gameMode='arena';gameSpeed=1;elapsed=10;\n  let seed=0x51af;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};\n  window.__AFPOnlineContext=null;window.__afSeed=0x51af;af330State=0x51af;\n  af285ResetBattleEffects();af323Shots=[];af323Resolved=[];shots=[];particles=[];combatTexts=[];fallenUnits=[];\n  const dir=team==='ally'?1:-1,foe=team==='ally'?'enemy':'ally',x=team==='ally'?.43:.57;\n  const a=unit(ID,team,lane,x,11);a._af285R=10;\n  const targets=[unit('afn_sicrayan_kocbasi',foe,lane,x+dir*.065,91),unit('af37_agir_zirhli',foe,lane,x+dir*.116,92),\n      unit('af37_kilicli_asker',foe,lane,x+dir*.26,93),unit('af37_orman_okcu',foe,(lane+1)%3,x+dir*.08,94)];\n  targets[0].speed=.003;targets[1].speed=.001;\n  if(mode==='absorbed'){targets[0].absorb=600;targets[0].absorbUntil=20;}\n  if(mode==='lethal')targets[0].hp=1;\n  if(mode==='gate'){targets[0]._af285StunGate=20;targets[1].x=x+dir*.056;}\n  if(mode==='immune')targets[0].immuneUntil=20;\n  if(mode==='basic'){a._af285R=Infinity;a.cd=0;targets[0].x=x+dir*.038;}\n  units=[a,...targets];g={a,targets,mode,dir,x,changed:false,hits:[],stuns:[],fx:[],err:window.__arenaForgeTickErrors||0};\n  last=performance.now();lastPresentedFrame=last;draw(.016);\n  return {dir,x,atk:a.atk,rig:af320Resolve(a).kind,mode};\n },\n step(){\n  stop();enemyClock=0;eventClock=0;tick(last+40);stop();\n  const a=g.a,P=af285PoseOf(a),st=a._af321,at=u=>typeof afRVisual==='function'?afRVisual(u,50):null;\n  if(!g.changed){\n   if(g.mode==='cancel'&&P?.s===1){g.changed=true;a.stunUntil=elapsed+4;}\n   if(g.mode==='lost'&&P?.s===2){g.changed=true;for(const u of g.targets.slice(0,3))u.x=g.x+g.dir*.44;g.targets[0].hp=0;}\n  }\n  for(const f of af285Fx)if(f.card===ID&&!g.fx.some(e=>e.id===f.id))g.fx.push({id:f.id,k:f.k,t:f.t0,life:f.life,x:f.x0,x1:f.x1,a:f.a,b:f.b});\n  const tip=st?.K&&st?.V&&st?.M?AF321.tipPoint(st.K,st.M,st.V):null;\n  const vis=a._vis;\n  return {t:elapsed,x:a.x,phase:P?.s||0,p:P?.p||0,tau:st?.tau??null,tipRelY:tip&&vis?(tip[1]-vis.y)/vis.px:null,\n    w:st?.K?.rig?.w?.some(w=>w.t==='hammer')||false,rx:g.targets.map(at),fx:g.fx.slice(),hits:g.hits.slice(),\n    targetX:g.targets.map(u=>u.x),hp:g.targets.map(u=>u.hp),stuns:g.stuns.slice(),\n    dizzy:g.targets.map(u=>u._af285Dizzy||0),ready:a._af285R,errors:(window.__arenaForgeTickErrors||0)-g.err};\n }\n};})();\n";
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
 await pg.waitForFunction(()=>window.afp309BootReady===true&&window.__hammerQA,{},{timeout:90000});
 const guest=pg.locator('button[data-act="guest"]').first();await guest.waitFor({state:'visible'});await guest.click();await guest.waitFor({state:'hidden'});
 await pg.evaluate(()=>window.__hammerQA.begin());await pg.waitForFunction(()=>window.__hammerQA.ready(),{},{timeout:60000});
 const scenarios=[];
 for(const [W,lane] of [[740,0],[740,1],[740,2],[800,1]])for(const team of ['ally','enemy'])scenarios.push([W,lane,team,'normal']);
 scenarios.push([740,1,'ally','lethal'],[740,1,'enemy','absorbed'],[740,1,'ally','lost'],[740,1,'ally','cancel'],[740,1,'ally','gate'],[740,1,'enemy','immune'],[740,1,'ally','basic']);
 for(const [W,lane,team,mode] of scenarios.filter(s=>!process.env.ONLY||process.env.ONLY.split(',').includes(s[3]))){
   const label=[W,lane,team,mode].join('-');await pg.setViewportSize({width:W,height:360});
   const init=await pg.evaluate(v=>window.__hammerQA.setup(...v),[team,lane,mode]),trace=[];
   await pg.evaluate(()=>window.__hammerQA.ready());
   const record=W===740&&lane===1&&mode==='normal';if(record)fs.mkdirSync(out+'/'+label,{recursive:true});
   for(let i=0;i<39;i++){
     const r=await pg.evaluate(()=>window.__hammerQA.step());trace.push(r);
     if(record)await pg.screenshot({path:out+'/'+label+'/'+String(i).padStart(3,'0')+'.png'});
   }
   const last=trace.at(-1),hit=trace.find(r=>r.hits.length),impact=last.fx.find(f=>f.k==='hammer_smash');
   const target=mode==='gate'?92:91,idx=target-91;
   results.push({label,init,trace,errors:errors.slice()});fs.writeFileSync(out+'/traces.json',JSON.stringify(results));
   assert.ok(init.rig==='af37_cuce_savasci'&&trace.some(r=>r.w)&&last.hp[2]===500&&last.hp[3]===500&&trace.every(r=>r.errors===0),label);
   assert.ok(trace.every(r=>r.x===init.x),label+' unwanted movement');
   if(['normal','lethal','gate'].includes(mode)){
     assert.deepEqual(last.hits.map(h=>h.uid),[target],label);
     assert.ok(impact&&hit.phase===3&&impact.t===hit.t,label+' wrong impact timing');
     const [uid,applied,t,until,gate]=last.stuns[0];
     assert.equal(uid,target);
     if(mode==='lethal'||mode==='immune')assert.equal(applied,false,label);
     else assert.ok(applied&&Math.abs(until-t-.6)<1e-6&&Math.abs(gate-until-2.5)<1e-6,label+' incorrect stun/gate');
     if(candidate){
       assert.ok(trace.filter(r=>r.phase===1||r.phase===2).every(r=>r.tau<0),label+' early swing');
       assert.ok(hit.tau===0&&hit.w&&Number.isFinite(hit.tipRelY),label+' no real hammer pose on contact');
       if(mode!=='lethal')assert.ok(hit.rx[idx]?.name==='hammerDrop'&&hit.rx[idx]?.p===0&&hit.rx[idx].direction===init.dir,label+' missing directional hammer response');
       else assert.ok(last.hp[idx]===0&&trace.every(r=>!r.rx[idx]),label+' lethal reaction');
       assert.ok(trace.every(r=>r.rx.every((reaction,j)=>j===idx||!reaction)),label+' wrong response target');
     }
   }else if(mode==='basic'){
      assert.ok(hit&&hit.hits[0].kind==='hit'&&!impact,label+' no actual normal contact');
      assert.equal(hit.rx[0]?.name,'slash',label+' changed regular melee reaction');
   }else{
     assert.ok(trace.every(r=>!r.hits.length&&r.rx.every(x=>x===null)),label+' phantom hit/recoil');
     if(mode==='absorbed'||mode==='immune')assert.ok(impact&&last.hp[0]===500&&last.stuns[0]?.[1]===(mode==='absorbed'),label+' original shield/immunity/stun behavior changed');
     else assert.ok(!impact&&!last.stuns.length,label+' phantom impact');
     if(candidate&&mode==='lost')assert.ok(trace.filter(r=>r.phase===3).every(r=>r.tau===null),label+' hit pose after lost target');
   }
   console.log(label,last.hits.map(h=>h.amount),hit?.tau,hit?.tipRelY,errors);
 }
 assert.deepEqual(errors,[]);console.log('PASS',variant);
}finally{await browser?.close();srv.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
