'use strict';
const assert=require('node:assert/strict');
const {createServer}=require('node:http');
const fs=require('node:fs'),path=require('node:path');
const {chromium}=require('playwright');
const root=path.resolve(__dirname,'..'),out=process.argv[2]||'v310-fireball-evidence';
fs.mkdirSync(out,{recursive:true});
const baseline=fs.readFileSync(process.argv[3],'utf8');
const patched=fs.readFileSync(path.join(root,'app/src/main/assets/www/index.html'),'utf8');
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const sprite=patched.match(/af310FireballImage\.src='([^']+)'/)?.[1];
assert.ok(sprite?.startsWith('data:image/webp;base64,'));
const probe = `
window.af310FireballAudit=(()=>{
 let event=null,targets=[],caster=null;
 const sample=()=>({time:elapsed,done:!!event.done,hits:event.hits,dealt:event.dealt,hp:targets.map(u=>u.hp),cooldown:caster.abil[0].cd,fx:af327S.fx.filter(f=>f.ev===event).length});
 function make(team,lane,x,i){const s=heroStats('af37_kilicli_asker');return {uid:500+i,team,lane,x,heroType:'af37_kilicli_asker',hp:1000,maxHp:1000,speed:0,mass:s.mass,power:s.power,atk:s.atk,cd:999,attackPeriod:s.period,phase:0,isHero:false,isRoster:true,spawnedAt:elapsed,dots:{},facingDir:team==='ally'?1:-1};}
 return {
 begin(){window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;try{startGame('arena');}finally{window.__afVsPass=false;}if(af316Raf)cancelAnimationFrame(af316Raf);},
 ready(){draw(.016);return !!battlefieldCacheCanvas&&!!battlefieldCacheKey&&window.__AFPBattleSceneFrameReady===true;},
 setup(team,lane){
   if(af316Raf)cancelAnimationFrame(af316Raf);
   playing=true;battlePaused=false;elapsed=10;gameMode='arena';af285ResetBattleEffects();AFX.clear();
   af332B=null;af327S=af332MakeSide('ally','ruul',1,null,['ru_lava'],{'ru_lava':1});af327E=af332MakeSide('enemy','ruul',1,null,['ru_lava'],{'ru_lava':1});
   const foe=team==='ally'?'enemy':'ally';
   caster=team==='ally'?af327S:af327E;
   caster.abil[0].cd=0;
   targets=[make(foe,lane,.52,1),make(foe,lane,.58,2),make(foe,lane,.82,3),make(team,lane,.52,4),make(foe,(lane+1)%3,.52,5)];
   units=targets.slice();
   if(!af327Cast(0,lane,.52,caster))throw Error('actual spell cast rejected');
   event=caster.events.find(e=>e.sp?.id==='ru_lava');
   if(!event)throw Error('actual spell event missing');
   return {before:sample(),delay:event.t1-event.t0,center:af327EvCenter({ev:event}),radius:event.sp.r,ops:event.sp.ops};
 },
 step(age){
   const t=event.t0+age,dt=t-elapsed;elapsed=t;af327TickSide(caster,Math.max(0,dt));draw(.016);return sample();
 }
 };
})();
`;
function inject(s){assert.equal(s.split(marker).length,2);return s.replace(marker,probe+marker);}
const html={base:inject(baseline),new:inject(patched)};
async function main(){
 const server=createServer((req,res)=>{res.writeHead(200,{'Content-Type':'text/html; charset=utf-8','Cache-Control':'no-store'});res.end(req.url==='/base'?html.base:html.new);});
 await new Promise(r=>server.listen(0,'127.0.0.1',r));
 let browser;
 try{
 browser=await chromium.launch({args:['--no-sandbox']});
 const result={base:[],new:[]};
 for(const kind of ['base','new']){
  const page=await browser.newPage({viewport:{width:800,height:360}});
  const errors=[];page.on('pageerror',e=>errors.push(String(e)));page.on('console',m=>{if(/büyü çözümlenemedi|savaş döngüsü hatası/.test(m.text()))errors.push(m.text());});
  await page.addInitScript(({sprite})=>{
   localStorage.setItem('afpFtueOffV1','1');window.af310Frames=[];
   const original=CanvasRenderingContext2D.prototype.drawImage;
   CanvasRenderingContext2D.prototype.drawImage=function(img,...args){if(img?.src===sprite&&args.length===8)window.af310Frames.push(args);return original.call(this,img,...args);};
  },{sprite});
  await page.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
  await page.goto('http://127.0.0.1:'+server.address().port+'/'+kind,{waitUntil:'load',timeout:120000});
  await page.waitForFunction(()=>window.afp309BootReady===true&&!!window.af310FireballAudit,{},{timeout:60000});
  const guest=page.locator('button[data-act="guest"]');await guest.first().waitFor({state:'visible',timeout:30000});await guest.first().click();await guest.first().waitFor({state:'hidden',timeout:30000});
  await page.evaluate(()=>window.af310FireballAudit.begin());await page.waitForFunction(()=>window.af310FireballAudit.ready(),{},{timeout:45000});
  if(kind==='new')await page.evaluate(async src=>{const img=new Image();img.src=src;await img.decode();if(img.naturalWidth!==768||img.naturalHeight!==768)throw Error('invalid sprite');},sprite);
  for(const team of ['ally','enemy'])for(const lane of [0,1,2]){
   const init=await page.evaluate(({team,lane})=>window.af310FireballAudit.setup(team,lane),{team,lane});
   assert.ok(Math.abs(init.delay-.6)<1e-8);assert.equal(init.before.done,false);assert.equal(init.before.fx,1);
   const frames=[];
   for(let i=0;i<16;i++){
    const age=i<8?(i+.5)*init.delay/8:init.delay+(i-8+.5)*.7/8;
    const step=await page.evaluate(age=>{window.af310Frames=[];const state=window.af310FireballAudit.step(age);return {state,draw:window.af310Frames.slice()};},age);
    assert.equal(step.state.done,i>=8);
    if(i<8)assert.deepEqual(step.state.hp,init.before.hp);
    else {assert.ok(step.state.hp[0]<1000&&step.state.hp[1]<1000);assert.deepEqual(step.state.hp.slice(2),[1000,1000,1000]);}
    if(kind==='new'){
     const d=step.draw.at(-1);assert.ok(d,'sprite not drawn '+team+' '+lane+' '+i);
     assert.equal(d[0],i%4*192);assert.equal(d[1],Math.floor(i/4)*192);
     assert.ok(Math.abs(d[4]+d[6]/2-init.center[0])<.01,'horizontal drift');
     if([0,4,7,8,11,15].includes(i))await page.screenshot({path:path.join(out,team+'-lane'+lane+'-frame'+i+'.png'),timeout:15000});
    }
    frames.push(step);
   }
   const summary={team,lane,init,frames};result[kind].push(summary);
   fs.writeFileSync(path.join(out,'spell-trace.json'),JSON.stringify(result,null,2));
  }
  assert.deepEqual(errors,[]);await page.close();
 }
 for(let i=0;i<6;i++){
  const old=result.base[i],next=result.new[i];assert.deepEqual(next.init,old.init);
  assert.deepEqual(next.frames.map(f=>f.state),old.frames.map(f=>f.state),'gameplay changed by visual patch');
 }
 console.log('PASS: actual cast / event scheduler / canvas draw, 6 cases x 16 frames, baseline gameplay identical');
 }finally{await browser?.close();server.close();}
}
main().catch(e=>{console.error(e);process.exitCode=1;});
