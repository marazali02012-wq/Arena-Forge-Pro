'use strict';
const assert=require('node:assert/strict'),fs=require('node:fs'),{createServer}=require('node:http'),{chromium}=require('playwright');
const [html,out,variant]=process.argv.slice(2),candidate=variant==='try';fs.mkdirSync(out,{recursive:true});
const source=fs.readFileSync(html,'utf8'), mark='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
assert.equal(source.split(mark).length,2);
const probe="window.__spearQA=(()=>{\nconst ID='af37_dovus_ustasi_ii';let g;\nconst stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf)};\nconst ev=af264CombatEvent;\naf264CombatEvent=function(e,u,v,d,k){\n if(g&&e==='damaged'&&v===g.a)g.hits.push({uid:u.uid,amount:d,kind:k,x:u.x,from:v.x,t:elapsed});\n return ev.call(this,e,u,v,d,k);\n};\nfunction unit(id,team,lane,x,uid){\n const z=heroStats(id);\n return {heroType:id,x,uid,team,lane,hp:500,maxHp:500,speed:0,mass:z.mass,power:z.power,atk:z.atk,cd:1e6,attackPeriod:z.period,phase:.31,level:z.level,isRoster:true,dots:{},facingDir:team==='ally'?1:-1,_af285R:Infinity};\n}\nreturn {\n begin(){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;\n try{startGame('arena');}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false;}\n stop();if(!playing)throw Error('no arena');},\n ready(){draw(.016);return !!battlefieldCacheCanvas&&!!battlefieldCacheKey&&window.__AFPBattleSceneFrameReady===true;},\n setup(team,lane,mode){\n  stop();playing=true;battlePaused=false;gameMode='arena';gameSpeed=1;elapsed=10;\n  let seed=0x51af;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};\n  window.__AFPOnlineContext=null;window.__afSeed=0x51af;af330State=0x51af;\n  af285ResetBattleEffects();af323Shots=[];af323Resolved=[];shots=[];particles=[];combatTexts=[];fallenUnits=[];\n  const dir=team==='ally'?1:-1,foe=team==='ally'?'enemy':'ally',x=team==='ally'?.43:.57;\n  const a=unit(ID,team,lane,x,11);a._af285R=10;\n  const b=unit('af37_kilicli_asker',foe,lane,x+dir*.047,91),c=unit('af37_orman_okcu',foe,lane,x+dir*.22,92);\n  const outside=unit('af37_kilicli_asker',foe,(lane+1)%3,x+dir*.06,93);\n  if(mode==='lethal')b.hp=1;\n  units=[a,b,c,outside];g={a,b,c,outside,mode,dir,x,changed:false,hits:[],fx:[],err:window.__arenaForgeTickErrors||0};\n  last=performance.now();lastPresentedFrame=last;draw(.016);\n  return {dir,x,atk:a.atk,foeX:b.x,rig:af320Resolve(a).kind,mode};\n },\n step(){\n  stop();enemyClock=0;eventClock=0;tick(last+40);stop();\n  const {a,b,c,outside}=g,P=af285PoseOf(a),st=a._af321,at=u=>typeof afRVisual==='function'?afRVisual(u,50):null;\n  if(!g.changed){\n   if(g.mode==='cancel'&&P?.s===1){g.changed=true;a.stunUntil=elapsed+4;}\n   if(!g.changed&&g.hits.length&&['escape','retarget','stun','absorb','dead-actor'].includes(g.mode)){\n     g.changed=true;\n     if(g.mode==='escape'||g.mode==='retarget')b.x=g.x+g.dir*.35;\n     if(g.mode==='retarget')c.x=g.x+g.dir*.047;\n     if(g.mode==='stun')a.stunUntil=elapsed+4;\n     if(g.mode==='dead-actor')a.hp=0;\n     if(g.mode==='absorb'){b.absorb=600;b.absorbUntil=20;}\n   }\n  }\n  for(const f of af285Fx)if(f.card===ID&&!g.fx.some(e=>e.id===f.id))g.fx.push({id:f.id,k:f.k,t:f.t0,life:f.life,x:f.x0,x1:f.x1,a:f.a,b:f.b});\n  const tip=st?.K&&st?.V&&st?.M?AF321.tipPoint(st.K,st.M,st.V):null;\n  const vis=a._vis;\n  return {t:elapsed,x:a.x,phase:P?.s||0,p:P?.p||0,tau:st?.tau??null,\n    tipForward:tip&&vis?(tip[0]-vis.x)*g.dir/vis.px:null,root:st?.K&&st?.P?.rx!=null?st.P.rx/st.K.Hs:null,\n    w:st?.K?.rig?.w?.some(w=>w.t==='spear')||false,\n    secondPose:P?.pose?.m12Second===true,\n    rx:[at(b),at(c),at(outside)],fx:g.fx.slice(),hits:g.hits.slice(),targetX:[b.x,c.x],hp:[a.hp,b.hp,c.hp,outside.hp],\n    ready:a._af285R,errors:(window.__arenaForgeTickErrors||0)-g.err};\n }\n};})();\n";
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
 await pg.waitForFunction(()=>window.afp309BootReady===true&&window.__spearQA,{},{timeout:90000});
 const guest=pg.locator('button[data-act="guest"]').first();await guest.waitFor({state:'visible'});await guest.click();await guest.waitFor({state:'hidden'});
 await pg.evaluate(()=>window.__spearQA.begin());await pg.waitForFunction(()=>window.__spearQA.ready(),{},{timeout:60000});
 const scenarios=[];
 for(const [W,lane] of [[740,0],[740,1],[740,2],[800,1]])for(const team of ['ally','enemy'])scenarios.push([W,lane,team,'normal']);
 scenarios.push([740,1,'ally','lethal'],[740,1,'enemy','absorb'],[740,1,'ally','escape'],[740,1,'ally','cancel'],[740,1,'enemy','retarget'],[740,1,'ally','stun'],[740,1,'enemy','dead-actor']);
 for(const [W,lane,team,mode] of scenarios.filter(s=>!process.env.ONLY||process.env.ONLY.split(',').includes(s[3]))){
   const label=[W,lane,team,mode].join('-');await pg.setViewportSize({width:W,height:360});
   const init=await pg.evaluate(v=>window.__spearQA.setup(...v),[team,lane,mode]),trace=[];
   await pg.evaluate(()=>window.__spearQA.ready());
   const record=W===740&&lane===1&&mode==='normal';if(record)fs.mkdirSync(out+'/'+label,{recursive:true});
   for(let i=0;i<40;i++){
     const r=await pg.evaluate(()=>window.__spearQA.step());trace.push(r);
     if(record)await pg.screenshot({path:out+'/'+label+'/'+String(i).padStart(3,'0')+'.png'});
   }
   const last=trace.at(-1),first=trace.find(r=>r.hits.length),second=trace.find(r=>r.hits.length===2);
   const fx=last.fx.filter(f=>f.k==='spear_pierce');
   results.push({label,init,trace,errors:errors.slice()});fs.writeFileSync(out+'/traces.json',JSON.stringify(results));
   assert.ok(init.rig==='af37_dovus_ustasi_ii'&&trace.some(r=>r.w)&&last.hp[3]===500&&trace.every(r=>r.errors===0),label);
   assert.ok(trace.every(r=>r.x===init.x),label+' unwanted movement');
   if(mode==='normal'||mode==='retarget'){
     assert.deepEqual(last.hits.map(h=>h.uid),[91,mode==='normal'?91:92],label);
     assert.ok(fx.length===2&&first.t===fx[0].t&&second.t===fx[1].t&&second.t-first.t>=.14&&second.t-first.t<=.18,label+' wrong separate timing');
     const j=mode==='retarget'?1:0;
     assert.ok((mode==='retarget'?first.hits[0].x:first.targetX[0])===init.foeX&&Math.abs(second.targetX[j]-second.hits[1].x)>.006,label+' wrong physical push timing');
     if(candidate){
       assert.ok(trace.filter(r=>r.phase===1||r.phase===2).every(r=>r.tau<0),label+' early thrust');
       assert.ok(first.tau===0&&second.tau===0&&second.secondPose&&second.root>first.root,label+' no second real thrust');
       assert.ok(trace.slice(trace.indexOf(first)+1,trace.indexOf(second)).some(r=>r.tau>.15&&r.root<first.root),label+' did not withdraw');
       assert.equal(first.rx[0]?.name,'spearFirst',label);
       assert.equal(second.rx[j]?.name,'spearSecond',label);
       assert.equal(second.rx[j]?.p,0,label);
       assert.ok(trace.every(r=>!r.rx[2]),label+' other lane reaction');
     }
   }else if(mode==='cancel'){
     assert.ok(!first&&!fx.length&&trace.every(r=>!r.secondPose),label+' phantom first');
   }else{
     assert.ok(last.hits.length===1&&last.hits[0].uid===91,label+' phantom damage');
     if(mode==='absorb'){assert.ok(fx.length===2&&last.hp[1]===first.hp[1],label+' original shield behavior');}
     else assert.ok(fx.length===1&&trace.every(r=>!r.secondPose),label+' phantom second');
     assert.ok(trace.every(r=>r.rx.every(x=>x?.name!=='spearSecond')),label+' phantom second reaction');
     if(mode==='lethal')assert.ok(last.hp[1]===0&&trace.every(r=>!r.rx[0]),label+' lethal reaction');
   }
   console.log(label,last.hits.map(h=>[h.uid,h.amount]),first?.tau,second?.tau,errors);
 }
 assert.deepEqual(errors,[]);console.log('PASS',variant);
}finally{await browser?.close();srv.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
