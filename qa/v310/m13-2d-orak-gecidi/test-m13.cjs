'use strict';
const assert=require('node:assert/strict'),fs=require('node:fs'),{createServer}=require('node:http'),{chromium}=require('playwright');
const [html,out,variant]=process.argv.slice(2),candidate=variant==='try';fs.mkdirSync(out,{recursive:true});
const source=fs.readFileSync(html,'utf8'), mark='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
assert.equal(source.split(mark).length,2);
const probe="window.__axeQA=(()=>{\nconst ID='af37_elit_kadin_savasci';let g;\nconst stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf)};\nconst ev=af264CombatEvent;\naf264CombatEvent=function(e,u,v,d,k){\n if(g&&e==='damaged'&&v===g.a)g.hits.push({uid:u.uid,amount:d,kind:k,x:u.x,from:v.x,t:elapsed});\n return ev.call(this,e,u,v,d,k);\n};\nfunction unit(id,team,lane,x,uid){\n const z=heroStats(id);\n return {heroType:id,x,uid,team,lane,hp:500,maxHp:500,speed:0,mass:z.mass,power:z.power,atk:z.atk,cd:1e6,attackPeriod:z.period,phase:.31,level:z.level,isRoster:true,dots:{},facingDir:team==='ally'?1:-1,_af285R:Infinity};\n}\nreturn {\n begin(){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;\n try{startGame('arena');}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false;}\n stop();if(!playing)throw Error('no arena');},\n ready(){draw(.016);return !!battlefieldCacheCanvas&&!!battlefieldCacheKey&&window.__AFPBattleSceneFrameReady===true;},\n setup(team,lane,mode){\n  stop();playing=true;battlePaused=false;gameMode='arena';gameSpeed=1;elapsed=10;\n  let seed=0x51af;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};\n  window.__AFPOnlineContext=null;window.__afSeed=0x51af;af330State=0x51af;\n  af285ResetBattleEffects();af323Shots=[];af323Resolved=[];shots=[];particles=[];combatTexts=[];fallenUnits=[];\n  const dir=team==='ally'?1:-1,foe=team==='ally'?'enemy':'ally',x=team==='ally'?.43:.57;\n  const a=unit(ID,team,lane,x,11);a._af285R=10;\n  const targets=['af37_kilicli_asker','af37_orman_okcu','afn_sicrayan_kocbasi','af37_agir_zirhli','af37_kilicli_asker','af37_orman_okcu']\n    .map((id,i)=>unit(id,foe,i===5?(lane+1)%3:lane,x+dir*[.034,.051,.069,.082,-.035,.05][i],91+i));\n  if(mode==='single'){targets[0].x=x+dir*.062;for(let i=1;i<targets.length;i++){targets[i].lane=(lane+1)%3;targets[i].x=.12+.035*i;}}\n  if(mode==='lethal')targets[0].hp=1;\n  if(mode==='shield'){targets[0].absorb=600;targets[0].absorbUntil=20;}\n  units=[a,...targets];g={a,targets,mode,dir,x,changed:false,hits:[],fx:[],err:window.__arenaForgeTickErrors||0};\n  last=performance.now();lastPresentedFrame=last;draw(.016);\n  return {dir,x,atk:a.atk,targetX:targets.map(o=>o.x),rig:af320Resolve(a).kind,mode};\n },\n step(){\n  stop();enemyClock=0;eventClock=0;tick(last+40);stop();\n  const {a,targets}=g,P=af285PoseOf(a),st=a._af321,at=u=>typeof afRVisual==='function'?afRVisual(u,50):null;\n  if(!g.changed){\n   if(g.mode==='cancel'&&P?.s===1){g.changed=true;a.stunUntil=elapsed+4;}\n   if(g.mode==='escape'&&P?.s===2){g.changed=true;for(let i=0;i<4;i++)targets[i].x=g.x+g.dir*(.29+i*.06);}\n  }\n  for(const f of af285Fx)if(f.card===ID&&!g.fx.some(e=>e.id===f.id))g.fx.push({id:f.id,k:f.k,t:f.t0,life:f.life,x:f.x0,x1:f.x1,a:f.a,b:f.b});\n  const tip=st?.K&&st?.V&&st?.M?AF321.tipPoint(st.K,st.M,st.V):null;\n  const vis=a._vis;\n  return {t:elapsed,x:a.x,phase:P?.s||0,p:P?.p||0,tau:st?.tau??null,\n    tipForward:tip&&vis?(tip[0]-vis.x)*g.dir/vis.px:null,tipY:tip&&vis?(tip[1]-vis.y)/vis.px:null,\n    lean:st?.P?.ch??null,root:st?.K&&st?.P?.rx!=null?st.P.rx/st.K.Hs:null,\n    axe:st?.K?.rig?.w?.some(w=>w.t==='axe')||false,rigid:st?.K?.items?.some(w=>w.t==='axe')||false,\n    rx:targets.map(at),fx:g.fx.slice(),hits:g.hits.slice(),targetX:targets.map(o=>o.x),hp:targets.map(o=>o.hp),\n    ready:a._af285R,errors:(window.__arenaForgeTickErrors||0)-g.err};\n }\n};})();\n";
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
 await pg.waitForFunction(()=>window.afp309BootReady===true&&window.__axeQA,{},{timeout:90000});
 const guest=pg.locator('button[data-act="guest"]').first();await guest.waitFor({state:'visible'});await guest.click();await guest.waitFor({state:'hidden'});
 await pg.evaluate(()=>window.__axeQA.begin());await pg.waitForFunction(()=>window.__axeQA.ready(),{},{timeout:60000});
 const scenarios=[];
 for(const [W,lane] of [[740,0],[740,1],[740,2],[800,1]])for(const team of ['ally','enemy'])scenarios.push([W,lane,team,'normal']);
 scenarios.push([740,1,'ally','lethal'],[740,1,'enemy','shield'],[740,1,'ally','escape'],[740,1,'ally','cancel'],[740,1,'ally','single'],[740,1,'enemy','single']);
 for(const [W,lane,team,mode] of scenarios.filter(s=>!process.env.ONLY||process.env.ONLY.split(',').includes(s[3]))){
   const label=[W,lane,team,mode].join('-');await pg.setViewportSize({width:W,height:360});
   const init=await pg.evaluate(v=>window.__axeQA.setup(...v),[team,lane,mode]),trace=[];
   await pg.evaluate(()=>window.__axeQA.ready());
   const record=W===740&&lane===1&&['normal','single'].includes(mode);if(record)fs.mkdirSync(out+'/'+label,{recursive:true});
   for(let i=0;i<40;i++){
     const r=await pg.evaluate(()=>window.__axeQA.step());trace.push(r);
     if(record)await pg.screenshot({path:out+'/'+label+'/'+String(i).padStart(3,'0')+'.png'});
   }
   const last=trace.at(-1),hit=trace.find(r=>r.hits.length),fx=last.fx.filter(f=>f.k==='scythe_arc');
   results.push({label,init,trace,errors:errors.slice()});fs.writeFileSync(out+'/traces.json',JSON.stringify(results));
   assert.ok(init.rig==='af37_elit_kadin_savasci'&&trace.some(r=>r.axe)&&last.hp.slice(3).every(x=>x===500)&&trace.every(r=>r.errors===0),label);
   assert.ok(trace.every(r=>r.x===init.x),label+' unwanted movement');
   if(['normal','shield','lethal','single'].includes(mode)){
     assert.deepEqual(last.hits.map(h=>h.uid),mode==='shield'?[92,93]:mode==='single'?[91]:[91,92,93],label);
     assert.ok(fx.length===1&&fx[0].t===hit.t&&last.hits.every(h=>h.t===hit.t),label+' wrong spread timing');
     assert.ok(Math.abs(hit.targetX[mode==='single'?0:1]-init.targetX[mode==='single'?0:1])>.006&&hit.targetX[3]===init.targetX[3],label+' wrong push targets');
     if(candidate){
       assert.ok(trace.filter(r=>r.phase===1||r.phase===2).every(r=>r.tau<0),label+' early spread');
       assert.ok(hit.tau===0&&hit.rigid&&hit.root>.07&&Math.abs(hit.lean)>.23,label+' no real axe follow-through');
       assert.ok(trace.filter(r=>r.t<hit.t).every(r=>r.rx.every(x=>x===null)),label+' pre-hit response');
       for(const h of last.hits){
         const j=h.uid-91;
         if(h.uid===91&&mode==='lethal')assert.equal(hit.rx[j],null,label+' false death recoil');
         else assert.ok(hit.rx[j]?.name==='axeSweep'&&hit.rx[j]?.p===0&&hit.rx[j]?.direction===init.dir,label+' missing real target reaction');
       }
       assert.ok(trace.every(r=>r.rx.slice(3).every(x=>x===null)),label+' other target reaction');
       if(mode==='single')assert.ok(trace.every(r=>r.rx.slice(1).every(x=>x===null)),label+' single attacked another lane');
       if(mode==='shield')assert.ok(trace.every(r=>!r.rx[0])&&last.hp[0]===500,label+' shield recoil');
     }
   }else{
     assert.ok(!hit&&trace.every(r=>r.rx.every(x=>x===null)),label+' phantom hit/response');
     if(mode==='cancel')assert.ok(!fx.length,label+' phantom cancelled swing');
     if(mode==='escape')assert.equal(fx.length,1,label+' should preserve original empty swing');
   }
   console.log(label,last.hits.map(h=>[h.uid,h.amount]),hit?.tau,hit?.tipForward,errors);
 }
 assert.deepEqual(errors,[]);console.log('PASS',variant);
}finally{await browser?.close();srv.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
