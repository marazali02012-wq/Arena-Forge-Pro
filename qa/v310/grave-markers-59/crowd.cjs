'use strict';
const fs=require('node:fs'), path=require('node:path'), assert=require('node:assert/strict');
const {chromium}=require('playwright'), {createServer}=require('node:http');
const [html,out,width='740',team='ally']=process.argv.slice(2);
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const appendix=`
window.afGraveQA=(()=>{
let lastHits=[],paints=[],bodyCalls=0,enabled=false;
const p=CanvasRenderingContext2D.prototype.drawImage;
CanvasRenderingContext2D.prototype.drawImage=function(...a){
  if(enabled&&this===ctx&&a.length===9&&typeof afGraveArt!=='undefined'&&a[0]===afGraveArt){
    paints.push([a[1]/72+8*a[2]/72,a[5]+.49*a[7],a[6]+.885*a[8],a[7],ctx.globalAlpha]);
  }
  return p.apply(this,a);
};
window.__afQACorpse=()=>{if(enabled)bodyCalls++;};
function stop(){if(af316Raf)cancelAnimationFrame(af316Raf);}
function tickOne(){stop();enemyClock=0;eventClock=0;tick(last+40);stop();}
function make(type,team,lane,x){
 const s=heroStats(type);
 return {uid:af330Uid({}),team,lane,x,hp:1,maxHp:s.hp,speed:0,mass:s.mass,power:s.power,atk:s.atk,cd:100000,attackPeriod:s.period,
   phase:0,heroType:type,level:s.level,isHero:false,isRoster:true,spawnedAt:elapsed,showLabelUntil:0,
   facingDir:team==='ally'?1:-1,dots:{},_af285R:Infinity};
}
return {
 begin(){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;
   try{startGame('arena');}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false;}
   stop();if(!playing)throw Error('no engine');},
 ready(){draw(.016);return !!battlefieldCacheCanvas&&!!battlefieldCacheKey&&window.__AFPBattleSceneFrameReady===true;},
 crowd(ids){
   stop();playing=true;battlePaused=false;gameMode='arena';gameSpeed=1;elapsed=10;
   window.__AFPOnlineContext=null;af285ResetBattleEffects();shots=[];particles=[];combatTexts=[];fallenUnits=[];
   AFX.clear();last=performance.now();lastPresentedFrame=last;
   units=ids.map((type,i)=>make(type,i%2?'enemy':'ally',i%3,.13+.062*Math.floor(i/3)));
   tickOne();
   for(const u of units.slice())af327DealDamage(u,250,{team:u.team==='ally'?'enemy':'ally',kind:'spell',text:false});
   paints=[];bodyCalls=0;enabled=true;tickOne();
   const r={units:units.length,markers:new Set(paints.map(x=>x[0])).size,drawn:paints.length,bodyCalls,queue:fallenUnits.length};
   for(let i=0;i<29;i++)tickOne();
   enabled=false;r.expired=fallenUnits.length===0;return r;
 },
 run(id,team,lane,kind='card'){
   stop();playing=true;battlePaused=false;gameMode='arena';gameSpeed=1;elapsed=10;
   enemyClock=0;eventClock=0;window.__AFPOnlineContext=null;window.__afSeed=0x310001;af330State=0x310001;
   let q=0x310001;Math.random=()=>{q=(Math.imul(q,1664525)+1013904223)>>>0;return q/4294967296;};
   af285ResetBattleEffects();af323Shots=[];af323Resolved=[];shots=[];particles=[];combatTexts=[];fallenUnits=[];units=[];
   AFX.clear();last=performance.now();lastPresentedFrame=last;
   const x=team==='ally'?.382:.618,actor=make(id,team,lane,x);
   if(kind==='boss')actor.isBoss=true;
   if(kind==='barrier')actor.isBarrier=true;
   units=[actor];tickOne();tickOne();
   paints=[];bodyCalls=0;enabled=true;
   const errors=window.__arenaForgeTickErrors||0,other=team==='ally'?'enemy':'ally';
   const dis=af327DealDamage(actor,100,{team:other,kind:'spell',key:'qa_fall_single',text:false}),old=actor.hp;
   tickOne();
   const f=fallenUnits[0], first=paints.slice(), direct=first[0]||null;
   const expected=[laneX(x),laneY(lane,laneX(x))+1], gone=!units.includes(actor);
   const corpse=f?{team:f.team,heroType:f.heroType,life:f.max,graveTile:f.graveTile??null,x:f.x,lane:f.lane}:null;
   const after=[af327Own(af327S).slice(),af327FoePortal(af327S).slice()];
   for(let i=0;i<28;i++)tickOne();
   enabled=false;
   return {id,team,lane,kind,damage:dis,afterDamage:old,gone,expected,corpse,
     initial:direct,paintCount:paints.length,bodyCalls,expired:!fallenUnits.length,last:paints.at(-1)||null,
     errors:(window.__arenaForgeTickErrors||0)-errors,portals:after};
 }
};
})();
`;
async function main(){
 const s=fs.readFileSync(html,'utf8');assert.equal(s.split(marker).length,2);
 const doc=s.replace(marker,appendix+marker).replace('if(f.heroType&&window.AFNewMinions.drawFallen','if(f.heroType&&(window.__afQACorpse?.(),true)&&window.AFNewMinions.drawFallen');
 const server=createServer((_,r)=>{r.setHeader('Content-Type','text/html; charset=utf-8');r.end(doc);});
 await new Promise(r=>server.listen(0,'127.0.0.1',r));
 let br;
 try{
 br=await chromium.launch({executablePath:process.env.B,args:['--no-sandbox']});
 const pg=await br.newPage({viewport:{width:+width,height:360}}),errors=[];
 pg.on('pageerror',e=>errors.push(String(e)));
 await pg.addInitScript(()=>localStorage.setItem('afpFtueOffV1','1'));
 await pg.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
 await pg.goto('http://127.0.0.1:'+server.address().port,{waitUntil:'load',timeout:120000});
 await pg.waitForFunction(()=>window.afp309BootReady===true&&window.afGraveQA,{},{timeout:90000});
 const guest=pg.locator('button[data-act="guest"]').first();await guest.waitFor({state:'visible'});await guest.click();await guest.waitFor({state:'hidden'});
 await pg.evaluate(()=>window.afGraveQA.begin());await pg.waitForFunction(()=>window.afGraveQA.ready(),{},{timeout:60000});
 const ids=JSON.parse(fs.readFileSync(path.join(__dirname,'markers.json'),'utf8')).slice(0,36).map(x=>x.id);
 const r=await pg.evaluate(ids=>window.afGraveQA.crowd(ids),ids);
 assert.deepEqual(r,{units:0,markers:36,drawn:36,bodyCalls:0,queue:36,expired:true});
 assert.deepEqual(errors,[]);fs.writeFileSync(out,JSON.stringify(r,null,2)+'\n');
 } finally {await br?.close();server.close();}
}
main().catch(e=>{console.error(e);process.exitCode=1;});
