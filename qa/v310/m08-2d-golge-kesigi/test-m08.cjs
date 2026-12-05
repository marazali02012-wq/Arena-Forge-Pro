'use strict';
const assert=require('node:assert/strict'),fs=require('node:fs'),{createServer}=require('node:http'),{chromium}=require('playwright');
const [html,out,variant]=process.argv.slice(2),candidate=variant==='try';fs.mkdirSync(out,{recursive:true});
const source=fs.readFileSync(html,'utf8'), mark='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
assert.equal(source.split(mark).length,2);
const atl=JSON.parse(source.match(/AFP118Golge\s*=\s*(\{[^\n]+\})/)?.[1]);
const prefixes=['walk','attack','idle','hurt','death'].map(k=>[k,atl[k].slice(0,160)]);
const probe="window.__shadowQA=(()=>{\nconst ID='af37_golge_suikastci',prefix=__ATLAS__;let g;\nconst stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf)};\nconst ev=af264CombatEvent;\naf264CombatEvent=function(e,u,v,d,k){\n if(g&&e==='damaged'&&v===g.a)g.hits.push({uid:u.uid,amount:d,kind:k,x:u.x,from:v.x,t:elapsed});\n return ev.call(this,e,u,v,d,k);\n};\nconst di=CanvasRenderingContext2D.prototype.drawImage;\nCanvasRenderingContext2D.prototype.drawImage=function(im,...args){\n const r=di.call(this,im,...args);\n const res=args.length===8&&prefix.find(([_,p])=>(im._afSrc||im.src||'').startsWith(p));\n if(g&&res&&this.canvas===ctx.canvas)g.paint.push({state:res[0],tile:Math.round(args[0]/args[2])+4*Math.round(args[1]/args[3]),alpha:this.globalAlpha});\n return r;\n};\nfunction unit(id,team,lane,x,uid){\n const z=heroStats(id);\n return {heroType:id,x,uid,team,lane,hp:500,maxHp:500,speed:0,mass:z.mass,power:z.power,atk:z.atk,cd:1e6,attackPeriod:z.period,phase:.31,level:z.level,isRoster:true,dots:{},facingDir:team==='ally'?1:-1,_af285R:Infinity};\n}\nreturn {\n begin(){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;\n try{startGame('arena');}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false;}\n stop();if(!playing)throw Error('no arena');},\n ready(){draw(.016);return !!battlefieldCacheCanvas&&!!battlefieldCacheKey&&window.__AFPBattleSceneFrameReady===true;},\n setup(team,lane,mode){\n  stop();playing=true;battlePaused=false;gameMode='arena';gameSpeed=1;elapsed=10;\n  let seed=0x51af;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};\n  window.__AFPOnlineContext=null;window.__afSeed=0x51af;af330State=0x51af;\n  af285ResetBattleEffects();af323Shots=[];af323Resolved=[];shots=[];particles=[];combatTexts=[];fallenUnits=[];\n  const dir=team==='ally'?1:-1,foe=team==='ally'?'enemy':'ally',x=team==='ally'?.41:.59;\n  const a=unit(ID,team,lane,x,11);a._af285R=10;\n  const targets=[unit('af37_orman_okcu',foe,lane,x+dir*.19,91),unit('af37_agir_zirhli',foe,lane,x+dir*.12,92),\n      unit('af37_kilicli_asker',foe,lane,x+dir*.29,93),unit('af37_orman_okcu',foe,(lane+1)%3,x+dir*.15,94)];\n  if(mode==='absorbed'){targets[0].absorb=600;targets[0].absorbUntil=20;}\n  if(mode==='lethal')targets[0].hp=1;\n  if(mode==='tank')targets[0].x=x+dir*.30;\n  units=[a,...targets];g={a,targets,mode,dir,x,changed:false,hits:[],paint:[],fx:[],err:window.__arenaForgeTickErrors||0};\n  af264Start(a,x);if(mode!=='stealth')a._af264Stealth=0;\n  if(mode==='basic'){a._af285R=Infinity;targets[1].x=x+dir*.034;a.cd=0;}\n  last=performance.now();lastPresentedFrame=last;draw(.016);\n  return {dir,x,atk:a.atk,atlas:AFNewMinions.has(ID),mode};\n },\n step(){\n  stop();enemyClock=0;eventClock=0;g.paint=[];tick(last+40);stop();\n  const a=g.a,P=af285PoseOf(a),at=u=>typeof afRVisual==='function'?afRVisual(u,50):null;\n  if(!g.changed){\n   if(g.mode==='cancel'&&P?.s===1){g.changed=true;a.stunUntil=elapsed+4;}\n   if(g.mode==='lost'&&P?.s===2){g.changed=true;g.targets[0].hp=0;}\n  }\n  for(const f of af285Fx)if(f.card===ID&&!g.fx.some(e=>e.id===f.id))g.fx.push({id:f.id,k:f.k,t:f.t0,life:f.life,x:f.x0,x1:f.x1,a:f.a,b:f.b,lib:f.k==='lib'?AF285_LIBKEYS[Math.floor(f.a)]:null});\n  return {t:elapsed,x:a.x,phase:P?.s||0,p:P?.p||0,hidden:af264Hidden(a),hittable:af285Hittable(a),body:!!a._vis,\n    squash:P?.pose?.ramPose?.shadowSquash||0,paint:g.paint.slice(),rx:g.targets.map(at),fx:g.fx.slice(),hits:g.hits.slice(),\n    hp:g.targets.map(u=>u.hp),faded:fallenUnits.map(u=>u.heroType||u.ref?.heroType||''),\n    ready:a._af285R,errors:(window.__arenaForgeTickErrors||0)-g.err};\n }\n};})();\n".replace('__ATLAS__',JSON.stringify(prefixes));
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
 await pg.waitForFunction(()=>window.afp309BootReady===true&&window.__shadowQA,{},{timeout:90000});
 const guest=pg.locator('button[data-act="guest"]').first();await guest.waitFor({state:'visible'});await guest.click();await guest.waitFor({state:'hidden'});
 await pg.evaluate(()=>window.__shadowQA.begin());await pg.waitForFunction(()=>window.__shadowQA.ready(),{},{timeout:60000});
 const scenarios=[];
 for(const [W,lane] of [[740,0],[740,1],[740,2],[800,1]])for(const team of ['ally','enemy'])scenarios.push([W,lane,team,'normal']);
 scenarios.push([740,1,'ally','tank'],[740,1,'ally','lethal'],[740,1,'enemy','absorbed'],[740,1,'ally','lost'],[740,1,'ally','cancel'],[740,1,'ally','stealth'],[740,1,'enemy','stealth'],[740,1,'ally','basic']);
 for(const [W,lane,team,mode] of scenarios){
   const label=[W,lane,team,mode].join('-');await pg.setViewportSize({width:W,height:360});
   const init=await pg.evaluate(v=>window.__shadowQA.setup(...v),[team,lane,mode]),trace=[];
   await pg.evaluate(()=>window.__shadowQA.ready());
   const record=W===740&&lane===1&&mode==='normal';if(record)fs.mkdirSync(out+'/'+label,{recursive:true});
   for(let i=0;i<(mode==='stealth'?87:38);i++){
     const r=await pg.evaluate(()=>window.__shadowQA.step());trace.push(r);
     if(record)await pg.screenshot({path:out+'/'+label+'/'+String(i).padStart(3,'0')+'.png'});
   }
   const last=trace.at(-1),hit=trace.find(r=>r.hits.length),dash=last.fx.find(f=>f.k==='shadow_dash');
   const good=['normal','tank','lethal','stealth'].includes(mode),target=mode==='tank'?92:91;
   results.push({label,init,trace,errors:errors.slice()});fs.writeFileSync(out+'/traces.json',JSON.stringify(results));
   assert.ok(init.atlas&&last.hp[2]===500&&last.hp[3]===500&&trace.every(r=>r.errors===0),label);
   if(mode==='stealth'){
      assert.ok(trace.filter(r=>r.hidden).length>=50,label+' short passive');
      assert.ok(trace.filter(r=>r.hidden).every(r=>!r.hittable&&!r.phase&&r.x===init.x),label+' hidden ability leak');
      if(team==='enemy')assert.ok(trace.filter(r=>r.hidden).every(r=>!r.body&&!r.paint.length),label+' enemy visible');
      else assert.ok(trace.filter(r=>r.hidden).some(r=>r.paint.some(q=>q.alpha<=.43)),label+' ally shadow missing');
   }
   if(good){
     assert.deepEqual(last.hits.map(h=>h.uid),[target],label);
     assert.ok(dash&&hit.phase===3&&Math.abs(hit.x-init.x)>.02&&dash.t===hit.t,label+' different impact timing');
     assert.ok(trace.filter(r=>r.t<hit.t).every(r=>r.x===init.x),label+' moved before the strike');
     if(candidate){
       const p=trace.filter(r=>r.phase===1||r.phase===2),idx=target-91;
       assert.ok(p.some(r=>r.squash>=.18)&&p.every(r=>r.paint.every(f=>f.state!=='attack'||f.tile<2)),label+' stock slash before impact');
       if(mode!=='lethal')assert.ok(hit.rx[idx]?.name==='shadowCut'&&hit.rx[idx].p===0&&hit.rx[idx].direction===init.dir,label+' missing directed recoil');
       else assert.ok(last.hp[idx]===0&&trace.every(r=>!r.rx[idx]),label+' lethal reaction');
       assert.ok(hit.paint.some(f=>f.state==='attack'&&f.tile===3),label+' slash not painted at true impact');
       assert.ok(trace.every(r=>r.rx.every((reaction,j)=>j===idx||!reaction)),label+' wrong target reaction');
     }
   }else if(mode==='basic'){
      assert.ok(hit&&hit.hits[0].kind==='hit'&&!dash,label+' no actual normal contact');
      assert.ok(hit.rx[1]?.name==='slash',label+' regular sword reaction changed');
   }else{
     assert.ok(trace.every(r=>!r.hits.length&&r.rx.every(x=>x===null)),label+' phantom hit/recoil');
     if(mode==='absorbed')assert.ok(dash&&last.hp[0]===500,label+' absorbed dash missing');
     else assert.ok(!dash&&trace.every(r=>r.x===init.x),label+' phantom dash');
     if(candidate&&mode==='lost')assert.ok(trace.filter(r=>r.phase===3).every(r=>r.paint.every(f=>f.state!=='attack'||f.tile<2)),label+' hit pose after lost target');
   }
   console.log(label,last.hits.map(h=>h.amount),hit?.paint??[],errors);
 }
 assert.deepEqual(errors,[]);console.log('PASS',variant);
}finally{await browser?.close();srv.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
