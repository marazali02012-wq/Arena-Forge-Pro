const fs=require('node:fs'),assert=require('node:assert/strict'),{createServer}=require('node:http'),{chromium}=require('playwright');
const [input,out]=process.argv.slice(2), raw=fs.readFileSync(input,'utf8').replace(/\r\n/g,'\n');
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
assert.equal(raw.split(marker).length,2);
const fixture=`
window.qaBoneVFX=(()=>{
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
 victim.x=.48;victim._af285R=10;
 overlay=make('af37_agir_zirhli',team==='ally'?'enemy':'ally',lane,.48+(team==='ally'?.11:-.11),2);
 units=blocked?[victim,overlay]:[victim];draw(0);
 last=performance.now();lastPresentedFrame=last;},
 pose(){return {rig:!!victim._af321?.V,hurt:victim._af321?.hurt??null,hp:victim.hp,x:victim.x,vis:victim._vis?.x??null,
 assets:window.AFNewMinions.has(victim.heroType),atlas:victim.__qaAtlas||null,flash:victim.hitFlash||0};},
 visual(){const f=af285Fx.find(f=>f.k==='bone_wall');if(!f)return null;
 const p=(elapsed-f.t0)/f.life,at=af285At(f.lane,f.x0);
 return {p, x:at.x, y:at.y, px:at.px, ready:typeof af316BonePlate !== 'undefined' && af316BonePlate&&af316BonePlate.complete&&af316BonePlate.naturalWidth>0};},
 catalog(){return PREP_HERO_TYPES.slice();},
 roster(list){
 stop();elapsed=10;af285ResetBattleEffects();AFX.clear();fallenUnits=[];shots=[];combatTexts=[];
 window.__AF321_FORCE_2D=true;af321Mode='2d';
 units=list.map((id,i)=>make(id,i%2?'enemy':'ally',Math.floor(i/5),.18+(i%5)*.16,i+1));
 draw(0);
 },
 rosterStatus(){draw(0);return units.slice().sort((a,b)=>a.uid-b.uid).map(u=>({key:u.heroType,label:HERO_INFO[u.heroType]?.name||u.heroType,visual:u._vis?{x:u._vis.x,y:u._vis.y}:null}));},
 use(amount){return af327DealDamage(victim,amount,{team:victim.team==='ally'?'enemy':'ally',text:false});},
 step(ms=40){frames=[];stop();tick(last+ms);stop();return {frames:frames.slice(),graves:fallenUnits.filter(f=>f.grave).map(f=>({id:f.graveId,life:f.life,x:f.x})),
 fx:af285Fx.filter(f=>f.k==='bone_wall').map(f=>({card:f.card,t0:f.t0,x0:f.x0,life:f.life})),shield:victim.absorb||0,until:victim.absorbUntil||0,body:fallenUnits.filter(f=>!f.grave).length,t:elapsed,pose:this.pose(),error:window.__afLastDrawError||null,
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
 await page.waitForFunction(()=>window.afp309BootReady===true&&!!window.qaBoneVFX,{},{timeout:90000});
 const guest=page.locator('button[data-act="guest"]').first();await guest.waitFor({state:'visible'});await guest.click();await guest.waitFor({state:'hidden'});
 await page.evaluate(()=>qaBoneVFX.begin());await page.waitForFunction(()=>qaBoneVFX.ready(),{},{timeout:60000});


 const keys=await page.evaluate(()=>qaBoneVFX.catalog());
 const rows=[];
 for(let k=0;k<keys.length;k+=15){
  const ids=keys.slice(k,k+15);
  await page.evaluate(list=>qaBoneVFX.roster(list),ids);
  await page.waitForFunction(()=>qaBoneVFX.rosterStatus().every(x=>x.visual),{},{timeout:10000}).catch(()=>{});
  await page.waitForTimeout(400);
  const r=await page.evaluate(()=>qaBoneVFX.rosterStatus());
  rows.push(r);
  await page.screenshot({path:out+'/'+(k/15)+'.png'});
 }
 fs.writeFileSync(out+'/result.json',JSON.stringify(rows,null,2));
 console.log('roster',keys.length,rows.flat().filter(x=>x.visual).length,errors);
 assert.deepEqual(errors,[]);
 }finally{await browser?.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
