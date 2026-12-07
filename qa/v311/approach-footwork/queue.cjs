'use strict';
const {chromium}=require('playwright'),fs=require('fs'),http=require('http'),crypto=require('crypto'),assert=require('node:assert/strict');
const path=process.argv[2], src=fs.readFileSync(path);
const hash=crypto.createHash('sha256').update(src).digest('hex');
const tag=process.argv[3];
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const probe=`
window.afpVideo=(()=>{
  const originalDraw=draw; let fixtureRender=true; draw=(...args)=>{if(fixtureRender)return originalDraw(...args);};
  let actor=null, painted=null, windup=null;
  const realDraw2D=AF321.draw2D,realPose=AF321.pose;
  AF321.pose=function(K,st,env){if(actor&&st===actor._af321)windup=!!env.eng;return realPose.apply(this,arguments);};
  AF321.draw2D=function(ctx,K,M,V,a,f,o,stride){if(actor&&K.name===actor.heroType)painted=stride||0;return realDraw2D.apply(this,arguments);};
  let next=0, commands=[], death=0,hits=0, seen=new WeakSet();
  endGame=()=>{};
  const hit=af323ApplyHit;
  af323ApplyHit=function(a,v,...rest){const before=v.hp,r=hit.call(this,a,v,...rest);if(v.hp<before)hits++;return r;};
  const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);af316Raf=0;};
  return {
    start(){window.__AF321_FORCE_2D=true;window.__AFPOnlineContext=null;window.__afVsPass=true;window.__AFPQueueFallbackBypass=true;window.__afSeed=311;
      try{startGame('arena');}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false;}
      stop();if(!playing)throw Error('no game');
    },
    ready(){draw(0);return !!battlefieldCacheCanvas&&window.__AFPBattleSceneFrameReady;},
    setup(team,lane,type,mode){
      gameMode=mode;
      stop();playing=true;battlePaused=false;elapsed=10;enemyClock=-500;eventClock=-500;window.__afSeed=311;af330State=311;
      af285ResetBattleEffects();AFX.clear();units=[];fallenUnits=[];shots=[];particles=[];combatTexts=[];af323Shots=[];af323Resolved=[];hits=0;
      const d=team==='ally'?1:-1,opp=team==='ally'?'enemy':'ally',stats=heroStats(type);
      const a=af214Squad(type)?af214SpawnSquad(type,team,lane,[.36+(1-d)*.14,.27+(1-d)*.23],stats,stats.level)[0]:
        {team,lane,heroType:type,isRoster:true,level:stats.level,speed:d*stats.speed,mass:stats.mass,power:stats.power,atk:stats.atk,cd:.19,attackPeriod:stats.period,facingDir:d};
      a.x=.5-d*.14;a.phase=0;a._af285R=Infinity;a.hp=a.maxHp=500;
      const b={team:opp,lane,x:.5+d*.14,enemyType:'raider',hp:500,maxHp:500,cd:.22,atk:7,speed:-d*.083,mass:80,power:7,phase:0,attackPeriod:.75,facingDir:-d};
      units=[a,b];actor=a;last=performance.now();lastPresentedFrame=last;draw(0);
      this.fixture={a,b};
      return {baseReach:[unitAttackRange(a),unitAttackRange(b)],clearance:[af310MeleeClearance(a,b),af310MeleeClearance(b,a)]};
    },
    stepMechanical(){fixtureRender=false;try{return Array.from({length:54},()=>this.duelStep());}finally{fixtureRender=true;}},
    queuedFallback(){
      const A=this.fixture.a._af321,original=ctx.drawImage;
      const collect=(stride)=>{
        const h=[];
        ctx.drawImage=function(img,sx,sy,sw,sh){if(img===A.K.img&&sx<256)h.push(sh);return original.apply(this,arguments);};
        try{AF321.begin();AF321.push(A.K,A.M,A.V,1,null,null,null,stride);
          if(!AF321.drawQueued2D(ctx))throw Error('queue not drawn');return h;
        }finally{ctx.drawImage=original;AF321.begin();}
      };
      return {moving:collect(.75),still:collect(0)};
    },
    duelStep(){
      painted=windup=null;tick(last+50);stop();
      const {a,b}=this.fixture;
      return {painted,windup,eng:!!a._afEng,stunned:a.stunUntil>elapsed,x:a.x,t:elapsed,dist:Math.abs(a.x-b.x),move:a.animMove||0,walkWeight:a._af321?.wW||0,vis:a._vis?.x,visB:b._vis?.x,rev:a.facingDir,rig:a._af321?.K?.name,hits,errors:window.__arenaForgeTickErrors||0,paused:battlePaused,aHp:a.hp,bHp:b.hp,alive:units.includes(a)&&units.includes(b)};
    },
    step(){
      if(playing&&!battlePaused&&elapsed>=next){next=elapsed+.66;
        const hand=battleHandSlots.map((id,i)=>({id,i,c:battleCardMap[id]})).filter(o=>o.c&&energyCost(o.c.type)<=gold);
        hand.sort((a,b)=> (a.c.type.includes('kilicli')?-1:0)-(b.c.type.includes('kilicli')?-1:0)||energyCost(a.c.type)-energyCost(b.c.type));
        const target=units.filter(u=>u.team==='enemy'&&u.hp>0&&!u.isBoss).sort((a,b)=>a.x-b.x)[0],lane=target?target.lane:1;
        for(const o of hand){selectedBattleCardId=o.id;selectedBattleSlot=o.i;selectedBattleType=o.c.type;
          if(chooseLane(lane,'button',.41)){commands.push({elapsed,card:o.c.type,lane});break;}}
      }
      if(playing&&!battlePaused){tick(last+50);stop();}
      for(const f of fallenUnits)if(f.grave&&!seen.has(f)){seen.add(f);death++;}
      return {t:elapsed,playing,paused:battlePaused,grave:fallenUnits.filter(f=>f.grave).map(f=>({x:laneX(f.x+(f._af310VisualDX||0)),y:laneY(f.lane,laneX(f.x+(f._af310VisualDX||0)))+(f.graveYOffset||0),id:f.graveId,life:f.life,lane:f.lane})),death,hits,count:units.length,plays:commands.length,errors:window.__arenaForgeTickErrors||0};
    },
    report(){return commands;}
  };
})();
`;
const orig=src.toString('utf8');assert.equal(orig.split(marker).length,2);const html=orig.replace(marker,probe+marker);
function wait(ms){return new Promise(r=>setTimeout(r,ms));}
(async()=>{
 const server=http.createServer((req,res)=>{if(req.url!=='/'){res.writeHead(404).end();return;}res.writeHead(200,{'Content-Type':'text/html; charset=utf-8'});res.end(html);});await new Promise(r=>server.listen(0,'127.0.0.1',r));let browser;
 try{
  browser=await chromium.launch({executablePath:process.env.B||'/tmp/chromium',args:['--no-sandbox','--disable-webgl','--disable-gpu']});
  const page=await browser.newPage({viewport:{width:+(process.env.WIDTH||800),height:360},deviceScaleFactor:1});const errs=[];
  page.on('pageerror',e=>errs.push(String(e)));
  await page.addInitScript(low=>{localStorage.setItem('afpFtueOffV1','1');if(low)localStorage.setItem('arenaForgeProSettingsV274',JSON.stringify({lowGraphics:true}));},process.env.LOW==='1');
  await page.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
  await page.goto('http://127.0.0.1:'+server.address().port+'/',{waitUntil:'load',timeout:90000});
  await page.waitForFunction(()=>window.afp309BootReady&&window.afpVideo,{},{timeout:60000});
  const g=page.locator('button[data-act="guest"]').first();await g.click();await g.waitFor({state:'hidden'});
  await page.evaluate(()=>afpVideo.start());await page.waitForFunction(()=>afpVideo.ready(),{},{timeout:45000});console.log('STARTED',browser.version());
  const out=[];fs.mkdirSync('heroic-'+tag,{recursive:true});
  for(const mode of ['tower'])for(const type of ['af37_kilicli_asker'])for(const team of ['ally'])for(const lane of [0]){
   const setup=await page.evaluate(([type,team,lane,mode])=>afpVideo.setup(team,lane,type,mode),[type,team,lane,mode]),trace=[];
   await page.evaluate(()=>afpVideo.duelStep());
   const q=await page.evaluate(()=>afpVideo.queuedFallback());
   assert.deepEqual(q.still,[256]);
   assert.equal(q.moving.length,tag==='queued-after'?3:1);
   console.log('RENDER_QUEUE',JSON.stringify(q));
   const capture=team==='ally'&&lane===1&&type==='af37_kilicli_asker';
   if(!capture)trace.push(...await page.evaluate(()=>Array.from({length:54},()=>afpVideo.duelStep())));
   else for(let i=0;i<54;i++){
    const f=await page.evaluate(()=>afpVideo.duelStep());trace.push(f);
    if(capture&&i<50&&i%2===0)await page.screenshot({path:'heroic-'+tag+'/'+type+'-'+String(i/2).padStart(3,'0')+'.jpg',type:'jpeg',quality:78});
   }
   assert.ok(trace.every(x=>!x.errors&&!x.paused&&x.alive));
   assert.ok(trace.at(-1).aHp<500&&trace.at(-1).bHp<500&&trace.some(x=>x.move>.4),JSON.stringify({type,team,lane,last:trace.at(-1)}));
   const result={mode,type,team,lane,setup,trace,min:Math.min(...trace.map(x=>x.dist)),hits:trace.at(-1).hits};
   const pre=trace.filter(f=>f.windup&&!f.eng&&f.move>.15);
   console.log(JSON.stringify({...result,trace:undefined,anticipation:pre.length,planted:pre.filter(f=>f.painted>.02).length,realContactLegs:trace.filter(f=>f.eng&&f.painted>.02).length}));out.push(result);
  }
  fs.writeFileSync('heroic-'+tag+'/result.json',JSON.stringify({hash,errors:errs,cases:out}));assert.deepEqual(errs,[]);
 }finally{await browser?.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
