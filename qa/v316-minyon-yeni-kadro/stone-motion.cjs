const fs=require('node:fs'),assert=require('node:assert/strict'),{createServer}=require('node:http'),{chromium}=require('playwright');
const [input,out]=process.argv.slice(2), raw=fs.readFileSync(input,'utf8').replace(/\r\n/g,'\n');
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
assert.equal(raw.split(marker).length,2);
const fixture=`
window.qaBodyPreview=(()=>{
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};
 let subject=null,enemy=null;
 const longProbe=${Number(process.env.STN_STEPS||66)>66};
 function make(type,team,lane,x,uid){const s=heroStats(type);return {uid,team,lane,x,hp:10000,maxHp:10000,
 speed:0,mass:s.mass,power:s.power,atk:0,cd:100000,attackPeriod:s.period||1,phase:0,heroType:type,level:s.level,isHero:false,
 isRoster:true,spawnedAt:elapsed,showLabelUntil:0,facingDir:team==='ally'?1:-1,dots:{},_af285R:Infinity};}
 return {begin(){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;
 try{startGame('arena');}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false;}stop();if(!playing)throw Error('No engine');},
 ready(){draw(0);return window.__AFPBattleSceneArtReady===true;},
 subjectStart(team){
  stop(); elapsed=10;last=performance.now();lastPresentedFrame=last; enemyClock=0;eventClock=0;
  af285ResetBattleEffects();AFX.clear();fallenUnits=[];shots=[];af323Shots=[];af323Resolved=[];combatTexts=[];
  window.__AF321_FORCE_2D=true;af321Mode='2d';
  af330State=0x316;let seed=0x316; Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
  const dir=team==='ally'?1:-1;
  subject=make('af37_tas_devi',team,1,team==='ally'?.34:.66,longProbe?701:1);
  subject.speed=dir*.1;subject.atk=100;subject.cd=.25;subject.attackPeriod=.9;
  enemy=make('af37_tas_devi',team==='ally'?'enemy':'ally',1,.50,longProbe?702:2);enemy.atk=100;enemy.cd=.74;enemy.speed=-dir*.035;enemy.attackPeriod=.82;
  units=[subject,enemy];draw(0);
 },
 status(){const S=subject._af321,V=S?.V,K=S?.K,M=S?.M,r=subject._vis;
   const feet=K&&M&&V?['L','R'].map((side,i)=>{const pt=K.rig['f'+side],f=AF321.apply(M,AF321.BONES.SH[i]*6,pt[0],pt[1]);return [V[0]*f[0]+V[2]*f[1]+V[4],V[1]*f[0]+V[3]*f[1]+V[5]];}):null;
   return {t:elapsed,kind:K?.name,fit:K?.mesh?.nv,hp:subject.hp,enemyHp:enemy.hp,x:subject.x,enemyX:enemy.x,facing:subject.facingDir,hits:subject._afHits||0,hurt:S?.hurt||0,walk:S?.wW||0,tau:S?.tau??null,feet,vis:r?{x:r.x,y:r.y,top:r.top,px:r.px}:null,err:window.__afLastDrawError||null};
 },
 warm(){draw(0);return this.status();},
 step(){stop();enemyClock=0;eventClock=0;if(longProbe){enemyEnergy=0;enemyGoldClock=0;}tick(last+40);stop();return this.status();},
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
 for (const [w,team] of [[740,'ally'],[800,'enemy']]){
  await page.setViewportSize({width:w,height:360});
  await page.evaluate(t=>qaBodyPreview.subjectStart(t),team);
  const isCandidate=process.env.STN==='1';
  await page.waitForFunction(c=>qaBodyPreview.warm().kind===(c?'af317_tas_body_candidate':'af37_tas_devi'),isCandidate,{timeout:22000});
  const trace=[],images={};
  for(let i=0;i<Number(process.env.STN_STEPS||66);i++){
   const p=await page.evaluate(()=>qaBodyPreview.step());trace.push(p);
   assert(!p.err && p.vis && p.feet);
   if(p.walk>=.45&&images.walk==null){await page.screenshot({path:out+'/'+w+'-walk.png'});images.walk=i;}
   if(p.tau!==null&&p.tau>=0&&p.tau<.25&&p.hits>0&&images.attack==null){await page.screenshot({path:out+'/'+w+'-attack.png'});images.attack=i;}
   if(p.hurt>.05&&images.hurt==null){await page.screenshot({path:out+'/'+w+'-hurt.png'});images.hurt=i;}
  }
  m.push({w,team,images,trace});fs.writeFileSync(out+"/movement.json",JSON.stringify(m,null,2));
  assert(images.walk!=null&&images.attack!=null&&images.hurt!=null,JSON.stringify(images));
  assert(trace.at(-1).hits>=1&&trace.at(-1).enemyHp<trace[0].enemyHp&&trace.at(-1).hp<trace[0].hp);
  fs.writeFileSync(out+'/movement.json',JSON.stringify(m,null,2));console.log(w,team,images,trace.at(-1).hits,trace.at(-1).fit);
 }
 assert.deepEqual(errors,[]);
 }finally{await browser?.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
