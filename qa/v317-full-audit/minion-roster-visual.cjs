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
 pose(){return {kind:victim._af321?.K?.name??null,rig:!!victim._af321?.V,hurt:victim._af321?.hurt??null,hp:victim.hp,x:victim.x,vis:victim._vis?{x:victim._vis.x,y:victim._vis.y,top:victim._vis.top,px:victim._vis.px}:null,
 assets:window.AFNewMinions.has(victim.heroType),atlas:victim.__qaAtlas||null,flash:victim.hitFlash||0};},
 walk(){const s=heroStats(victim.heroType);victim.speed=(victim.team==='ally'?1:-1)*Math.abs(Number(s.speed)||.055);return {fixtureSpeed:victim.speed};},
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
fs.mkdirSync(out,{recursive:true});
const catalog=JSON.parse(fs.readFileSync('qa/arena-static-bounds/catalog.json','utf8'));
const types=[...new Set(Object.values(catalog.table).flatMap(x=>x.owners).filter(x=>x.startsWith('ghost:')).map(x=>x.slice(6)))];
assert.equal(catalog.listed,59);assert.equal(types.length,59);assert(types.every(x=>/^[a-z0-9_]+$/.test(x)));
const server=createServer((_,res)=>{res.writeHead(200,{'Content-Type':'text/html; charset=utf-8'});res.end(doc);});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
let browser;
const results=[];
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM||undefined,args:['--no-sandbox']});
 const page=await browser.newPage({viewport:{width:800,height:360}}),errors=[];
 page.on('pageerror',e=>errors.push(String(e)));
 await page.addInitScript(()=>localStorage.setItem('afpFtueOffV1','1'));
 await page.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
 await page.goto('http://127.0.0.1:'+server.address().port,{waitUntil:'load',timeout:120000});
 await page.waitForFunction(()=>window.afp309BootReady===true&&!!window.qaReaction,{},{timeout:90000});
 const guest=page.locator('button[data-act="guest"]').first();await guest.waitFor({state:'visible'});await guest.click();await guest.waitFor({state:'hidden'});
 await page.evaluate(()=>qaReaction.begin());await page.waitForFunction(()=>qaReaction.ready(),{},{timeout:60000});
 for(const [team,width] of [['ally',800],['enemy',740]]){
  await page.setViewportSize({width,height:360});
  for(const [i,type] of types.entries()){
   const row={type,team,width,lane:1,frames:[],errors:[]};
   const capture=async(label,pose)=>{
    const file=type+'-'+team+'-'+label+'.png';
    await page.screenshot({path:out+'/'+file});
    row.frames.push({label,file,pose});
   };
   const n=errors.length;
   try{
    await page.evaluate(a=>qaReaction.setup(...a),[type,team,1,false,false]);
    let pose;
    for(let j=0;j<12;j++){pose=await page.evaluate(()=>qaReaction.warm());await page.waitForTimeout(30);}
    await capture('idle',pose);
    row.walk=await page.evaluate(()=>qaReaction.walk());
    let p;
    for(let j=0;j<16;j++){p=await page.evaluate(()=>qaReaction.step());if(j===5||j===11)await capture('walk'+j,p.pose);if(p.error)row.errors.push(p.error);}
    row.damage=await page.evaluate(()=>qaReaction.use(100));
    for(let j=0;j<3;j++){p=await page.evaluate(()=>qaReaction.step());if(j===1)await capture('hurt',p.pose);if(p.error)row.errors.push(p.error);}
    if(!row.frames.every(f=>f.pose?.vis&&Number.isFinite(f.pose.vis.x)&&Number.isFinite(f.pose.vis.y)))row.errors.push('missing visual anchor');
   }catch(e){row.errors.push(String(e));}
   row.errors.push(...errors.slice(n));
   results.push(row);fs.writeFileSync(out+'/results.json',JSON.stringify({catalogListed:catalog.listed,types,results},null,2));
   console.log(JSON.stringify({type,team,frames:row.frames.length,errors:row.errors,renderers:row.frames.map(f=>[f.label,f.pose?.kind,f.pose?.atlas?.state])}));
  }
 }
 assert.equal(results.length,118);
 assert(results.every(r=>r.frames.length===4&&r.errors.length===0),'incomplete render evidence; inspect results.json');
}finally{await browser?.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
