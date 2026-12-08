const fs=require('node:fs'),assert=require('node:assert/strict'),{createServer}=require('node:http'),{chromium}=require('playwright');
const [input,out]=process.argv.slice(2), raw=fs.readFileSync(input,'utf8').replace(/\r\n/g,'\n');
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
assert.equal(raw.split(marker).length,2);
const fixture=`
window.qaBodyPreview=(()=>{
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};
 let subject=null,enemy=null, injected=false, counter=0;
 const longProbe=${Number(process.env.STN_STEPS||68)>66};
 function make(type,team,lane,x,uid){const s=heroStats(type);return {uid,team,lane,x,hp:10000,maxHp:10000,
 speed:0,mass:s.mass,power:s.power,atk:0,cd:100000,attackPeriod:s.period||1,phase:0,heroType:type,level:s.level,isHero:false,
 isRoster:true,spawnedAt:elapsed,showLabelUntil:0,facingDir:team==='ally'?1:-1,dots:{},_af285R:Infinity};}
 return {begin(){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;
 try{startGame('arena');}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false;}stop();if(!playing)throw Error('No engine');},
 ready(){draw(0);return window.__AFPBattleSceneArtReady===true;},
 subjectStart(team,lane,simultaneous){
  stop(); injected=false; counter=0; elapsed=10;last=performance.now();lastPresentedFrame=last; enemyClock=0;eventClock=0;
  af285ResetBattleEffects();AFX.clear();fallenUnits=[];shots=[];af323Shots=[];af323Resolved=[];combatTexts=[];
  window.__AF321_FORCE_2D=true;af321Mode='2d';
  af330State=0x316;let seed=0x316; Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
  const dir=team==='ally'?1:-1;
  subject=make('af37_orman_okcu',team,lane,.5-dir*.23,701);
  subject.atk=100;subject.cd=.20;subject.speed=dir*.084;subject.attackPeriod=.95;

  enemy=make('af37_agir_zirhli',team==='ally'?'enemy':'ally',lane,.50,702);
  enemy.cd=100;enemy.atk=70;enemy.speed=-dir*.025;
  units=[subject,enemy];draw(0);
 },
 status(){const S=subject._af321,V=S?.V,K=S?.K,M=S?.M,r=subject._vis;
   const feet=K&&M&&V?['L','R'].map((side,i)=>{const pt=K.rig['f'+side],f=AF321.apply(M,AF321.BONES.SH[i]*6,pt[0],pt[1]);return [V[0]*f[0]+V[2]*f[1]+V[4],V[1]*f[0]+V[3]*f[1]+V[5]];}):null;
   return {phase:subject._af285S||0,enemyStun:enemy.stunUntil||0, hitAt:subject._afHitAt??null,graves:fallenUnits.filter(f=>f.grave).length,aliveTarget:units.includes(enemy),counter, andSync:S?.fire||0,
 flights:af323Shots.filter(v=>v.u===subject).map(p=>({kind:p.kind,t0:p.t0,t1:p.t1,x0:p.x0,y0:p.y0,age:elapsed-p.t0,target:p.target?.uid})),
 resolved:af323Resolved.filter(v=>v.u===subject).map(p=>({t0:p.t0,t1:p.t1,done:p.resolvedAt,hit:!p.fizzled,lx:p.lx,ly:p.ly,kind:p.kind})),
 muzzle:r?{x:r.muzzleX,y:r.muzzleY}:null,
 enemyHits:enemy._afHits||0,enemyHitAt:enemy._afHitAt??null,enemyHurt:enemy._af321?.hurt||0,attackWeight:S?.wA||0, effects:af285Fx.filter(f=>f.card==='af37_tas_devi').map(f=>[f.k,f.x0,f.lane,f.team,f.a,f.b]),quake:afV310QuakeQueue.map(f=>[f.lane,f.team,f.wave]),t:elapsed,kind:K?.name,fit:K?.mesh?.nv,hp:subject.hp,enemyHp:enemy.hp,x:subject.x,enemyX:enemy.x,facing:subject.facingDir,hits:subject._afHits||0,hurt:S?.hurt||0,walk:S?.wW||0,tau:S?.tau??null,feet,vis:r?{x:r.x,y:r.y,top:r.top,px:r.px}:null,err:window.__afLastDrawError||null};
 },
 warm(){draw(0);return this.status();},
 step(simultaneous){stop();if(simultaneous&&!injected&&af323Shots.some(p=>p.u===subject)){
 const old=enemy.hp;af327DealDamage(enemy,old*2,{team:subject.team,kind:'hit',key:'qa-local'});counter=old-enemy.hp;injected=true;
 }enemyClock=0;eventClock=0;enemyEnergy=0;enemyGoldClock=0;tick(last+40);stop();return this.status();},
 delayed(){elapsed+=.16;draw(.16);return this.status();},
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
 for(const [w,team,lane,simultaneous] of [[Number(process.env.AF_WIDTH||740), process.env.AF_TEAM||'ally', Number(process.env.AF_LANE||1), process.env.SIMUL==='1']]){
  await page.setViewportSize({width:w,height:360});
  await page.evaluate(([t,l,z])=>qaBodyPreview.subjectStart(t,l,z),[team,lane,simultaneous]);
  await page.waitForFunction(c=>qaBodyPreview.warm().kind===(c?'af317_tas_body_candidate':'af37_orman_okcu'),process.env.STN==='1',{timeout:22000});
  const trace=[];let first=-1;
  for(let i=0;i<115;i++){
   const p=await page.evaluate(q=>qaBodyPreview.step(q),simultaneous);trace.push(p);
   assert(!p.err&&p.vis);
   if(p.resolved.length&&first<0)first=i;
   if(p.flights.length||first>=0&&i-first<8)await page.screenshot({path:out+'/'+String(i).padStart(3,'0')+'.jpg',type:'jpeg',quality:87});
   if(first>=0&&i>first+12)break;
  }
  assert(first>0&&trace[first].enemyHp===0&&trace[first].enemyHp===trace[first-1].enemyHp&&trace[first].resolved[0].hit===false);assert(trace[first].graves===1&&!trace[first].aliveTarget);
  fs.writeFileSync(out+'/clip.json',JSON.stringify({w,team,lane,simultaneous,first,trace}));
  console.log(w,team,lane,simultaneous,first);
 }
 assert.deepEqual(errors,[]);
 }finally{await browser?.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});

