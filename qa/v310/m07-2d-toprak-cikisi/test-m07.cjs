'use strict';
const assert=require('node:assert/strict'),fs=require('node:fs'),{createServer}=require('node:http'),{chromium}=require('playwright');
const [html,out,variant]=process.argv.slice(2),candidate=variant==='try';fs.mkdirSync(out,{recursive:true});
const source=fs.readFileSync(html,'utf8'), mark='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
assert.equal(source.split(mark).length,2);
const prefixes=['walk','attack','idle','hurt'].map(k=>[k,source.match(new RegExp('"afn_toprak_yarici/'+k+'":"([^"]+)"'))?.[1]?.slice(0,160)]);
assert.ok(prefixes.every(p=>p[1]));
const probe="window.__earth=(()=>{\nconst ID='afn_toprak_yarici',prefix=__ATLAS__;let g;\nconst stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf)};\nconst ev=af264CombatEvent;\naf264CombatEvent=function(e,u,v,d,k){\n if(g&&e==='damaged'&&v===g.a)g.hits.push({uid:u.uid,amount:d,kind:k,x:u.x,from:v.x,t:elapsed});\n return ev.call(this,e,u,v,d,k);\n};\nconst di=CanvasRenderingContext2D.prototype.drawImage;\nCanvasRenderingContext2D.prototype.drawImage=function(im,...args){\n const r=di.call(this,im,...args);\n const res=args.length===8&&prefix.find(([_,p])=>(im._afSrc||im.src||'').startsWith(p));\n if(g&&res){g.paint.push({state:res[0],tile:Math.round(args[0]/args[2])+4*Math.round(args[1]/args[3])});}\n return r;\n};\nfunction unit(id,team,lane,x,uid){\n const z=heroStats(id);\n return {heroType:id,x,uid,team,lane,hp:500,maxHp:500,speed:0,mass:z.mass,power:z.power,atk:z.atk,cd:1e6,attackPeriod:z.period,phase:.31,level:z.level,isRoster:true,dots:{},facingDir:team==='ally'?1:-1,_af285R:Infinity};\n}\nreturn {\n begin(){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;\n try{startGame('arena');}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false;}\n stop();if(!playing)throw Error('no arena');},\n ready(){draw(.016);return !!battlefieldCacheCanvas&&!!battlefieldCacheKey&&window.__AFPBattleSceneFrameReady===true;},\n setup(team,lane,mode){\n  stop();playing=true;battlePaused=false;gameMode='arena';gameSpeed=1;elapsed=10;\n  let seed=0x51af;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};\n  window.__AFPOnlineContext=null;window.__afSeed=0x51af;af330State=0x51af;\n  af285ResetBattleEffects();af323Shots=[];af323Resolved=[];shots=[];particles=[];combatTexts=[];fallenUnits=[];\n  const dir=team==='ally'?1:-1,foe=team==='ally'?'enemy':'ally',x=team==='ally'?.44:.56;\n  const a=unit(ID,team,lane,x,11);a._af285R=10;\n  const targets=[unit('af37_orman_okcu',foe,lane,x+dir*.21,91),unit('afn_sicrayan_kocbasi',foe,lane,x+dir*.25,92),\n      unit('af37_kilicli_asker',foe,lane,x+dir*.33,93),unit('af37_kilicli_asker',foe,(lane+1)%3,x+dir*.21,94)];\n  if(mode==='absorbed')for(const u of targets.slice(0,2)){u.absorb=600;u.absorbUntil=20;}\n  if(mode==='lethal')targets[0].hp=1;\n  units=[a,...targets];g={a,targets,mode,dir,x,changed:false,hits:[],paint:[],fx:[],err:window.__arenaForgeTickErrors||0};\n  last=performance.now();lastPresentedFrame=last;draw(.016);\n  return {dir,x,atlas:AFNewMinions.has(ID),mode};\n },\n step(){\n  stop();enemyClock=0;eventClock=0;g.paint=[];tick(last+40);stop();\n  const a=g.a,P=af285PoseOf(a),buried=af264Buried(a),at=u=>typeof afRVisual==='function'?afRVisual(u,50):null;\n  if(!g.changed){\n   if(g.mode==='cancel'&&P?.s===1){g.changed=true;a.stunUntil=elapsed+4;}\n   if(g.mode==='escape'&&P?.s===2&&buried){g.changed=true;g.targets[0].x=g.x+g.dir*.43;g.targets[1].x=g.x+g.dir*.46;}\n   if(g.mode==='split'&&P?.s===2&&buried){g.changed=true;g.targets[1].x=g.x+g.dir*.11;}\n  }\n  for(const f of af285Fx)if(f.card===ID&&!g.fx.some(e=>e.id===f.id))g.fx.push({id:f.id,k:f.k,t:f.t0,life:f.life,x:f.x0,x1:f.x1,a:f.a,b:f.b,lib:f.k==='lib'?AF285_LIBKEYS[Math.floor(f.a)]:null});\n  return {t:elapsed,x:a.x,phase:P?.s||0,p:P?.p||0,buried,hittable:af285Hittable(a),body:!!a._vis,depth:P?.pose?.ramPose?.earthDepth||0,\n    paint:g.paint.slice(),rx:g.targets.map(at),fx:g.fx.slice(),hits:g.hits.slice(),hp:g.targets.map(u=>u.hp),targetX:g.targets.map(u=>u.x),\n    ready:a._af285R,errors:(window.__arenaForgeTickErrors||0)-g.err};\n }\n};\n})();\n".replace('__ATLAS__',JSON.stringify(prefixes));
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
 await pg.waitForFunction(()=>window.afp309BootReady===true&&window.__earth,{},{timeout:90000});
 const guest=pg.locator('button[data-act="guest"]').first();await guest.waitFor({state:'visible'});await guest.click();await guest.waitFor({state:'hidden'});
 await pg.evaluate(()=>window.__earth.begin());await pg.waitForFunction(()=>window.__earth.ready(),{},{timeout:60000});
 const scenarios=[];
 for(const [W,lane] of [[740,0],[740,1],[740,2],[800,1]])for(const team of ['ally','enemy'])scenarios.push([W,lane,team,'normal']);
 scenarios.push([740,1,'ally','split'],[740,1,'enemy','split'],[740,1,'ally','lethal'],[740,1,'enemy','absorbed'],[740,1,'ally','escape'],[740,1,'ally','cancel']);
 for(const [W,lane,team,mode] of scenarios){
   const label=[W,lane,team,mode].join('-');await pg.setViewportSize({width:W,height:360});
   const init=await pg.evaluate(v=>window.__earth.setup(...v),[team,lane,mode]),trace=[];
   await pg.evaluate(()=>window.__earth.ready());
   const record=W===740&&lane===1&&mode==='normal';if(record)fs.mkdirSync(out+'/'+label,{recursive:true});
   for(let i=0;i<40;i++){
     const r=await pg.evaluate(()=>window.__earth.step());trace.push(r);
     if(record)await pg.screenshot({path:out+'/'+label+'/'+String(i).padStart(3,'0')+'.png'});
   }
   const last=trace.at(-1),hit=trace.find(r=>r.hits.length),rise=trace.find(r=>r.phase===3),air=trace.filter(r=>r.buried);
   results.push({label,init,trace,errors:errors.slice()});fs.writeFileSync(out+'/traces.json',JSON.stringify(results));
   assert.ok(init.atlas&&last.hp[2]===500&&last.hp[3]===500&&trace.every(r=>r.errors===0),label);
   assert.ok(air.every(r=>!r.body&&!r.hittable&&!r.paint.length),label+' buried-body/target leak');
   if(mode!=='cancel'){assert.ok(air.length>=12,label);assert.ok(rise&&rise.hittable&&!rise.buried,label);assert.ok(last.fx.some(f=>f.lib==='fx_302_earth'),label);}
   else assert.ok(!rise&&!air.length&&!last.fx.some(f=>f.lib==='fx_302_earth'),label);
   if(mode==='normal'||mode==='split'){
     assert.deepEqual(last.hits.map(h=>h.uid).sort(),[91,92],label);
     assert.ok(last.hits.every(h=>h.amount>0&&h.t===hit.t),label+' damage');
     assert.ok(rise.t===hit.t,label+' emergence not synced');
     if(candidate){
       assert.ok(hit.depth>.4&&hit.paint.some(f=>f.state==='attack'&&f.tile===1),label+' missing grounded reveal');
       assert.ok(trace.some(r=>r.phase===1&&r.depth>.3&&r.paint.some(f=>f.state==='walk')),label+' no dive preparation');
       for(const h of last.hits){
         const r=hit.rx[h.uid-91];
         assert.ok(r?.name==='quake'&&r.p===0&&r.direction===Math.sign(h.x-h.from),label+' wrong reaction');
       }
       assert.ok(trace.every(r=>r.rx[2]===null&&r.rx[3]===null),label+' wrong-reaction target');
       assert.ok(trace.filter(r=>r.t<hit.t).every(r=>r.rx.every(x=>x===null)),label+' early reaction');
       assert.ok(last.rx.every(x=>x===null),label+' stuck reaction');
     }
   }else if(mode==='lethal'){
     assert.ok(hit&&last.hp[0]===0&&trace.every(r=>r.rx[0]===null),label+' lethal reaction');
   }else assert.ok(trace.every(r=>!r.hits.length&&r.rx.every(x=>x===null)),label+' phantom hit/recoil');
   console.log(label,last.hits.map(h=>h.amount),hit?.depth??0,errors);
 }
 assert.deepEqual(errors,[]);console.log('PASS',variant);
}finally{await browser?.close();srv.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
