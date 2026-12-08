const fs=require('node:fs'),assert=require('node:assert/strict'),{createServer}=require('node:http'),{chromium}=require('playwright');
const [input,out]=process.argv.slice(2), raw=fs.readFileSync(input,'utf8').replace(/\r\n/g,'\n');
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
assert.equal(raw.split(marker).length,2);
const probe=require('./stone-contact-probe.cjs');
const fixture=`
const stoneContactProbe=${probe.toString()};
window.qaBodyPreview=(()=>{
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};
 let subject=null,enemy=null,command='idle',dir=1;
 const longProbe=${Number(process.env.STN_STEPS||68)>66};
 function make(type,team,lane,x,uid){const s=heroStats(type);return {uid,team,lane,x,hp:10000,maxHp:10000,
 speed:0,mass:s.mass,power:s.power,atk:0,cd:100000,attackPeriod:s.period||1,phase:0,heroType:type,level:s.level,isHero:false,
 isRoster:true,spawnedAt:elapsed,showLabelUntil:0,facingDir:team==='ally'?1:-1,dots:{},_af285R:Infinity};}
 return {begin(){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;
 let seed=0x316;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
 try{startGame('arena');}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false;}stop();if(!playing)throw Error('No engine');},
 ready(){draw(0);return window.__AFPBattleSceneArtReady===true;},
 subjectStart(team,lane){
  stop(); elapsed=10;last=performance.now();lastPresentedFrame=last; enemyClock=0;eventClock=0;
  af285ResetBattleEffects();AFX.clear();fallenUnits=[];shots=[];af323Shots=[];af323Resolved=[];combatTexts=[];
  window.__AF321_FORCE_2D=true;af321Mode='2d';
  af330State=0x316;let seed=0x316; Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
  dir=team==='ally'?1:-1;command='idle';
  subject=make('af37_tas_devi',team,lane,.5-dir*.16,701);
  subject.atk=0;subject.cd=9999;subject.speed=0;subject.attackPeriod=.95;
  delete subject._af285R;
  enemy=make('af37_agir_zirhli',team==='ally'?'enemy':'ally',lane,.50,702);
  enemy.cd=.9;enemy.atk=70;enemy.speed=-dir*.025;
  units=[subject];draw(0);
 },
 setMotion(next){
   command=next;
   const direction=next==='reverse'?-dir:dir;
   subject.speed=next==='idle'||next==='stop'||next==='final-stop'?0:direction*.084;
   subject.facingDir=direction;
 },
 status(){const S=subject._af321,V=S?.V,K=S?.K,M=S?.M,r=subject._vis;
   const feet=K&&M&&V?['L','R'].map((side,i)=>{const pt=K.rig['f'+side],f=AF321.apply(M,AF321.BONES.SH[i]*6,pt[0],pt[1]);return [V[0]*f[0]+V[2]*f[1]+V[4],V[1]*f[0]+V[3]*f[1]+V[5]];}):null;
   const soles=K&&M&&V?AF321.BONES.SH.map((bone,i)=>{
   const S=afp286Silh(K), target=K.rig[i?'fR':'fL'][1]-8;
   let y=-1e9;
   for(const q of S)if(q[1]>target&&[0,1,2,3].some(j=>q[2+j]===bone&&q[6+j]>=.5))y=Math.max(y,afp286PosY(M,q)*V[3]+V[5]);
   return y;
  }):[];
  const soleContact=K&&M&&V&&r?stoneContactProbe(M,V,K,afp286Silh(K),AF321.BONES.SH,(...a)=>AF321.apply(...a),afp286PosY,r.y):null;
  return {command,soleContact,soles,p:S?.p,sf:S?.sf,k:S?.V?.[0],phase:subject._af285S||0,enemyStun:enemy.stunUntil||0, effects:af285Fx.filter(f=>f.card==='af37_tas_devi').map(f=>[f.k,f.x0,f.lane,f.team,f.a,f.b]),quake:afV310QuakeQueue.map(f=>[f.lane,f.team,f.wave]),t:elapsed,kind:K?.name,fit:K?.mesh?.nv,hp:subject.hp,enemyHp:enemy.hp,x:subject.x,enemyX:enemy.x,facing:subject.facingDir,hits:subject._afHits||0,hurt:S?.hurt||0,walk:S?.wW||0,tau:S?.tau??null,feet,vis:r?{x:r.x,y:r.y,top:r.top,px:r.px}:null,err:window.__afLastDrawError||null};
 },
 warm(){draw(0);return this.status();},
 step(){stop();enemyClock=0;eventClock=0;enemyEnergy=0;enemyGoldClock=0;tick(last+40);stop();return this.status();},
 stop(){stop();playing=false;}
 };
})();
`;
const doc=raw.replace(marker,fixture+marker);
(async()=>{
fs.mkdirSync(out,{recursive:true});const server=createServer((_,res)=>{res.writeHead(200,{'Content-Type':'text/html; charset=utf-8'});res.end(doc);});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM||undefined,args:['--no-sandbox']});
 const page=await browser.newPage({viewport:{width:740,height:360}}),errors=[];
 page.on('pageerror',e=>errors.push(String(e)));
 await page.addInitScript(()=>localStorage.setItem('afpFtueOffV1','1'));
 await page.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
 await page.goto('http://127.0.0.1:'+server.address().port,{waitUntil:'load',timeout:120000});
 await page.waitForFunction(()=>window.afp309BootReady===true&&!!window.qaBodyPreview,{},{timeout:90000});
 const guest=page.locator('button[data-act="guest"]').first();await guest.waitFor({state:'visible'});await guest.click();await guest.waitFor({state:'hidden'});
 await page.evaluate(()=>qaBodyPreview.begin());await page.waitForFunction(()=>qaBodyPreview.ready(),{},{timeout:60000});



 const m=[];
 for(const [w,team,lane] of [[740,'ally',1],[740,'enemy',1],[800,'ally',1],[800,'enemy',1]]){
  await page.setViewportSize({width:w,height:360});
  await page.evaluate(([t,l])=>qaBodyPreview.subjectStart(t,l),[team,lane]);
  await page.waitForFunction(()=>qaBodyPreview.warm().kind==='af317_tas_body_candidate',{},{timeout:22000});
  const folder=out+'/'+w+'-'+team;fs.mkdirSync(folder,{recursive:true});
  const trace=[];
  for(const [command,count] of [['idle',15],['forward',36],['stop',20]]){
   await page.evaluate(command=>qaBodyPreview.setMotion(command),command);
   for(let i=0;i<count;i++){
    const p=await page.evaluate(()=>qaBodyPreview.step());trace.push(p);
    assert(!p.err&&p.vis&&p.feet&&p.soles?.length===2&&p.soles.every(Number.isFinite)&&Number.isFinite(p.p)&&Number.isFinite(p.sf)&&p.soleContact?.length===2);
    await page.screenshot({path:folder+'/'+String(trace.length-1).padStart(3,'0')+'.jpg',type:'jpeg',quality:94});
   }
  }
  m.push({w,team,lane,trace});
  fs.writeFileSync(out+'/contact-transition.json',JSON.stringify(m));console.log(w,team,trace[0].x,trace.at(-1).x);
 }
 assert.deepEqual(errors,[]);
 }finally{await browser?.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
