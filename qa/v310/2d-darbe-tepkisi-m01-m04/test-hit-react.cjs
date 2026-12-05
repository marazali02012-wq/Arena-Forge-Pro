'use strict';
const assert=require('node:assert/strict'),fs=require('node:fs'),{createServer}=require('node:http'),{chromium}=require('playwright');
const [html,out,variant]=process.argv.slice(2);fs.mkdirSync(out,{recursive:true});
const source=fs.readFileSync(html,'utf8');
const mark='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
assert.equal(source.split(mark).length,2);
const probe=`
window.__afRTest=(()=>{
const cards=['af37_kilicli_asker','af37_agir_zirhli','af37_orman_okcu','afn_sicrayan_kocbasi'];let f=null,count=0;
const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};
const event=af264CombatEvent;
af264CombatEvent=function(e,u,v,d,k){
 if(f&&u===f.target&&e==='damaged')f.damage.push({time:elapsed,amount:d,card:v?.heroType,kind:k});
 return event.call(this,e,u,v,d,k);
};
const pose=AF321.pose;
AF321.pose=function(K,st,env){
 const result=pose.call(this,K,st,env);
 if(f&&env.recoil&&(K.name===f.target.heroType)&&st===f.target._af321) f.rigDraws++;
 return result;
};
const dr=CanvasRenderingContext2D.prototype.drawImage;
CanvasRenderingContext2D.prototype.drawImage=function(im,...a){
 const ret=dr.call(this,im,...a);
 if(f&&a.length===8&&window.AFNewMinions.has(f.target.heroType)){
   const rx=typeof afRVisual==='function'?afRVisual(f.target,af285Pos(f.target).px):null;
   if(rx){const m=this.getTransform(),phi=Math.atan2(m.b,m.a);
    if(Math.abs(m.b)>0.005&&Math.abs(Math.abs(m.b/m.a)-Math.abs(Math.tan(rx.lean*.78)))<.008)f.atlasDraws++;}
 }
 return ret;
};
const make=(type,team,x,lane,id,hp)=>{
 const s=heroStats(type),u={uid:id,team,lane,x,hp,maxHp:hp,speed:0,atk:s.atk,power:s.power,mass:s.mass,
  cd:1e6,attackPeriod:s.period,phase:.31,heroType:type,level:s.level,isRoster:true,isHero:false,dots:{},facingDir:team==='ally'?1:-1,_af285R:Infinity};
 return u;
};
return {
 ready(){draw(.016);return !!battlefieldCacheCanvas&&!!battlefieldCacheKey&&window.__AFPBattleSceneFrameReady===true;},
 begin(){
  window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;
  try{startGame('arena');}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false;}
  stop();if(!playing)throw Error('engine not running');
 },
 setup(index,team,edge='normal'){
  stop();playing=true;battlePaused=false;gameMode='arena';gameSpeed=1;elapsed=10;
  let seed=0x41af;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
  window.__AFPOnlineContext=null;window.__afSeed=0xf041;af330State=0xf041;
  af285ResetBattleEffects();af323Shots=[];af323Resolved=[];shots=[];particles=[];combatTexts=[];fallenUnits=[];units=[];
  const dir=team==='ally'?1:-1,foe=team==='ally'?'enemy':'ally';
  const card=cards[index], sourceX=team==='ally'?.42:.58,dx=[.043,.063,.233,.224][index];
  const targetCard=team==='ally'?'af37_agir_zirhli':'afn_sicrayan_kocbasi';
  const actor=make(card,team,sourceX,1,11,560);actor._af285R=10;
  const mate=make('af37_kilicli_asker',team,sourceX-dir*.015,1,12,560);
  const tgt=make(targetCard,foe,sourceX+dir*dx,1,999,edge==='death'?1:650);
  const other=make(targetCard,foe,sourceX+dir*.048,2,888,650); // wrong lane
  if(edge==='blocked'){tgt.absorb=8000;tgt.absorbUntil=20;}
  units=index===0?[actor,mate,tgt,other]:[actor,tgt,other];
  f={actor,mate,target:tgt,other,damage:[],rigDraws:0,atlasDraws:0,errors:window.__arenaForgeTickErrors||0};
  last=performance.now();lastPresentedFrame=last;draw(.016);
  return {target:tgt.heroType,lane:1,hp:tgt.hp,pos:tgt.x,expected:['slash','shield','frost','slam'][index]};
 },
 step(){
  stop();enemyClock=0;eventClock=0;tick(last+40);stop();
  const u=f.target,v=u._vis,rx=typeof afRVisual==='function'?afRVisual(u,v?.px||48):null;
  return {t:elapsed,hp:u.hp,x:u.x,other:f.other.hp,phase:f.actor._af285S||0,at:u._af285R,
   hit:f.damage.slice(),fallen:fallenUnits.some(o=>o.heroType===u.heroType&&o.team===u.team),
   animation:rx?{kind:rx.name,dir:rx.direction,lean:rx.lean,progress:rx.p}:null,rig:f.rigDraws,atlas:f.atlasDraws,
   errors:(window.__arenaForgeTickErrors||0)-f.errors};
 },
 finish(){stop();playing=false;f=null;}
};})();
`;
const payload=source.replace(mark,probe+mark);
const srv=createServer((req,res)=>{res.setHeader('Content-Type','text/html; charset=utf-8');res.end(payload);});
(async()=>{await new Promise(r=>srv.listen(0,'127.0.0.1',r));let browser;const all=[];
try{
 browser=await chromium.launch({executablePath:process.env.B,args:['--no-sandbox','--disable-dev-shm-usage']});
 const pg=await browser.newPage({viewport:{width:740,height:360}}),errors=[];
 pg.on('pageerror',e=>errors.push(String(e)));pg.on('console',m=>{if(/\[AF285\].*(etki|hata)|savaş döngüsü hatası/i.test(m.text()))errors.push(m.text())});
 await pg.addInitScript(()=>{localStorage.setItem('afpFtueOffV1','1');let z=0x6141;Math.random=()=>{z=(Math.imul(z,1664525)+1013904223)>>>0;return z/4294967296;}});
 await pg.route(/https?:\/\/(?!127\.0\.0\.1)/,q=>q.abort());
 await pg.goto('http://127.0.0.1:'+srv.address().port,{waitUntil:'load',timeout:120000});
 await pg.waitForFunction(()=>window.afp309BootReady===true&&window.__afRTest,{},{timeout:90000});
 const guest=pg.locator('button[data-act="guest"]').first();await guest.waitFor({state:'visible'});await guest.click();await guest.waitFor({state:'hidden'});
 await pg.evaluate(()=>window.__afRTest.begin());await pg.waitForFunction(()=>window.__afRTest.ready(),{},{timeout:60000});
 for(const [i,team,edge] of (process.env.HIT_ATLAS_PREVIEW?[[2,'enemy','normal'],[3,'enemy','normal']]:[[0,'ally','normal'],[0,'enemy','normal'],[1,'ally','normal'],[1,'enemy','normal'],[2,'ally','normal'],[2,'enemy','normal'],[3,'ally','normal'],[3,'enemy','normal'],[1,'ally','blocked'],[2,'ally','death']])){
  const label=[i+1,team,edge].join('-'),init=await pg.evaluate(v=>window.__afRTest.setup(...v),[i,team,edge]),trace=[];
  if((team==='ally'||process.env.HIT_ATLAS_PREVIEW)&&edge==='normal')fs.mkdirSync(out+'/'+label,{recursive:true});
  for(let n=0;n<41;n++){
   const r=await pg.evaluate(()=>window.__afRTest.step());trace.push(r);
   if((team==='ally'||process.env.HIT_ATLAS_PREVIEW)&&edge==='normal'&&r.hit.length&&r.t-r.hit[0].time<.46)
     await pg.screenshot({path:out+'/'+label+'/'+String(n).padStart(3,'0')+'.png',clip:{x:process.env.HIT_ATLAS_PREVIEW?210:250,y:72,width:275,height:103}});
  }
  const last=trace.at(-1);assert.ok(trace.every(t=>t.other===650&&t.errors===0),label+' side effect: '+JSON.stringify(trace.at(-1)));
  if(edge==='normal'){
    assert.ok(last.hit.length>0&&last.hp<650,label+' no real hit');
    if(variant==='try'){
      const active=trace.filter(t=>t.animation);
      assert.ok(active.length>=4&&active[0].t===last.hit[0].time,label+' recoil not synchronized');
      assert.ok(active.every(r=>r.animation.kind===init.expected&&r.animation.dir===(team==='ally'?1:-1)),label+' wrong profile or direction');
      assert.ok(team==='ally'?last.rig>0:last.atlas>0,label+' actual renderer did not use recoil');
    }
  }else if(edge==='blocked'){assert.equal(last.hp,650);assert.equal(last.hit.length,0);assert.ok(trace.every(r=>r.animation===null));}
  else {assert.equal(last.hp,0);assert.ok(trace.some(r=>r.fallen));assert.ok(trace.every(r=>r.animation===null));}
  all.push({label,init,trace,errors:errors.slice()});fs.writeFileSync(out+'/traces.json',JSON.stringify(all));
  console.log(label,last.hit.length,last.rig,last.atlas,errors);
 }
 assert.deepEqual(errors,[]); console.log('PASS',variant);
}finally{await browser?.close();srv.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
