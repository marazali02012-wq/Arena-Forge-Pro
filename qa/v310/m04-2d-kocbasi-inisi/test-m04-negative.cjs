'use strict';
// Controlled real-engine M04 baseline; no production changes.
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const {createServer}=require('node:http'),{chromium}=require('playwright');
const [html,out='ram-evidence']=process.argv.slice(2);
fs.mkdirSync(out,{recursive:true});
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
let probe=`
window.af310RamQA=(()=>{
 const id='afn_sicrayan_kocbasi';let g=null;
 const key=__RAM_PREFIXES__;
 const img=CanvasRenderingContext2D.prototype.drawImage;
 CanvasRenderingContext2D.prototype.drawImage=function(im,...a){
    const r=img.call(this,im,...a),start=(im._afSrc||im.src||'').slice(0,85),k=key.findIndex(s=>s===start);
    if(g&&k>=0&&a.length===8&&a[2]>0&&a[3]>0){
      const m=this.getTransform();
      g.tiles.push({state:['idle','walk','attack'][k],frame:Math.round(a[0]/a[2])+4*Math.round(a[1]/a[3]),tilt:Math.atan2(m.b,Math.abs(m.a)),x:m.e});
    }
    return r;
 };
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};
 const dmg=af285Dmg;
 af285Dmg=function(u,v,amount,...args){const before=v.hp,ret=dmg.call(this,u,v,amount,...args);
   if(g&&u===g.actor)g.hits.push({uid:v.uid,before,after:v.hp,t:elapsed,amount,actorX:u.x,targetX:v.x,atk:u.atk,lane:v.lane});return ret;};
 function make(card,team,lane,x,uid){
   const s=heroStats(card),hp=uid===1||uid===6?s.hp:10000;
   return {uid,team,lane,x,hp,maxHp:hp,speed:0,mass:s.mass,power:s.power,atk:s.atk,cd:100000,attackPeriod:s.period,
     phase:0,heroType:card,level:s.level,isHero:false,isRoster:true,spawnedAt:elapsed,showLabelUntil:0,
     facingDir:team==='ally'?1:-1,dots:{},_af285R:uid===1?10:Infinity};
 }
 function status(u){return {uid:u.uid,x:u.x,hp:u.hp,dr:u.dr||0,drUntil:u.drUntil||0,absorb:u.absorb||0,absorbUntil:u.absorbUntil||0};}
 return {
  begin(){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;
    try{startGame('arena');}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false;}
    stop();if(!playing)throw Error('no engine');},
  ready(){draw(.016);return !!battlefieldCacheCanvas&&!!battlefieldCacheKey&&window.__AFPBattleSceneFrameReady===true;},
  setup(team,lane){
    stop();playing=true;battlePaused=false;gameMode='arena';gameSpeed=1;elapsed=10;
    let seed=0x310004;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};enemyClock=0;eventClock=0;window.__AFPOnlineContext=null;window.__afSeed=0x310002;af330State=0x310002;
    af285ResetBattleEffects();af323Shots=[];af323Resolved=[];shots=[];particles=[];combatTexts=[];fallenUnits=[];
    const dir=team==='ally'?1:-1,foe=team==='ally'?'enemy':'ally',x=.5;
    const actor=make(id,team,lane,x,1);
    const targets=[.21,.24,.27,.30,.44].map((d,i)=>make('af37_kilicli_asker',foe,lane,x+dir*d,i+2));
    for(const v of targets){v.hp=10000;v.maxHp=10000;}
    const other=make('af37_kilicli_asker',foe,(lane+1)%3,x+dir*.24,8);
    units=[actor,...targets,other];g={actor,targets,other,hits:[],events:[],tiles:[],errors:window.__arenaForgeTickErrors||0};
    last=performance.now();lastPresentedFrame=last;draw(.016);
    return {actor:status(actor),atk:actor.atk,kind:af320Resolve(actor).kind,atlas:window.AFNewMinions.has(id),targets:targets.map(status),other:status(other)};
  },
  step(){stop();g.tiles=[];enemyClock=0;eventClock=0;tick(last+40);stop();
    const u=g.actor,P=af285PoseOf(u),v=u._vis;
    for(const f of af285Fx.filter(f=>f.card===id))if(!g.events.some(e=>e.id===f.id))g.events.push({id:f.id,k:f.k,t:f.t0,life:f.life,x:f.x0,a:f.a,b:f.b,lib:f.k==='lib'?AF285_LIBKEYS[Math.floor(f.a)]:null});
    return {tiles:g.tiles,poseFrame:P?.pose.frame??null,poseState:P?.pose.state??null,tilt:P?.pose.ramPose?.tilt??0,t:elapsed,phase:P?.s||0,p:P?.p||0,poseDY:P?.pose.dy||0,travel:u._af285C?.data.travel||null,
      vis:v?{x:v.x,y:v.y,px:v.px,ground:laneY(u.lane,laneX(u.x))}:null,
      hits:g.hits.slice(),events:g.events.slice(),actor:status(u),targets:g.targets.map(status),other:status(g.other),errors:(window.__arenaForgeTickErrors||0)-g.errors};
  },
  close(){g.targets[0].x=g.actor.x+.018;},
  interrupt(){g.actor.stunUntil=elapsed+3;},
  end(){stop();g=null;playing=false;}
 };
})();
`;
async function main(){
 const s=fs.readFileSync(html,'utf8');assert.equal(s.split(marker).length,2);
 const key=['idle','walk','attack'].map(k=>s.match(new RegExp('"afn_sicrayan_kocbasi/'+k+'":"(data:image/webp;base64,[^"]+)'))?.[1].slice(0,85));
 assert.ok(key.every(Boolean)&&new Set(key).size===3);
 const pageHtml=s.replace(marker,probe.replace('__RAM_PREFIXES__',JSON.stringify(key))+marker);
 const server=createServer((req,res)=>{res.writeHead(200,{'Content-Type':'text/html; charset=utf-8'});res.end(pageHtml);});
 await new Promise(r=>server.listen(0,'127.0.0.1',r));let browser;const results=[];
 try{
  browser=await chromium.launch({executablePath:process.env.B,args:['--no-sandbox']});
  const page=await browser.newPage({viewport:{width:740,height:360}}),errors=[];
  page.on('pageerror',e=>errors.push(String(e)));
  await page.addInitScript(()=>localStorage.setItem('afpFtueOffV1','1'));
  await page.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
  await page.goto('http://127.0.0.1:'+server.address().port,{waitUntil:'load',timeout:120000});
  await page.waitForFunction(()=>window.afp309BootReady===true&&!!window.af310RamQA,{},{timeout:90000});
  const guest=page.locator('button[data-act="guest"]').first();await guest.waitFor({state:'visible'});await guest.click();await guest.waitFor({state:'hidden'});
  await page.evaluate(()=>window.af310RamQA.begin());await page.waitForFunction(()=>window.af310RamQA.ready(),{},{timeout:60000});

  const result=await page.evaluate(()=>{
    const q=window.af310RamQA;
    q.setup('ally',1);q.close();let close=[];
    for(let i=0;i<40;i++)close.push(q.step());
    q.setup('ally',1);let cancel=[],stunned=false;
    for(let i=0;i<42;i++){
      const r=q.step();cancel.push(r);
      if(r.phase===1&&!stunned){q.interrupt();stunned=true;}
    }
    return {close:{air:close.some(v=>v.poseDY<-.02),travel:close.find(v=>v.travel)?.travel,hits:close.at(-1).hits.length,errors:close.at(-1).errors},
      cancel:{started:stunned,air:cancel.some(v=>v.phase===2),hits:cancel.at(-1).hits.length,errors:cancel.at(-1).errors}};
  });
  assert.equal(result.close.air,false);
  assert.ok(result.close.travel&&result.close.travel.from===result.close.travel.to&&result.close.hits>0);
  assert.deepEqual(result.cancel,{started:true,air:false,hits:0,errors:0});
  assert.equal(result.close.errors,0);
  fs.writeFileSync(path.join(out,'negative.json'),JSON.stringify(result,null,2)+'\n');
  console.log(result);
 }finally{await browser?.close();server.close();}
}
main().catch(e=>{console.error(e);fs.writeFileSync(path.join(out,'failure.txt'),String(e.stack||e));process.exitCode=1;});
