'use strict';
const assert=require('node:assert/strict'),fs=require('node:fs'),{createServer}=require('node:http'),{chromium}=require('playwright');
const [html,out,variant]=process.argv.slice(2),candidate=variant==='try';fs.mkdirSync(out,{recursive:true});
const source=fs.readFileSync(html,'utf8'), mark='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
assert.equal(source.split(mark).length,2);
const probe="window.__duelQA=(()=>{\nconst ID='af37_kizil_duellocu';let g;\nconst stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf)};\nconst ev=af264CombatEvent;\naf264CombatEvent=function(e,u,v,d,k){\n if(g&&e==='damaged'&&v===g.a)g.hits.push({uid:u.uid,amount:d,kind:k,x:u.x,from:v.x,t:elapsed,\n  marked:v._af285DuelTarget===u&&v._af285DuelUntil>elapsed,period:af327Period(v)});\n return ev.call(this,e,u,v,d,k);\n};\nfunction unit(id,team,lane,x,uid){\n const z=heroStats(id);\n return {heroType:id,x,uid,team,lane,hp:500,maxHp:500,speed:0,mass:z.mass,power:z.power,atk:z.atk,cd:1e6,attackPeriod:z.period,phase:.31,level:z.level,isRoster:true,dots:{},facingDir:team==='ally'?1:-1,_af285R:Infinity};\n}\nreturn {\n begin(){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;\n try{startGame('arena');}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false;}\n stop();if(!playing)throw Error('no arena');},\n ready(){draw(.016);return !!battlefieldCacheCanvas&&!!battlefieldCacheKey&&window.__AFPBattleSceneFrameReady===true;},\n setup(team,lane,mode){\n  stop();playing=true;battlePaused=false;gameMode='arena';gameSpeed=1;elapsed=10;\n  let seed=0x51af;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};\n  window.__AFPOnlineContext=null;window.__afSeed=0x51af;af330State=0x51af;\n  af285ResetBattleEffects();af323Shots=[];af323Resolved=[];shots=[];particles=[];combatTexts=[];fallenUnits=[];\n  const dir=team==='ally'?1:-1,foe=team==='ally'?'enemy':'ally',x=team==='ally'?.43:.57;\n  const a=unit(ID,team,lane,x,11);a._af285R=10;\n  const targets=[unit('afn_sicrayan_kocbasi',foe,lane,x+dir*.058,91),unit('afn_sicrayan_kocbasi',foe,lane,x+dir*.17,92),\n      unit('af37_kilicli_asker',foe,(lane+1)%3,x+dir*.08,93)];\n  if(mode==='absorbed'){targets[0].absorb=600;targets[0].absorbUntil=20;}\n  if(mode==='lethal')targets[0].hp=1;\n  units=[a,...targets];g={a,targets,mode,dir,x,step:0,changed:false,hits:[],fx:[],err:window.__arenaForgeTickErrors||0};\n  last=performance.now();lastPresentedFrame=last;draw(.016);\n  return {dir,x,atk:a.atk,period:af327Period(a),rig:af320Resolve(a).kind,mode};\n },\n step(){\n  stop();enemyClock=0;eventClock=0;tick(last+40);stop();\n  const a=g.a,P=af285PoseOf(a),st=a._af321,at=u=>typeof afRVisual==='function'?afRVisual(u,50):null;\n  if(!g.changed){\n   if(g.mode==='cancel'&&P?.s===1){g.changed=true;a.stunUntil=elapsed+4;}\n   if(g.mode==='lost'&&P?.s===2){g.changed=true;g.targets[0].x=g.x+g.dir*.34;}\n  }\n  if(g.mode==='switch'&&a._af285DuelTarget&&!P){\n    if(g.step===0){a.cd=0;g.step=1;}\n    else if(g.step===1&&g.hits.some(h=>h.kind==='hit')){\n      g.targets[0].x=g.x+g.dir*.37;g.targets[1].x=g.x+g.dir*.049;a.cd=0;g.step=2;\n    }else if(g.step===2&&g.hits.some(h=>h.uid===92)){a.cd=1e6;g.step=3;}\n  }\n  if(g.mode==='expire'&&a._af285DuelUntil>0&&elapsed>a._af285DuelUntil+.02){\n    if(g.step===0){a.cd=0;g.step=1;}\n    else if(g.step===1&&g.hits.some(h=>h.kind==='hit')){a.cd=1e6;g.step=2;}\n  }\n  for(const f of af285Fx)if(f.card===ID&&!g.fx.some(e=>e.id===f.id))g.fx.push({id:f.id,k:f.k,t:f.t0,life:f.life,x:f.x0,x1:f.x1,a:f.a,b:f.b});\n  const tip=st?.K&&st?.V&&st?.M?AF321.tipPoint(st.K,st.M,st.V):null;\n  const vis=a._vis;\n  return {t:elapsed,x:a.x,phase:P?.s||0,p:P?.p||0,tau:st?.tau??null,\n    tipForward:tip&&vis?(tip[0]-vis.x)*g.dir/vis.px:null,\n    root:st?.K&&st?.P?.rx!=null?st.P.rx/st.K.Hs:null,\n    w:st?.K?.rig?.w?.some(w=>w.t==='sword')||false,rx:g.targets.map(at),fx:g.fx.slice(),hits:g.hits.slice(),\n    targetX:g.targets.map(u=>u.x),hp:g.targets.map(u=>u.hp),marked:a._af285DuelTarget?.uid||0,\n    until:a._af285DuelUntil||0,ready:a._af285R,errors:(window.__arenaForgeTickErrors||0)-g.err};\n }\n};})();\n";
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
 await pg.waitForFunction(()=>window.afp309BootReady===true&&window.__duelQA,{},{timeout:90000});
 const guest=pg.locator('button[data-act="guest"]').first();await guest.waitFor({state:'visible'});await guest.click();await guest.waitFor({state:'hidden'});
 await pg.evaluate(()=>window.__duelQA.begin());await pg.waitForFunction(()=>window.__duelQA.ready(),{},{timeout:60000});
 const scenarios=[];
 for(const [W,lane] of [[740,0],[740,1],[740,2],[800,1]])for(const team of ['ally','enemy'])scenarios.push([W,lane,team,'normal']);
 scenarios.push([740,1,'ally','lethal'],[740,1,'enemy','absorbed'],[740,1,'ally','lost'],[740,1,'ally','cancel'],[740,1,'ally','switch'],[740,1,'enemy','switch'],[740,1,'ally','expire']);
 for(const [W,lane,team,mode] of scenarios.filter(s=>!process.env.ONLY||process.env.ONLY.split(',').includes(s[3]))){
   const label=[W,lane,team,mode].join('-');await pg.setViewportSize({width:W,height:360});
   const init=await pg.evaluate(v=>window.__duelQA.setup(...v),[team,lane,mode]),trace=[];
   await pg.evaluate(()=>window.__duelQA.ready());
   const record=W===740&&lane===1&&mode==='normal';if(record)fs.mkdirSync(out+'/'+label,{recursive:true});
   for(let i=0;i<(['switch','expire'].includes(mode)?115:40);i++){
     const r=await pg.evaluate(()=>window.__duelQA.step());trace.push(r);
     if(record)await pg.screenshot({path:out+'/'+label+'/'+String(i).padStart(3,'0')+'.png'});
   }
   const last=trace.at(-1),hit=trace.find(r=>r.hits.length),impact=last.fx.find(f=>f.k==='ability_burst');
   results.push({label,init,trace,errors:errors.slice()});fs.writeFileSync(out+'/traces.json',JSON.stringify(results));
   assert.ok(init.rig==='af37_kizil_duellocu'&&trace.some(r=>r.w)&&last.hp[2]===500&&trace.every(r=>r.errors===0),label);
   assert.ok(trace.every(r=>r.x===init.x),label+' unwanted movement');
   if(['normal','lethal','switch','expire'].includes(mode)){
     assert.equal(last.hits[0]?.uid,91,label);
     assert.ok(impact&&hit.phase===3&&impact.t===hit.t&&Math.abs(hit.until-hit.t-3)<1e-6,label+' wrong impact or mark timing');
     assert.ok(trace.filter(r=>r.t<hit.t).every(r=>!r.marked&&!r.rx.some(Boolean)),label+' early mark/recoil');
     if(candidate){
       assert.ok(trace.filter(r=>r.phase===1||r.phase===2).every(r=>r.tau<0),label+' early swing');
       assert.ok(hit.tau===0&&hit.w&&Number.isFinite(hit.tipForward)&&hit.root>.08,label+' no real fencer pose on contact');
       if(mode==='lethal') assert.ok(last.hp[0]===0&&trace.every(r=>!r.rx[0]),label+' lethal reaction');
       else assert.ok(hit.rx[0]?.name==='duelPoint'&&hit.rx[0]?.p===0&&hit.rx[0].direction===init.dir,label+' missing recoil');
     }
     if(mode==='switch'){
       const same=last.hits.find(h=>h.kind==='hit'&&h.uid===91),other=last.hits.find(h=>h.kind==='hit'&&h.uid===92);
       assert.ok(same?.marked&&other&&!other.marked&&same.amount>other.amount&&Math.abs(same.period/other.period-.76)<1e-6,label+' mark spilled or bonus missing');
       assert.ok(other.t<hit.until,label+' switch not tested inside mark window');
       if(candidate){
         const when=h=>trace.find(r=>r.t===h.t).rx[h.uid-91]?.name;
         assert.equal(when(same),'duelPoint',label);assert.equal(when(other),'slash',label);
       }
     }
     if(mode==='expire'){
       const later=last.hits.find(h=>h.kind==='hit'&&h.uid===91);
       assert.ok(later&&!later.marked&&later.t>hit.until&&Math.abs(later.period-init.period)<1e-6,label+' passive persisted');
       if(candidate)assert.equal(trace.find(r=>r.t===later.t).rx[0]?.name,'slash',label);
     }
   }else{
     assert.ok(trace.every(r=>!r.hits.length&&r.rx.every(x=>x===null)),label+' phantom hit/recoil');
     if(mode==='absorbed')assert.ok(impact&&last.hp[0]===500&&last.marked===91,label+' original shield/mark behavior changed');
     else assert.ok(!impact&&!last.marked,label+' phantom impact');
     if(candidate&&mode==='lost')assert.ok(trace.filter(r=>r.phase===3).every(r=>r.tau===null),label+' hit pose after lost target');
   }
   console.log(label,last.hits.map(h=>[h.uid,h.amount,h.marked]),hit?.tau,hit?.tipForward,errors);
 }
 assert.deepEqual(errors,[]);console.log('PASS',variant);
}finally{await browser?.close();srv.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
