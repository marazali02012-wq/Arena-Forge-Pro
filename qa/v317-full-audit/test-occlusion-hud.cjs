const fs=require('node:fs'),assert=require('node:assert/strict'),{createServer}=require('node:http'),{chromium}=require('playwright');
const [input,out]=process.argv.slice(2), raw=fs.readFileSync(input,'utf8').replace(/\r\n/g,'\n');
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
assert.equal(raw.split(marker).length,2);
const fixture=`
window.qaBodyPreview=(()=>{
 let tracked=[], savedFlush=null, calls=0, renderOrder=[];
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};
 let subject=null,enemy=null;
 const longProbe=${Number(process.env.STN_STEPS||68)>66};
 function make(type,team,lane,x,uid){const s=heroStats(type);return {uid,team,lane,x,hp:10000,maxHp:10000,
 speed:0,mass:s.mass,power:s.power,atk:0,cd:100000,attackPeriod:s.period||1,phase:0,heroType:type,level:s.level,isHero:false,
 isRoster:true,spawnedAt:elapsed,showLabelUntil:0,facingDir:team==='ally'?1:-1,dots:{},_af285R:Infinity};}
 return {begin(){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;
 try{startGame('arena');}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false;}stop();if(!playing)throw Error('No engine');},
 ready(){draw(0);return window.__AFPBattleSceneArtReady===true;},
 testSetup(mode, test){
  stop();
  elapsed=10;last=performance.now();lastPresentedFrame=last;
  enemyClock=0;eventClock=0;af285ResetBattleEffects();AFX.clear();fallenUnits=[];shots=[];af323Shots=[];combatTexts=[];
  window.__AF321_FORCE_2D=mode==='2d';
  if(mode==='gl'&&!AF321.hasGL())throw Error('no GL');
  af321Mode=mode;
  const stone=make('af37_tas_devi','ally',test==='front'?0:1,.5,21101);
  const small=make('afn_zincir_kiran','enemy',test==='front'?1:0,.5,21102);
  units=[stone,small];tracked=[stone,small];
  if(!savedFlush){
  savedFlush=AF321.flush;AF321.flush=function(...args){calls++;renderOrder.push('webgl');return savedFlush.apply(this,args);};
  const old=afpDrawAtlasUnit;afpDrawAtlasUnit=function(u,...args){const ok=old(u,...args);if(ok&&u.uid===21102)renderOrder.push('canvas');return ok;};
 }
  for(const u of tracked){u._af285R=Infinity;u.attackPulse=0;}
  return true;
 },
 testFrame(delta,hit,step){
  if(Number.isFinite(step)){tracked[1].x=.34+step*.012;tracked[1].animMove=.78;}
  elapsed+=delta;
  if(hit){for(const u of tracked){u.hp-=45;u.hitFlash=.18;}}
  calls=0;renderOrder=[];draw(0);
  return {calls,renderOrder:renderOrder.slice(),mode:af321Mode,err:window.__afLastDrawError||null,positions:tracked.map(u=>({hp:u.hp,x:u.x,lane:u.lane,kind:u._af321?.K?.name||null,custom:window.AFNewMinions.has(u.heroType),hud:afp297ShowHealth(u),drawnHud:afp297ShowHealth(u)&&!af382HudHidden.has(u),hurt:u._af321?.hurt||0,flash:u.hitFlash||0,vis:u._vis?{x:u._vis.x,y:u._vis.y,px:u._vis.px,top:u._vis.top}:null}))};
 },
 stop(){stop();playing=false;}
 };
})();
`;
const gate="if(software){diag.gl=false;diag.glError='software-webgl-canvas';gl=null;glCanvas=null;return false;}";
assert.equal(raw.split(gate).length,2);
// TEST ONLY: exercise the same GL shader with SwiftShader, not a hardware/performance claim.
const doc=raw.replace(gate,"if(software&&!window.__qaOnlySoftwareGL){diag.gl=false;diag.glError='software-webgl-canvas';gl=null;glCanvas=null;return false;}").replace(marker,fixture+marker);
(async()=>{
fs.mkdirSync(out,{recursive:true});const server=createServer((_,res)=>{res.writeHead(200,{'Content-Type':'text/html; charset=utf-8'});res.end(doc);});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM||undefined,args:['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const page=await browser.newPage({viewport:{width:740,height:360}}),errors=[];
 page.on('pageerror',e=>errors.push(String(e)));
 await page.addInitScript(()=>{window.__qaOnlySoftwareGL=true;localStorage.setItem('afpFtueOffV1','1');});
 await page.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
 await page.goto('http://127.0.0.1:'+server.address().port,{waitUntil:'load',timeout:120000});
 await page.waitForFunction(()=>window.afp309BootReady===true&&!!window.qaBodyPreview,{},{timeout:90000});
 const guest=page.locator('button[data-act="guest"]').first();await guest.waitFor({state:'visible'});await guest.click();await guest.waitFor({state:'hidden'});
 await page.evaluate(()=>qaBodyPreview.begin());await page.waitForFunction(()=>qaBodyPreview.ready(),{},{timeout:60000});



 const m=[];
 for (const mode of ['2d'])for(const type of ['front','back']){
  await page.evaluate(([a,b])=>qaBodyPreview.testSetup(a,b),[mode,type]);
  let initial;
  for(let i=0;i<16;i++){initial=await page.evaluate(()=>qaBodyPreview.testFrame(0,false));await page.waitForTimeout(45);}
  assert(initial.positions.every(p=>p.vis));assert.equal(initial.mode,mode);
  assert.equal(initial.positions[0].kind,'af37_tas_devi');assert(initial.positions[1].custom&&!initial.positions[1].kind);
  assert(!initial.err);
  await page.screenshot({path:out+'/'+mode+'-'+type+'.png'});
  const seq=[];
  for(let i=0;i<28;i++){const o=await page.evaluate(i=>qaBodyPreview.testFrame(.040,false,i),i);seq.push(o);if([6,13,14,21].includes(i))await page.screenshot({path:out+'/'+mode+'-'+type+'-'+i+'.png'});}
  for(const [dt,hit] of []){
   const s=await page.evaluate(([d,h])=>qaBodyPreview.testFrame(d,h),[dt,hit]);assert(!s.err);seq.push(s);
   if(dt===.032)await page.screenshot({path:out+'/'+mode+'-'+type+'-hurt.png'});
  }
  m.push({mode,type,initial,seq});fs.writeFileSync(out+'/RESULTS.json',JSON.stringify(m,null,2));console.log(mode,type,initial.calls,initial.positions.map(p=>p.vis),seq.map(k=>k.positions[0].hurt));
 }
 fs.writeFileSync(out+'/RESULTS.json',JSON.stringify(m,null,2));
 assert.deepEqual(errors,[]);
 }finally{await browser?.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
