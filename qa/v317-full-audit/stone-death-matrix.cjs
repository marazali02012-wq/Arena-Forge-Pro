const fs=require('node:fs'),assert=require('node:assert/strict'),{createServer}=require('node:http'),{chromium}=require('playwright');
const [input,out]=process.argv.slice(2), raw=fs.readFileSync(input,'utf8').replace(/\r\n/g,'\n');
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
assert.equal(raw.split(marker).length,2);
const fixture=`
window.qaReaction=(()=>{
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};
 let victim,overlay,frames=[];
 const old=af311DrawGrave;
 af311DrawGrave=function(f,x,y,a){frames.push({id:f.graveId,x,y,alpha:ctx.globalAlpha});return old(f,x,y,a);};
 function make(type,team,lane,x,uid){const s=heroStats(type);return {uid,team,lane,x,hp:10000,maxHp:10000,
 speed:0,mass:s.mass,power:s.power,atk:0,cd:100000,attackPeriod:s.period||1,phase:0,heroType:type,level:s.level,isHero:false,
 isRoster:true,spawnedAt:elapsed,showLabelUntil:0,facingDir:team==='ally'?1:-1,dots:{},_af285R:Infinity};}
 return {begin(){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;
 try{startGame('arena');}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false;}stop();if(!playing)throw Error('No engine');},
 ready(){draw(0);return window.__AFPBattleSceneArtReady===true;},
 setup(type,team,lane,blocked,legacy=false){
 stop();playing=true;battlePaused=false;gameMode='arena';gameSpeed=1;elapsed=10;enemyClock=0;eventClock=0;af330State=0x315;let q=0x315;
 Math.random=()=>{q=(Math.imul(q,1664525)+1013904223)>>>0;return q/4294967296;};
 window.__AF321_FORCE_2D=true;af321Mode=legacy?'legacy':'2d';
 af285ResetBattleEffects();AFX.clear();af323Shots=[];af323Resolved=[];shots=[];particles=[];combatTexts=[];fallenUnits=[];
 victim=make(type,team,lane,.52,1);
 overlay=make('af37_agir_zirhli',team==='ally'?'enemy':'ally',lane,.52,2);
 units=blocked?[victim,overlay]:[victim];draw(0);
 last=performance.now();lastPresentedFrame=last;},
 warm(){draw(0);return this.pose();},
 pose(){return {kind:victim._af321?.K?.name??null,rig:!!victim._af321?.V,hurt:victim._af321?.hurt??null,hp:victim.hp,x:victim.x,vis:victim._vis?.x??null,
 assets:window.AFNewMinions.has(victim.heroType),atlas:victim.__qaAtlas||null,flash:victim.hitFlash||0};},
 use(amount){return af327DealDamage(victim,amount,{team:victim.team==='ally'?'enemy':'ally',text:false});},
 step(ms=40){frames=[];stop();tick(last+ms);stop();return {frames:frames.slice(),graves:fallenUnits.filter(f=>f.grave).map(f=>({id:f.graveId,life:f.life,x:f.x})),
 body:fallenUnits.filter(f=>!f.grave).length,t:elapsed,pose:this.pose(),error:window.__afLastDrawError||null,
 victims:units.filter(u=>u===victim).length};},
 pixels(){const v=ctx.canvas,D=ctx.getTransform().a;const g=fallenUnits.find(f=>f.grave);
 if(!g)return null;
 const x=laneX(g.x+(g._af310VisualDX||0)),y=laneY(g.lane,x)+1+(g.graveYOffset||0);
 const left=Math.floor((x-28)*D),top=Math.floor((y-56)*D),w=Math.ceil(56*D),h=Math.ceil(64*D);
 draw(0);const withGrave=ctx.getImageData(left,top,w,h).data;
 const gs=fallenUnits;fallenUnits=gs.filter(f=>!f.grave);draw(0);const without=ctx.getImageData(left,top,w,h).data;
 fallenUnits=gs;draw(0);let n=0;for(let i=0;i<withGrave.length;i+=4){const d=Math.abs(withGrave[i]-without[i])+Math.abs(withGrave[i+1]-without[i+1])+Math.abs(withGrave[i+2]-without[i+2]);if(d>45)n++;}
 return {colored:n,x,y};},
 stop(){stop();playing=false;}
 };
})();
`;
const atlasProbe="   const sprite = drawFrame(ctx, type, useSpecial ? 'skill' : state, frame, x, y, px, u.team, alpha, u._afBattleGhostInvalid, u.facingDir);";
assert.equal(raw.split(atlasProbe).length,2);
const doc=raw.replace(marker,fixture+marker).replace(atlasProbe,"   u.__qaAtlas = {state,frame};\n"+atlasProbe);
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
 await page.waitForFunction(()=>window.afp309BootReady===true&&!!window.qaReaction,{},{timeout:90000});
 const guest=page.locator('button[data-act="guest"]').first();await guest.waitFor({state:'visible'});await guest.click();await guest.waitFor({state:'hidden'});
 await page.evaluate(()=>qaReaction.begin());await page.waitForFunction(()=>qaReaction.ready(),{},{timeout:60000});
 const results=[];
 for(const [type,team,lane,blocked,width,legacy] of [
   ['af37_tas_devi','ally',1,true,740,false],['af37_tas_devi','enemy',1,true,740,false],
   ['af37_tas_devi','ally',1,true,800,false],['af37_tas_devi','enemy',1,true,800,false]]){
   await page.setViewportSize({width,height:360});await page.evaluate(a=>qaReaction.setup(...a),[type,team,lane,blocked,legacy]);
   await page.waitForFunction(()=>qaReaction.warm().kind==='af317_tas_body_candidate',{}, {timeout:22000});
   let id=results.length;
   const hit=await page.evaluate(()=>{const hp=qaReaction.pose().hp, damage=qaReaction.use(100);return {hp,damage,points:[]};});
   for(let f=0;f<5;f++){hit.points.push(await page.evaluate(()=>qaReaction.step().pose));if(f===1||f===2)await page.screenshot({path:out+'/'+id+'-hit-'+f+'.png'});}
   const death=await page.evaluate(()=>{qaReaction.use(100000);const first=qaReaction.step();return {first,pixels:qaReaction.pixels()};});
   await page.screenshot({path:out+'/'+id+'-grave.png'});
   await page.evaluate(()=>Array.from({length:9},()=>qaReaction.step()));
   await page.screenshot({path:out+'/'+id+'-late-grave.png'});
   assert.equal(death.first.graves.length,1);assert.equal(death.first.graves[0].id,type);assert.equal(death.first.victims,0);assert.equal(death.first.body,0);assert.equal(death.first.error,null);
   const expiry=await page.evaluate(()=>Array.from({length:83},(_,i)=>{const x=qaReaction.step();return i===45||i===82?x.graves.length:null;}).filter(x=>x!==null));
   assert(hit.points.some(p=>p.hp<hit.hp));
   assert(death.pixels&&death.pixels.colored>0,'grave must be visible');
   assert.deepEqual(expiry,[1,0]);
   results.push({type,team,lane,blocked,width,legacy,hit,death,expiry});
   fs.writeFileSync(out+'/results.json',JSON.stringify(results,null,2));console.log(type,team,hit.points.map(x=>x.hurt),death.pixels,expiry);
 }
 assert.deepEqual(errors,[]);
} finally{await browser?.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
