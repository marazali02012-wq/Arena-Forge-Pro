const fs=require('node:fs'),http=require('node:http'),assert=require('node:assert/strict'),crypto=require('node:crypto');
const {chromium}=require('/opt/codex/runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const source=process.argv[2]||'/workspace/shared/afp-b04/road-claim-rewards/candidate.html';
const out=process.argv[3]||__dirname;
const old=fs.readFileSync(source,'utf8');
const sha=crypto.createHash('sha256').update(old).digest('hex');
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const hook=`
window.BossMotionAudit=(()=>{
 let boss,dummy,seq,events,startResults=[],begin=0,corpseAtlas=0,bodyDraw=0,central=false,sh=[];
 const originalShadow=afp286Shadow;afp286Shadow=function(x,y,w,a){sh.push(['rig',x,y,w,a]);return originalShadow(x,y,w,a);};
 const centralFn=afp295DrawGroundShadows;afp295DrawGroundShadows=function(){central=true;try{return centralFn();}finally{central=false;}};
 const im=ctx.drawImage.bind(ctx);ctx.drawImage=function(img,...a){if(central){const m=ctx.getTransform();sh.push(['global',m.e/DPR,m.f/DPR,a[2],ctx.globalAlpha]);}return im(img,...a);};
 const rawDraw=drawHero;drawHero=function(u,...a){if(u===boss)bodyDraw++;if(u===boss||u===dummy)drawOrder.push(u===boss?'boss':'minyon');return rawDraw(u,...a);};
 let col=null,drawOrder=[];const atlas=afpColossusDrawAtlasV36074;afpColossusDrawAtlasV36074=function(...a){col=a;try{return atlas(...a);}finally{col=null;}};
 const fill=ctx.fill.bind(ctx);ctx.fill=function(...a){if(col&&ctx.fillStyle==='rgba(2, 4, 10, 0.68)')sh.push(['col',col[2],col[3],col[0],col[1],ctx.globalAlpha]);return fill(...a);};
 const origHit=af323ApplyHit,origDamage=af327DealDamage;
 af323ApplyHit=function(u,v,...args){
   const before=v.hp,r=origHit.call(this,u,v,...args);
   if(events&&(u===boss||v===boss)&&before>v.hp)events.push({t:elapsed,kind:u===boss?'normal':'player-hit',loss:before-v.hp,range:unitAttackRange(u),dx:Math.abs(u.x-v.x)});
   return r;
 };
 af327DealDamage=function(v,...args){
   const before=v.hp,r=origDamage.call(this,v,...args),key=args[1]?.kind||'';
   if(events&&v===dummy&&before>v.hp&&/^(boss_|echo-boss)/.test(key))events.push({t:elapsed,kind:key,loss:before-v.hp});
   return r;
 };
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);af316Raf=0;};
 const step=()=>{sh=[];drawOrder=[];tick(last+50);stop();};
 const atlasPixelCache=new WeakMap();
 function overlapHead(){
  const D=window.__AFPColossusLastDrawV360286,S=dummy?._af321,K=S?.K,M=S?.M,V=S?.V;
  if(!D?.im||D.kind==='death'||!K||!M||!V)return null;
  const h=K.rig.head||[K.anchor[0],K.anchor[1]-K.Hs*.78],q=AF321.bonePoint(K,M,AF321.BONES.HEAD,h[0],h[1],V);
  let pixels=atlasPixelCache.get(D.im);
  if(!pixels){const c=document.createElement('canvas');c.width=D.im.naturalWidth;c.height=D.im.naturalHeight;const g=c.getContext('2d',{willReadFrequently:true});g.drawImage(D.im,0,0);pixels=g.getImageData(0,0,c.width,c.height);atlasPixelCache.set(D.im,pixels);}
  const cw=pixels.width/4,ch=pixels.height/2,values=[[0,0],[-4,-2],[4,-2],[-4,2],[4,2]].map(([dx,dy])=>{
   const lx=Math.floor((((q[0]+dx-D.x)*(D.flip<0?-1:1))/D.w+.5)*cw);
   const ly=Math.floor(((q[1]+dy-D.y)/D.h+D.anchor)*ch);
   if(lx<0||ly<0||lx>=cw||ly>=ch)return 0;
   return pixels.data[((ly+Math.floor(D.frame/4)*ch)*pixels.width+lx+D.frame%4*cw)*4+3];
  });
  return {xy:q,values};
 }
 function snap(){
  return {elapsed,playing,paused:battlePaused,x:boss?.x??null,hp:boss?.hp??null,walk:+(boss?._afp286?.a?.wW||boss?._af321?.wW||0).toFixed(3),
   pose:boss?._afp286?.last?.state||boss?._afp286?.last?.type||boss?._afp286c?.last?.kind||boss?._af321?.style||null, frame:boss?._afp286c?.last?.frame??null, drawBoss:!!boss?._vis, hpA:dummy?.hp??null,
   pulse:boss?.attackPulse||0,sh:sh.slice(),drawOrder:drawOrder.slice(),smallPos:dummy?._vis?[dummy._vis.x,dummy._vis.y,dummy._vis.px]:null,headOverlap:overlapHead(),bossPos:boss?._vis?[boss._vis.x,boss._vis.y,boss._vis.px]:null,live:units.includes(boss),graveExempt:boss?!af311UsesGrave(boss):null,fallen:fallenUnits.map(f=>[!!f.grave,f.ref?.kind??null,f.bossRig?.key??null,f.life,f.max,f.colossusBoss||false]),bodyDraw,portal:enemySharedHP,err:window.__arenaForgeTickErrors||0};
 }
 return {
 start(mode,lv){
  stop();playing=false;boss=null;dummy=null;seq=0;events=[];startResults=[];
  window.__AF321_FORCE_2D=true; window.__AFPOnlineContext=null; window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;window.__afSeed=317;
  const prev=window.__AF39OnEnd; if(!this.endHook){window.__AF39OnEnd=function(...args){startResults.push(args[0]);return prev?.apply(this,args)};this.endHook=true;}
  try {
   if(mode==='campaign'){afpCampaignBattleState().level=lv;window.__afpStoryPass=true;afpLaunchPve('campaign');window.__afpStoryPass=false;}
   else if(mode==='sky'){af36Sky().level=lv;af36Start('sky');}
   else if(mode==='tower'){profile.towerFloor=lv;startGame('tower');}
   else if(mode==='colossus'){const c=afpColossusRaidStateV36074();c.level=c.activeLevel=lv;c.bossSpawned=c.bossKilled=false;window.__AFPColossusPvEContext.active=true;window.__AFPColossusPvEContext.stage=lv;startGame('boss');}
   else if(mode==='dark'||mode==='secret'){af35ForcedDiff='hard';af35ForcedKind=mode;startGame('duel');}
   else if(mode==='flag'){af36Start('flag');}
   else startGame(mode);
  } finally {window.__AFPQueueFallbackBypass=false;window.__afVsPass=false;}
  stop();if(!playing)throw Error('not playing '+mode);
  if(mode==='echo'){const r=af203Run,phase=AF203_WAVES[3].phases[2];r.wave=4;r.phase=2;r.phaseSent=phase[0]-phase[1];r.nextSpawn=elapsed;}
  else elapsed=mode==='colossus'?.98:Math.max(0,(AF36_BOSS_ENTRY[gameMode]||30)-.02);
  last=lastPresentedFrame=performance.now();step();step();
  const all=units.filter(u=>u.isBoss||u._af205Boss);boss=all[0];
  const state={mode,lv,engine:gameMode,spawned:all.length,key:boss?._afpBossArtKey||boss?.heroType||null,repeated:boss?af36ForceBoss():false,errors:window.__arenaForgeTickErrors||0};
  if(!boss)return state;
  // Isolate this boss and one opponent; production route, worker engine, attack and special timers remain unchanged.
  units=[boss];enemyClock=-500;eventClock=-500;
  if(gameMode==='echo')af203Run.enemies=new Set([boss]);
  dummy={team:'ally',lane:boss.lane,x:boss.x-.23,heroType:'af37_kilicli_asker',hp:12000,maxHp:12000,atk:0,cd:1e4,attackPeriod:1.03,speed:0,mass:120,power:100,phase:0,facingDir:1,_af285R:Infinity};
  units.push(dummy);begin=elapsed;state.startX=boss.x;state.speed=boss.speed;state.hp=boss.hp;
  return state;
 },
 draw(){draw(0);return snap()},
 shadow(disable){sh=[];const save=window.__AFPColossusBattleAssetsV36074;
  window.__AFP295NoShadow=disable===true;
  if(disable==='missing')window.__AFPColossusBattleAssetsV36074={...save,images:{}};
  try{draw(0);return {sh,x:boss._vis?.x,y:boss._vis?.y,body:boss._afp286?.last?.state,reg:boss.hp,unitCount:units.length};}
  finally{window.__AFP295NoShadow=false;window.__AFPColossusBattleAssetsV36074=save;}},
 run(n){const timeline=[];for(let i=0;i<n&&playing;i++){step();if(++seq%4===0)timeline.push(snap());}return {s:snap(),events:[...events],timeline,results:[...startResults]};},
 finish(){dummy.x=boss.x-Math.min(.06,unitAttackRange(dummy)*.85);dummy.cd=.01;dummy.atk=10000;dummy._af290WindEnd=0;dummy.stunUntil=0;dummy.speed=0;boss.speed=0;return snap();},
 deathFrame(){bodyDraw=0;sh=[];step();return {...snap(),shadow:sh,events:[...events]};},
 state:snap,
 };
})();
`;
assert.equal(old.split(marker).length,2);
const sourceHtml=old.replace(marker,hook+marker);
(async()=>{
 fs.mkdirSync(out,{recursive:true});
 const server=http.createServer((req,res)=>{if(req.url!=='/'){res.writeHead(404).end();return;}res.writeHead(200,{'Content-Type':'text/html; charset=utf-8'}).end(sourceHtml);});
 await new Promise(r=>server.listen(0,'127.0.0.1',r));let browser;
 try {
  browser=await chromium.launch({executablePath:'/workspace/shared/km-p0-natural/tools/chrome-headless-shell-linux64/chrome-headless-shell',args:['--no-sandbox','--disable-gpu','--disable-webgl']});
  const widths=(process.env.WIDTHS||'740,800').split(',').map(Number), rows=[];
  for(const width of widths){
   const c=await browser.newContext({viewport:{width,height:360}}),p=await c.newPage(),errors=[];
   p.on('pageerror',e=>errors.push(String(e)));
   await p.addInitScript(()=>localStorage.setItem('afpFtueOffV1','1'));
   await p.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
   await p.goto('http://127.0.0.1:'+server.address().port+'/',{waitUntil:'load',timeout:90000});
   await p.waitForFunction(()=>window.afp309BootReady&&window.BossMotionAudit,{},{timeout:60000});
   const g=p.locator('button[data-act="guest"]').first();await g.click();await g.waitFor({state:'hidden'});
   for(const [mode,lv,expected] of [['colossus',1,1]]){
    let start=await p.evaluate(([x,y])=>BossMotionAudit.start(x,y),[mode,lv]), row={width,start,expected};
    if(start.spawned){
     await p.waitForTimeout(200);
     const hist=[];let walkCaptured=false, normalCaptured=false,specialCaptured=false,attackIndex=0;
     for(let i=0;i<33;i++){
      const snap=await p.evaluate(()=>BossMotionAudit.run(8));hist.push(...snap.timeline);
      if(!walkCaptured&&Math.abs(snap.s.x-start.startX)>.025){await p.screenshot({path:out+'/'+width+'-'+mode+'-walk.png'});walkCaptured=true;}
      if(!normalCaptured&&snap.events.some(o=>o.kind==='normal')){await p.screenshot({path:out+'/'+width+'-'+mode+'-attack.png'});normalCaptured=true;}
      if(!specialCaptured&&snap.events.some(o=>o.kind!=='normal'&&o.kind!=='player-hit')){await p.screenshot({path:out+'/'+width+'-'+mode+'-special.png'});specialCaptured=true;}
      if(walkCaptured&&normalCaptured&&specialCaptured||!snap.s.playing)break;
     }
     row.history=hist; row.shadow=await p.evaluate(()=>BossMotionAudit.shadow(false));await p.screenshot({path:out+'/'+width+'-shadow.png'});row.fallback=await p.evaluate(()=>BossMotionAudit.shadow(true));await p.screenshot({path:out+'/'+width+'-no-global.png'});row.missing=await p.evaluate(()=>BossMotionAudit.shadow('missing'));
     await p.evaluate(()=>BossMotionAudit.finish());
     const steps=[];let k0=null;for(let i=0;i<70;i++){const q=await p.evaluate(()=>BossMotionAudit.deathFrame());steps.push(q);if(i===1)await p.screenshot({path:out+'/'+width+'-close.png'});if(k0===null&&!q.live)k0=i;if(k0!==null&&[0,4,12,22,35,41].includes(i-k0))await p.screenshot({path:out+'/'+width+'-death-'+(i-k0)+'.png'});if(k0!==null&&i-k0>43)break;}
     row={...row,steps,k0}; const post=await p.evaluate(()=>BossMotionAudit.run(1));
     await p.screenshot({path:out+'/'+width+'-'+mode+'-defeat.png'});
     row={...row,travel:Math.max(...hist.map(o=>Math.abs(o.x-start.startX)),0),walkPeak:Math.max(...hist.map(o=>o.walk),0),
      poses:[...new Set(hist.map(o=>o.pose))], frames:[...new Set(hist.map(o=>o.frame))],
      drawBoss:hist.some(o=>o.drawBoss),normal:post.events.filter(x=>x.kind==='normal'),special:post.events.filter(x=>x.kind!=='normal'&&x.kind!=='player-hit'),
      playerHit:post.events.filter(x=>x.kind==='player-hit'), after:post.s, results:post.results,walkCaptured,normalCaptured,specialCaptured};
    }
    rows.push(row); console.log(JSON.stringify({width,shadow:row.shadow,fallback:row.fallback}));fs.writeFileSync(out+'/results.json',JSON.stringify({sha,errors,rows},null,2));
   }
   await c.close();
  }
 }finally{await browser?.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});


