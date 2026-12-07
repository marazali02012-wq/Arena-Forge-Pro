'use strict';
const {chromium}=require('playwright'),fs=require('fs'),http=require('http'),crypto=require('crypto'),assert=require('node:assert/strict');
const path=process.argv[2], src=fs.readFileSync(path);
const hash=crypto.createHash('sha256').update(src).digest('hex');
const tag=process.argv[3];
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const probe=`
window.afpVideo=(()=>{
  const originalDraw=draw; let fixtureRender=true; draw=(...args)=>{if(fixtureRender)return originalDraw(...args);};
  let actor=null, painted=null, windup=null, cut=null, info=null, grip=null, path2d=0;
  const realDraw2D=AF321.draw2D,realPose=AF321.pose;
  AF321.pose=function(K,st,env){if(actor&&st===actor._af321)windup=!!env.eng;return realPose.apply(this,arguments);};
  AF321.draw2D=function(ctx,K,M,V,a,f,o,stride){
    if(!actor||K!==actor._af321?.K)return realDraw2D.apply(this,arguments);
    const original=ctx.drawImage, patches=[];let actualHand=null,bodyHand=null,parts=0;
    ctx.drawImage=function(img,sx,sy,sw,sh){if((img===K.img||img===K._afMizrakLayers?.body)&&sx<256)patches.push(sh);if((img===K.img||img===K._afMizrakLayers?.body)&&sx===0&&sy===0){const q=ctx.getTransform(),p=q.transformPoint({x:173,y:155});bodyHand=[p.x,p.y];}if(img instanceof HTMLCanvasElement&&arguments.length===3&&img.width<256)parts++;if(img===K._afMizrakLayers?.hand){const q=ctx.getTransform(),p=q.transformPoint({x:173,y:155});actualHand=[p.x,p.y];}return original.apply(this,arguments);};
    try{
      path2d++;
      painted=stride||0; info={name:K.name,body:K.rig.body,r:K.rig.fR,l:K.rig.fL,quad:!!K.rig.quad};
      return realDraw2D.apply(this,arguments);
     }finally{
      ctx.drawImage=original; cut=patches.length===3;
      const A=actor._af321, P=K.rig.hR;
      const t=AF321.bonePoint(K,M,AF321.BONES.CHEST,P[0],P[1],V);
      const h=AF321.bonePoint(K,M,AF321.BONES.FA[1],P[0],P[1],V);
      grip={dx:h[0]-t[0],dy:h[1]-t[1],layer:!!K._afMizrakLayers,actualHand,bodyHand,parts,tau:A.tau};
    }
  };
  let next=0, commands=[], death=0,hits=0, seen=new WeakSet();
  endGame=()=>{};
  const hit=af323ApplyHit;
  af323ApplyHit=function(a,v,...rest){const before=v.hp,r=hit.call(this,a,v,...rest);if(v.hp<before)hits++;return r;};
  const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);af316Raf=0;};
  return {
    start(allowGL){window.__AF321_FORCE_2D=!allowGL;window.__AFPOnlineContext=null;window.__afVsPass=true;window.__AFPQueueFallbackBypass=true;window.__afSeed=311;
      try{startGame('arena');}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false;}
      stop();if(!playing)throw Error('no game');
    },
    async matrixAudit(){
      const layer=document.createElement('canvas');layer.width=layer.height=290;
      const c=layer.getContext('2d'),calls=[],real=c.drawImage;
      c.drawImage=function(img,...a){if(img instanceof HTMLCanvasElement&&a.length===2&&img.width<256)calls.push({x:c.getTransform().e,y:c.getTransform().f});return real.apply(this,arguments);};
      const current=window.AF59Roster.ids();
      const textureRows=[];
      for(const id of current.filter(x=>window.AFNewMinions.has(x))){
        const u={heroType:id,team:'ally',hp:500,lane:1,x:.4,facingDir:1,attackPeriod:1,_afHits:1,_afHitAt:20};
        const pose=(t)=>{c.clearRect(0,0,290,290);return window.AFNewMinions.draw(u,c,t,140,190,72);};
        let ready=false;
        for(let i=0;i<55;i++){
          if(pose(20)?.state==='attack'){ready=true;break;}
          await new Promise(r=>setTimeout(r,12));
        }
        const read=[];
        if(ready)for(const t of [20,20.07,20.14,20.205,20.27]){
          const p=pose(t);
          const d=c.getImageData(90,90,100,110).data;let x=2166136261;
          for(let i=0;i<d.length;i++)x=Math.imul(x^d[i],16777619);
          read.push({state:p?.state,frame:p?.frame,bitmap:x>>>0});
        }
        textureRows.push({id,status:ready&&read.every(x=>x.state==='attack')&&new Set(read.map(x=>x.bitmap)).size>=3?'atlas-animated':'atlas-check',read});
      }
      return textureRows.concat(current.filter(id=>!window.AFNewMinions.has(id)).map(id=>{
        const art=afHeroArtSource(id),K=AF321.get(art);
        if(!K)return {id,art,status:'rig-unavailable'};
        if(K.rig.quad)return {id,art,status:'quadruped'};
        const st=AF321.newState(),V=AF321.view(K,140,190,.53,K.rig.f);
        const steps=[-0.45,0,.35],timings=[];
        for(const tau of steps){
          const M=AF321.pose(K,st,{t:12,dt:.04,X:137,facing:1,vCss:70,pxCss:55,k:.53,eng:true,cd:.05,period:.9,hits:1,hitAt:12,flash:0,stun:false,ranged:false,flight:.12,dead:false,deathT:0,cls:'hero',dbg:{tau,wW:0,p:0,wE:1}});
          c.clearRect(0,0,290,290);AF321.begin();
          const from=calls.length,start=performance.now();
          AF321.draw2D(c,K,M,V,1,null,null,0,.8);
          timings.push({n:calls.length-from,ms:performance.now()-start});
        }
        const moved=calls.length>0&&new Set(calls.map(o=>o.x.toFixed(1)+','+o.y.toFixed(1))).size>Math.max(...timings.map(t=>t.n));
        return {id,art,status:K.name==='af37_dovus_ustasi_ii'?'spear-pilot':moved?'articulated':'no-parts',cold:timings[0].ms,warm:timings.slice(1).map(t=>t.ms)};
      }));
    },
    inventory(){
      const keys=['af37_mizrak_ustasi','af37_isik_okcusu','af37_dovus_ustasi_ii','af37_isik_sifacisi'];
      return Object.fromEntries(keys.map(k=>[k,{listed:AF37_TYPES.includes(k), name:HERO_INFO[k]?.name||null,
        art:afHeroArtSource(k),prepared:PREP_HERO_TYPES.includes(k),rig:!!AF321_RIGS[k]}]));
    },
    ready(){draw(0);return !!battlefieldCacheCanvas&&window.__AFPBattleSceneFrameReady;},
    setup(team,lane,type,mode){
      // Unknown keys otherwise create a fabricated unit and silently use generic fallback art.
      if(!Object.hasOwn(HERO_INFO,type)||!AF37_TYPES.includes(type)||!af290Unit({heroType:type}))
        throw Error('Unknown playable card: '+type);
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
    duelStep(){
      const startMs=performance.now();painted=windup=cut=grip=null;tick(last+50);stop();
      const {a,b}=this.fixture;
      return {painted,windup,cut,info,grip,mode:af321Mode,elapsedMs:performance.now()-startMs,tau:a._af321?.tau, drawErrors:window.__afDrawErrors||0,eng:!!a._afEng,stunned:a.stunUntil>elapsed,x:a.x,t:elapsed,dist:Math.abs(a.x-b.x),move:a.animMove||0,walkWeight:a._af321?.wW||0,vis:a._vis?.x,visB:b._vis?.x,rev:a.facingDir,rig:a._af321?.K?.name,hits,errors:window.__arenaForgeTickErrors||0,paused:battlePaused,aHp:a.hp,bHp:b.hp,alive:units.includes(a)&&units.includes(b)};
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
  browser=await chromium.launch({executablePath:process.env.B||'/tmp/chromium',args:process.env.RENDER_GL==='1'?['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader']:['--no-sandbox','--disable-webgl','--disable-gpu']});
  const page=await browser.newPage({viewport:{width:+(process.env.WIDTH||800),height:360},deviceScaleFactor:1});const errs=[];
  page.on('pageerror',e=>errs.push(String(e)));
  await page.addInitScript(low=>{localStorage.setItem('afpFtueOffV1','1');if(low)localStorage.setItem('arenaForgeProSettingsV274',JSON.stringify({lowGraphics:true}));},process.env.LOW==='1');
  await page.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
  await page.goto('http://127.0.0.1:'+server.address().port+'/',{waitUntil:'load',timeout:90000});
  await page.waitForFunction(()=>window.afp309BootReady&&window.afpVideo,{},{timeout:60000});
  const g=page.locator('button[data-act="guest"]').first();await g.click();await g.waitFor({state:'hidden'});
  await page.evaluate(gl=>afpVideo.start(gl),process.env.RENDER_GL==='1');await page.waitForFunction(()=>afpVideo.ready(),{},{timeout:45000});console.log('STARTED',browser.version());
  const catalog=await page.evaluate(()=>afpVideo.inventory());
  assert.equal(catalog.af37_dovus_ustasi_ii.name,'Mızrak Ustası');
  assert.equal(catalog.af37_isik_sifacisi.name,'Işık Şifacısı');
  for(const unknown of ['af37_mizrak_ustasi','af37_isik_okcusu']){
    assert.equal(catalog[unknown].listed,false);
    await assert.rejects(page.evaluate(u=>afpVideo.setup('ally',0,u,'tower'),unknown),/Unknown playable card/);
  }
  console.log('CATALOG '+JSON.stringify(catalog));
  const env=await page.evaluate(()=>({gl:AF321.hasGL(),diag:AF321.diag}));console.log('RENDER '+JSON.stringify(env));
  const output=await page.evaluate(()=>afpVideo.matrixAudit());
  assert.equal(output.length,59);assert.deepEqual(errs,[]);
  fs.writeFileSync('matrix-'+tag+'.json',JSON.stringify({hash,output},null,2));
  console.log(JSON.stringify(output.reduce((stat,x)=>(stat[x.status]=(stat[x.status]||0)+1,stat),{})));
 }finally{await browser?.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
