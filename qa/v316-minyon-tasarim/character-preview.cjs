const fs=require('node:fs'),assert=require('node:assert/strict'),{createServer}=require('node:http'),{chromium}=require('playwright');
const [input,out,imagePath]=process.argv.slice(2), raw=fs.readFileSync(input,'utf8').replace(/\r\n/g,'\n');
const concept=imagePath?'data:image/webp;base64,'+fs.readFileSync(imagePath).toString('base64'):null;
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
assert.equal(raw.split(marker).length,2);
const fixture=`
window.qaBodyPreview=(()=>{
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};
 let subject=null,asset=null;
 function make(type,team,lane,x,uid){const s=heroStats(type);return {uid,team,lane,x,hp:10000,maxHp:10000,
 speed:0,mass:s.mass,power:s.power,atk:0,cd:100000,attackPeriod:s.period||1,phase:0,heroType:type,level:s.level,isHero:false,
 isRoster:true,spawnedAt:elapsed,showLabelUntil:0,facingDir:team==='ally'?1:-1,dots:{},_af285R:Infinity};}
 return {begin(){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;
 try{startGame('arena');}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false;}stop();if(!playing)throw Error('No engine');},
 ready(){draw(0);return window.__AFPBattleSceneArtReady===true;},
 subjectStart(type,team){
 stop();elapsed=10;af285ResetBattleEffects();AFX.clear();fallenUnits=[];shots=[];combatTexts=[];
 window.__AF321_FORCE_2D=true;af321Mode='2d';subject=make(type,team,1,.48,1);units=[subject];draw(0);
 },
 overlaySetup(uri){asset=new Image();asset.src=uri;},
 overlayReady(){return !!(asset&&asset.complete&&asset.naturalWidth);},
 drawSubject(useArt){
   draw(0);const v=subject._vis;
   if(!v)return null;
   if(useArt){
    // This is a separate comparison image only. Gameplay and production HTML aren't edited.
    units=[];draw(0);units=[subject];
    const height=Math.min(v.px*1.18,Math.max(v.px*.82,v.top||v.px)),width=height*asset.naturalWidth/asset.naturalHeight;
    ctx.save();ctx.translate(v.x,v.y);ctx.scale(subject.team==='enemy'?-1:1,1);
    ctx.drawImage(asset,-width/2,-height,width,height);ctx.restore();
   }
   return {x:v.x,y:v.y,px:v.px,top:v.top};
 },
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



 if(concept){await page.evaluate(p=>qaBodyPreview.overlaySetup(p),concept);await page.waitForFunction(()=>qaBodyPreview.overlayReady());}
 const m=[];
 for (const [w,team] of [[740,'ally'],[800,'enemy']]){
   await page.setViewportSize({width:w,height:360});
   await page.evaluate(t=>qaBodyPreview.subjectStart('af37_buz_elementali',t),team);
   await page.waitForFunction(()=>!!qaBodyPreview.drawSubject(false));
   await page.waitForTimeout(400);
   const pos=await page.evaluate(()=>qaBodyPreview.drawSubject(false));
   await page.screenshot({path:out+'/'+w+'-before.png'});
   if(concept){
    await page.evaluate(()=>qaBodyPreview.drawSubject(true));
    await page.screenshot({path:out+'/'+w+'-concept.png'});
   }
   m.push({w,team,pos});
 }
 fs.writeFileSync(out+'/match.json',JSON.stringify(m,null,2));
 assert.deepEqual(errors,[]);
 
 }finally{await browser?.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
