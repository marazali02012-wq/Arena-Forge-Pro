'use strict';
const assert=require('node:assert/strict'),fs=require('node:fs'),{createServer}=require('node:http'),{chromium}=require('playwright');
const [html,out,variant]=process.argv.slice(2),candidate=variant==='try';fs.mkdirSync(out,{recursive:true});
const source=fs.readFileSync(html,'utf8'), mark='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
assert.equal(source.split(mark).length,2);
const atlas=source.match(/"afn_bulut_dalgici\/attack":"(data:image\/webp;base64,[^"]+)"/)?.[1];assert.ok(atlas);
const probe=`
window.__cloudDive=(()=>{
const ID='afn_bulut_dalgici', skillPrefix=__DIVE_ATLAS_PREFIX__;let g=null;
const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};
const event=af264CombatEvent;
af264CombatEvent=function(e,u,v,d,k){
 if(g&&e==='damaged'&&v===g.actor)g.hits.push({id:u.uid,t:elapsed,amount:d,kind:k,sourceX:v.x,targetX:u.x,lane:u.lane});
 return event.call(this,e,u,v,d,k);
};
const di=CanvasRenderingContext2D.prototype.drawImage;
CanvasRenderingContext2D.prototype.drawImage=function(im,...args){
 const r=di.call(this,im,...args);
 if(g&&args.length===8&&(im._afSrc||im.src||'').startsWith(skillPrefix)){
   const m=this.getTransform();g.painted.push({face:Math.sign(m.a),frame:Math.round(args[0]/args[2])+4*Math.round(args[1]/args[3])});
 }
 return r;
};
function make(type,team,x,lane,uid){
 const a=heroStats(type);
 return {uid,team,lane,x,hp:500,maxHp:500,speed:0,atk:a.atk,mass:a.mass,power:a.power,cd:1e6,attackPeriod:a.period,phase:.31,heroType:type,level:a.level,isRoster:true,dots:{},facingDir:team==='ally'?1:-1,_af285R:Infinity};
}
return {
 begin(){
  window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;
  try{startGame('arena');}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false;}
  stop();if(!playing)throw Error('arena failed to load');
 },
 ready(){draw(.016);return !!battlefieldCacheCanvas&&!!battlefieldCacheKey&&window.__AFPBattleSceneFrameReady===true;},
 setup(team,lane,scenario,preview=false){
  stop();playing=true;battlePaused=false;gameMode='arena';gameSpeed=1;elapsed=10;
  let seed=0x51af;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
  window.__AFPOnlineContext=null;window.__afSeed=0x51af;af330State=0x51af;
  af285ResetBattleEffects();af323Shots=[];af323Resolved=[];shots=[];particles=[];combatTexts=[];fallenUnits=[];units=[];
  const dir=team==='ally'?1:-1,foe=team==='ally'?'enemy':'ally',x=team==='ally'?.43:.57;
  const actor=make(ID,team,x,lane,11);actor._af285R=10;
  const main=make('af37_orman_okcu',foe,x+dir*.205,lane,91);
  const echo=make(preview?'af37_orman_avcisi':'afn_sicrayan_kocbasi',foe,x+dir*.23,(lane+1)%3,92);
  const outside=make('af37_kilicli_asker',foe,x+dir*.21,(lane+2)%3,93);
  if(scenario==='absorbed'){for(const u of [main,echo]){u.absorb=500;u.absorbUntil=20;}}
  units=[actor,main,echo,outside];g={actor,main,echo,outside,hits:[],painted:[],effects:[],scenario,stopped:false,errors:window.__arenaForgeTickErrors||0};
  last=performance.now();lastPresentedFrame=last;draw(.016);
  return {dir,lane,x,at:main.x,echo:echo.x,atlas:AFNewMinions.has(ID),scenario};
 },
 tick(){
  stop();enemyClock=0;eventClock=0;g.painted=[];tick(last+40);stop();
  const a=g.actor,p=window.__AF285Pose(a);
  if(g.scenario==='cancelled'&&!g.stopped&&a._af285S===1){a.stunUntil=elapsed+4;g.stopped=true;}
  if(g.scenario==='lost'&&!g.stopped&&a._af285S===2&&a._af285AirUntil>elapsed){g.main.hp=0;g.stopped=true;}
  for(const f of af285Fx)if(f.card===ID&&!g.effects.some(e=>e.id===f.id))
   g.effects.push({id:f.id,k:f.k,x0:f.x0,x1:f.x1,t:f.t0,life:f.life,a:f.a,b:f.b});
  const r=u=>{const v=typeof afRVisual==='function'?afRVisual(u,u._vis?.px||50):null;
   return v?{t:v.p,kind:v.name,dir:v.direction,lean:v.lean}:null;};
  const v=a._vis,ground=laneY(a.lane,laneX(a.x));
  const tx=laneX(a.x),dx=v?v.x-tx:0;
  return {t:elapsed,x:a.x,pxX:tx,air:(a._af285AirUntil||0)>elapsed,canHit:af285Hittable(a),
    rendered:!!v,renderX:v?.x??tx,renderDY:v?v.y-ground:0,dx,actualState:p?.state??null,phase:a._af285S||0,engineFace:a.facingDir||0,frame:p?.frame??null,
    hp:[g.main.hp,g.echo.hp,g.outside.hp],hits:g.hits.slice(),effects:g.effects.slice(),errors:(window.__arenaForgeTickErrors||0)-g.errors,
    drawFace:p?.facing||0,painted:g.painted,rx:[r(g.main),r(g.echo),r(g.outside)]};
 },
 finish(){stop();g=null;playing=false;}
};})()
`;
const body=source.replace(mark,probe.replace('__DIVE_ATLAS_PREFIX__',JSON.stringify(atlas.slice(0,110)))+mark);
const srv=createServer((_,r)=>{r.setHeader('Content-Type','text/html; charset=utf-8');r.end(body);});
(async()=>{await new Promise(f=>srv.listen(0,'127.0.0.1',f));let browser;
try{
 browser=await chromium.launch({executablePath:process.env.B,args:['--no-sandbox','--disable-dev-shm-usage']});
 const pg=await browser.newPage({viewport:{width:740,height:360}}),errors=[],results=[];
 pg.on('pageerror',e=>errors.push(String(e)));pg.on('console',m=>{if(/\[AF285\].*(etki|hata)|savaş döngüsü hatası/i.test(m.text()))errors.push(m.text())});
 await pg.addInitScript(()=>{localStorage.setItem('afpFtueOffV1','1');let z=0x51af;Math.random=()=>{z=(Math.imul(z,1664525)+1013904223)>>>0;return z/4294967296;}});
 await pg.route(/https?:\/\/(?!127\.0\.0\.1)/,q=>q.abort());
 await pg.goto('http://127.0.0.1:'+srv.address().port,{waitUntil:'load',timeout:120000});
 await pg.waitForFunction(()=>window.afp309BootReady===true&&window.__cloudDive,{},{timeout:90000});
 const guest=pg.locator('button[data-act="guest"]').first();await guest.waitFor({state:'visible'});await guest.click();await guest.waitFor({state:'hidden'});
 await pg.evaluate(()=>window.__cloudDive.begin());await pg.waitForFunction(()=>window.__cloudDive.ready(),{},{timeout:60000});
 const preview=false,scenarios=[];
 for(const [W,lane] of (preview?[[740,1]]:[[740,0],[740,1],[740,2],[800,1]]))for(const team of ['ally','enemy'])scenarios.push([W,lane,team,'dive']);
 if(!preview)scenarios.push([740,1,'ally','lost'],[740,1,'enemy','absorbed'],[740,1,'ally','cancelled']);
 for(const [W,lane,team,type] of scenarios){
   const label=[W,lane,team,type].join('-');await pg.setViewportSize({width:W,height:360});
   const init=await pg.evaluate(v=>window.__cloudDive.setup(...v),[team,lane,type,preview]),trace=[];
   const record=W===740&&lane===1&&type==='dive';if(record)fs.mkdirSync(out+'/'+label,{recursive:true});
   for(let i=0;i<45;i++){
     const r=await pg.evaluate(()=>window.__cloudDive.tick());trace.push(r);
     if(record&&(r.phase||r.hits.length&&r.t<r.hits[0].t+.50))
       await pg.screenshot({path:out+'/'+label+'/'+String(i).padStart(3,'0')+'.png',clip:{x:team==='ally'?240:230,y:60,width:300,height:112}});
   }
   const last=trace.at(-1),hit=trace.find(r=>r.hits.length);
   assert.ok(init.atlas&&last.hp[2]===500&&trace.every(r=>r.errors===0),label);
   if(type==='dive'){
     assert.equal(last.hits.length,1,label);
     assert.ok((hit.x-init.x)*init.dir>.08,label+' no real dash');
     assert.deepEqual(last.hits.map(h=>h.id),[91],label);
     assert.ok(trace.some(r=>r.air&&!r.canHit),label+' no protected airtime');
     assert.equal(hit.air,false,label+' protected stance must end at hit');
     if(candidate){
       assert.equal(hit.rx[0]?.kind,'dive',label);
       assert.equal(hit.rx[0]?.dir,init.dir,label);
       assert.equal(hit.rx[0]?.t,0,label);
       assert.equal(hit.actualState,'attack',label);
       assert.ok(hit.painted.some(z=>z.frame===3),label+' impact sprite not drawn');
       if(team==='ally'){
         assert.ok(trace.filter(r=>r.air&&Math.abs(r.dx)>1).length>=4,label+' no smooth dive');
         const prev=trace[trace.indexOf(hit)-1];
         assert.ok(Math.abs(prev.renderX-hit.renderX)<6,label+' visual jump at impact');
       }else assert.ok(trace.filter(r=>r.air).every(r=>!r.rendered),label+' concealed enemy revealed before impact');
       assert.ok(Math.abs(hit.renderDY)<2.5,label+' airborne recovery frame');
       assert.ok(trace.filter(r=>r.air).every(r=>!r.painted.some(z=>z.frame>=3&&z.frame<=5)),label+' spray drawn before impact');
       assert.ok(trace.every(r=>r.rx[1]===null&&r.rx[2]===null),label);
     }
   }else{
     assert.ok(trace.every(r=>r.hits.length===0&&r.rx.every(x=>x===null)),label+' phantom reaction');
     if(type==='cancelled')assert.ok(trace.every(r=>!r.air&&!r.effects.some(x=>x.k==='shadow_dash')));
     if(type==='lost')assert.ok(trace.some(r=>r.air)&&last.hp[0]===0&&!last.effects.some(e=>e.k==='shadow_dash'));
   }
   results.push({label,init,trace,errors:errors.slice()});fs.writeFileSync(out+'/traces.json',JSON.stringify(results));
   console.log(label,last.hits.length,hit?.drawFace??0,errors);
 }
 assert.deepEqual(errors,[]);console.log('PASS',variant);
}finally{await browser?.close();srv.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
