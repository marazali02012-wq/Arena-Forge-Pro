const fs=require('fs'),http=require('http'),assert=require('assert'),{chromium}=require('/opt/codex/runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const file=process.argv[2]||'/tmp/arena-fix/build/app/src/main/assets/www/index.html';
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const source=fs.readFileSync(file,'utf8');
const probe=`
window.bossAudit = (mode,lv)=>{
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);af316Raf=0;};
 const step=()=>{tick(last+50);stop();};
 window.__AF321_FORCE_2D=true;
 window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;window.__afSeed=311;
 try {
   if(mode==='campaign'){afpCampaignBattleState().level=lv;window.__afpStoryPass=true;afpLaunchPve('campaign');window.__afpStoryPass=false;}
   else if(mode==='sky'){af36Sky().level=lv;af36Start('sky');}
   else if(mode==='tower'){profile.towerFloor=lv;startGame('tower');}
   else if(mode==='colossus'){const c=afpColossusRaidStateV36074();c.level=c.activeLevel=lv;c.bossSpawned=c.bossKilled=false;window.__AFPColossusPvEContext.active=true;window.__AFPColossusPvEContext.stage=lv;startGame('boss');}
   else if(mode==='dark'||mode==='secret'){af35ForcedDiff='hard';af35ForcedKind=mode;startGame('duel');}
   else if(mode==='flag'){af36Start('flag');}
   else startGame(mode);
 } finally {window.__AFPQueueFallbackBypass=false;window.__afVsPass=false;}
 stop();
 if(!playing)return {mode,engine:gameMode,playing,err:window.__arenaForgeTickErrors};
 if(mode==='echo'){const r=af203Run;const phase=AF203_WAVES[3].phases[2];r.wave=4;r.phase=2;r.phaseSent=phase[0]-phase[1];r.nextSpawn=elapsed;}
 const pending=af36BossPending(), guard=af285GuardianPending();
 if(mode!=='echo')elapsed=mode==='colossus'?.98:Math.max(0,(AF36_BOSS_ENTRY[gameMode]||30)-.02);
 last=performance.now();lastPresentedFrame=last; step();step();
 const b=units.find(u=>u.isBoss||u._af205Boss);
 const born=units.filter(u=>u.isBoss||u._af205Boss).length;
 const key=b&&b._afpBossArtKey||b&&b.heroType||null;
 const afterPending=af36BossPending();
 const twice=af36ForceBoss();
 let active=false,damaged=false,secondPhase=null;
 if(b){
  const a={team:'ally',lane:b.lane,x:b.x-.12,hp:1e5,maxHp:1e5,cd:100,atk:0,speed:0,attackPeriod:1,heroType:'af37_kilicli_asker',isRoster:true};units.push(a);
  b.hp=b.maxHp*.40;
  if(mode==='echo') {af203Run.bossAbilityAt=elapsed;af206BossAbility(af203Run); active=!!af203Run.bossPulseAt;elapsed=af203Run.bossPulseAt+.001;af206BossAbility(af203Run);}
  else {b._afpBossNextAbilityAt=elapsed;af36BossSpecialAttackTick();active=b.attackPulse>0;secondPhase=b._afpBossPhase;}
  damaged=a.hp<a.maxHp;
 }
 const result={mode,lv,engine:gameMode,kind:af35MatchKind,playing,pending,guard,born,key,afterPending,twice,active,damaged,secondPhase,errors:window.__arenaForgeTickErrors||0,lastError:window.__arenaForgeLastTickError||null};
 stop(); playing=false;return result;
};
`;
const modified=source.replace(marker,probe+marker);
(async()=>{
  assert.notEqual(source,modified);
  const server=http.createServer((req,res)=>{res.setHeader('content-Type','text/html; charset=utf-8');res.end(modified);});await new Promise(r=>server.listen(0,'127.0.0.1',r));
  let browser;
  try{
   browser=await chromium.launch({executablePath:'/tmp/chromium',args:['--no-sandbox','--disable-webgl','--disable-gpu']});
   const p=await browser.newPage({viewport:{width:740,height:360}});
   const errors=[];p.on('pageerror',e=>errors.push(String(e)));
   p.on('console',m=>{if(m.type()==='error'&&/tick|boss|raid/i.test(m.text()))console.log('ERR',m.text())});
   await p.addInitScript(()=>localStorage.setItem('afpFtueOffV1','1'));
   await p.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
   const uri='http://127.0.0.1:'+server.address().port+'/';
   await p.goto(uri,{waitUntil:'load',timeout:90000});
   await p.waitForFunction(()=>window.afp309BootReady&&window.bossAudit,{},{timeout:60000});
   const g=p.locator('button[data-act="guest"]').first();await g.click();await g.waitFor({state:'hidden'});
   for(const [m,l] of [['arena',1],['flag',1],['colossus',1],['echo',1],['tower',5],['campaign',10],['sky',5],['dark',1],['secret',1]]) {
    const r=await p.evaluate(([m,l])=>window.bossAudit(m,l),[m,l]);console.log(JSON.stringify(r));
   }
   console.log('pageErrors',errors);
  }finally{await browser?.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
