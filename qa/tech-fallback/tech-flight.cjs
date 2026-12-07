'use strict';
const fs=require('node:fs'),assert=require('node:assert/strict'),{createServer}=require('node:http'),{chromium}=require('playwright'),crypto=require('node:crypto');
const [src,out]=process.argv.slice(2);
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const hook=`
window.afRosterAudit=(()=>{
 let audit=null;
 const liveHit=af323ApplyHit;
 af323ApplyHit=function(u,v,d,...rest){
   const before=v.hp,r=liveHit.call(this,u,v,d,...rest);
   if(audit&&u===audit.actor&&v===audit.target)audit.impacts.push({t:+elapsed.toFixed(5),damage:before-v.hp});
   return r;
 };
 const liveShell=af268ShellHit;
 af268ShellHit=function(s){
   const before=audit?[audit.target.hp,...audit.extras.map(u=>u.hp)]:null;
   const r=liveShell.call(this,s);
   if(audit&&s.u===audit.actor&&s.primary===audit.target){
     const after=[audit.target.hp,...audit.extras.map(u=>u.hp)];
     audit.impacts.push({t:+elapsed.toFixed(5),damage:before[0]-after[0],area:before.slice(1).map((h,i)=>h-after[i+1])});
   }
   return r;
 };
 const minions=window.AFNewMinions,afOrig2D=AF321.draw2D,afOrigDraw=drawHero;
 let drawing=null;
 window.AFNewMinions=Object.freeze({...minions,draw(...args){
   const r=minions.draw(...args);
   if(audit&&audit.actor===drawing&&r){audit.paths.atlas++;audit.frames[r.state]??=new Set();audit.frames[r.state].add(r.frame);}
   return r;
 }});
 AF321.draw2D=function(ctx,K,M,V,...r){
   if(audit&&audit.actor===drawing){
     audit.paths.rigid++;
     const st=drawing._af321;
     if(Number.isFinite(st?.tau)){
       audit.taus.add(Math.round(st.tau*20));
       let o=AF321.BONES.FA[0]*6;
       audit.hands.add([M[o],M[o+1],M[o+2],M[o+3]].map(n=>n.toFixed(3)).join(':'));
     }
   }
   return afOrig2D.call(this,ctx,K,M,V,...r);
 };
 const paint=ctx.drawImage;
 ctx.drawImage=function(im,...args){
   if(audit&&audit.actor===drawing){
     if(typeof afM01Baked!=='undefined'&&im===afM01Baked) audit.paths.meshBake++;
     if(typeof afTank2DBaked!=='undefined'&&im===afTank2DBaked) audit.paths.meshBake++;
     if(((typeof afBatch2DCache!=='undefined'&&afBatch2DCache.get(drawing.heroType)===im)||(typeof afBatchBitmapPool!=='undefined'&&afBatchBitmapPool?.peek(drawing.heroType)===im))){audit.paths.meshBake++;const frame=args[0]/args[2]+4*args[1]/args[3];
       audit.bakedFrames.add(frame);audit.lastBaked={t:elapsed,frame};}
   }
   return paint.call(this,im,...args);
 };
 drawHero=function(u){drawing=u;try{return afOrigDraw(u);}finally{drawing=null;}};
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};
 function unit(type,team,x,stats,hp,uid){
  return {uid,team,lane:1,x,hp,maxHp:hp,atk:stats.atk,power:stats.power,speed:0,mass:stats.mass,cd:.05,attackPeriod:stats.period,
    phase:.11,heroType:type,level:stats.level,isRoster:true,isHero:false,facingDir:team==='ally'?1:-1,dots:{},_af285R:Infinity};
 }
 return {
  begin(){
   window.__AF321_FORCE_2D=true;
   window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;
   try{startGame('arena');}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false;}
   stop(); if(!playing)throw Error('cannot start real arena');
   return AF59_SELECTED_IDS.map(type=>({type,title:HERO_INFO[type].name,source:afHeroArtSource(type),role:AF290_CARDS[type]?.role,delivery:AF290_CARDS[type]?.delivery,atlas:minions.has(type)}));
  },
  ready(){draw(.016);return !!battlefieldCacheCanvas&&!!battlefieldCacheKey&&window.__AFPBattleSceneFrameReady===true;},
  setup(type,team,far){window.__bowFar=far;
   if(typeof afBatchBitmapPool!=='undefined')afBatchBitmapPool?.releaseReady();
   stop();playing=true;battlePaused=false;gameMode='arena';gameSpeed=1;elapsed=10;
   enemyClock=0;eventClock=0;window.__AFPOnlineContext=null;
   window.__afSeed=0x59313;af330State=0x59313;let seed=0x59313;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
   af285ResetBattleEffects();af323Shots=[];af323Resolved=[];shots=[];particles=[];combatTexts=[];fallenUnits=[];
   const stats=heroStats(type),dummy=heroStats('af37_agir_zirhli');
   const extent=Math.min(.23,(AF290_CARDS[type]?.range||.2)*(window.__bowFar?.86:.58));
   const a=unit(type,team,.5,stats,stats.hp,1),
         b=unit('af37_agir_zirhli',team==='ally'?'enemy':'ally',team==='ally'?.5+extent:.5-extent,dummy,10000,2);
   b.cd=999999;
   const extras=[];
   if(type==='af37_savas_muhendisi'){
    const dir=team==='ally'?1:-1,secondary=unit('af37_agir_zirhli',b.team,b.x+dir*.032,dummy,10000,3),
      otherLane=unit('af37_agir_zirhli',b.team,b.x,dummy,10000,4);
    secondary.cd=otherLane.cd=999999;otherLane.lane=0;extras.push(secondary,otherLane);
   }
   units=[a,b,...extras];af264Start(a);
   const R=af320Resolve(a);
   if(minions.has(type))minions.preload(type,true);
   audit={actor:a,target:b,extras,paths:{atlas:0,rigid:0,meshBake:0},frames:{},bakedFrames:new Set(),shots:[],impacts:[],seen:new WeakSet(),lastBaked:null,taus:new Set(),hands:new Set(),name:HERO_INFO[type].name,source:R.kind,
    delivery:AF290_CARDS[type]?.delivery??null,rig:AF321.get(R.kind)?.rig?.atk??null,
    errors0:window.__arenaForgeTickErrors||0,drawErrors0:window.__afDrawErrors||0,marks:0};
   last=performance.now();lastPresentedFrame=last;draw(0);stop();
  },
  async prime(){
    if(typeof afBatchBitmapPool!=='undefined'&&afBatchBitmapPool){await afBatchBitmapPool.wait(audit.actor.heroType);return;}
    if(typeof afBatch2DCache!=='undefined'&&afBatch2DCache.has(audit.actor.heroType)){
      await afBatch2DCache.get(audit.actor.heroType).decode();
    }
  },
  probe(n){
   for(let i=0;i<n;i++){
    stop();enemyClock=0;eventClock=0;tick(last+40);stop();
    for(const shot of af323Shots){
      if(shot.u!==audit.actor||audit.seen.has(shot)||(shot.kind==='shell'?shot.primary!==audit.target:shot.target!==audit.target))continue;
      let sx=shot.x0,sy=shot.y0;
      if(shot.kind==='shell'){
        sx=laneX(shot.fromX);sy=laneY(shot.fromLane??shot.lane,sx)-af320ChestY(audit.actor)*.68;
      }
      if(!Number.isFinite(sx)||!Number.isFinite(sy))continue;
      audit.seen.add(shot);
      const q={anchorY:+audit.actor._vis.y.toFixed(5),kind:shot.kind,t0:+shot.t0.toFixed(5),t1:+shot.t1.toFixed(5),x:+sx.toFixed(5),y:+sy.toFixed(5)};
      if(shot.kind==='shell'){q.atX=shot.atX;q.fromX=shot.fromX;q.lane=shot.lane;q.fromLane=shot.fromLane;}
      const framed=audit.lastBaked?.t===elapsed?audit.lastBaked.frame:null;
      if(framed!==null){
        if(q.kind!=='shell'){
          const v=audit.actor._af321.V,z=audit.actor._vis,rec=afBatch2DData[audit.actor.heroType];
          const by=rec[6][framed],scale=v[3]*audit.actor._af321.K.Hs/128;
          q.skew=+Math.hypot(z.x+by[0]*Math.sign(v[0])*audit.actor._af321.K.rig.f*scale-sx,z.y+by[1]*scale-sy).toFixed(4);
        }
        q.frame=framed;
      }
      audit.shots.push(q);
    }
    audit.marks=Math.max(audit.marks,audit.actor._afHits||0);
   }
   return {xy:audit.actor._vis&&{x:audit.actor._vis.x,y:audit.actor._vis.y,px:audit.actor._vis.px},shots:audit.shots,impacts:audit.impacts,bakedFrames:[...audit.bakedFrames],name:audit.name,source:audit.source,delivery:audit.delivery,rig:audit.rig,atlasErrors:minions.failed(),hits:audit.marks,applied:10000-audit.target.hp,
     paths:audit.paths,frames:Object.fromEntries(Object.entries(audit.frames).map(([k,v])=>[k,[...v].sort()])),tauCount:audit.taus.size,handTransforms:audit.hands.size,
     errors:(window.__arenaForgeTickErrors||0)-audit.errors0,drawErrors:(window.__afDrawErrors||0)-audit.drawErrors0};
  }
 }
})();
`;
(async()=>{
 const source=fs.readFileSync(src,'utf8');assert.equal(source.split(marker).length,2);
 const html=source.replace(marker,hook+marker);
 const server=createServer((_,res)=>{res.setHeader('Content-Type','text/html; charset=utf-8');res.end(html);});
 await new Promise(r=>server.listen(0,'127.0.0.1',r));
 const b=await chromium.launch({executablePath:process.env.B,args:['--no-sandbox','--disable-dev-shm-usage','--disable-webgl','--disable-gpu']});
 const errors=[],results=[];
 try{
  const p=await b.newPage({viewport:{width:+(process.env.WIDTH||740),height:360}});
  p.on('pageerror',e=>errors.push(String(e)));await p.addInitScript(()=>localStorage.setItem('afpFtueOffV1','1'));
  await p.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
  if(p.routeWebSocket)await p.routeWebSocket(/.*/,w=>w.close());
  await p.goto('http://127.0.0.1:'+server.address().port,{waitUntil:'domcontentloaded',timeout:120000});
  await p.waitForFunction(()=>window.afp309BootReady&&window.afRosterAudit,null,{timeout:90000});
  const guest=p.locator('button[data-act="guest"]').first();await guest.waitFor({state:'visible'});await guest.click();await guest.waitFor({state:'hidden'});
  const roster=await p.evaluate(()=>afRosterAudit.begin());
  assert.equal(new Set(roster.map(x=>x.type)).size,59);
  await p.waitForFunction(()=>afRosterAudit.ready(),null,{timeout:60000});
  const from=+(process.env.FROM||0),to=+(process.env.TO||59);
  const only=(process.env.ONLY||'').split(',').filter(Boolean);
  for(const spec of roster.slice(from,to).filter(x=>!only.length||only.includes(x.type))){
   for(const team of ['ally','enemy']){
    await p.evaluate(([t,s,far])=>afRosterAudit.setup(t,s,far),[spec.type,team,process.env.FAR==='1']);
    await p.waitForTimeout(25);
    await p.evaluate(()=>afRosterAudit.prime());
    let a;
    if(process.env.CAPTURE_DIR){
      fs.mkdirSync(process.env.CAPTURE_DIR,{recursive:true});
      let tick=0;
      for(const n of [3,3,3,3,4,4,4,8,8,8]){
        tick+=n;
        const d=await p.evaluate(n=>{const a=afRosterAudit.probe(n),c=document.querySelector('#game');return {a,b64:c.toDataURL('image/png').split(',')[1]};},n);
        fs.writeFileSync(process.env.CAPTURE_DIR+'/'+spec.type+'-'+team+'-'+tick+'.png',Buffer.from(d.b64,'base64'));
        fs.writeFileSync(process.env.CAPTURE_DIR+'/'+spec.type+'-'+team+'-'+tick+'.json',JSON.stringify(d.a.xy));
        a=d.a;
      }
    }else{
      for(let group=0;group<3;group++){await p.evaluate(()=>afRosterAudit.probe(12));}
      a=await p.evaluate(()=>afRosterAudit.probe(12));
    }
    results.push({...spec,team,...a});
    fs.writeFileSync(out,JSON.stringify({sha:crypto.createHash('sha256').update(source).digest('hex'),from,to,results,errors},null,2));
   }
   console.log(spec.type,results.slice(-2).map(x=>[x.hits,x.applied,x.paths.atlas,x.paths.rigid,x.paths.meshBake,x.errors,x.drawErrors]));
  }
  assert(!errors.length,errors.join('\n'));
  assert(results.every(x=>!x.errors&&!x.drawErrors),JSON.stringify(results.filter(x=>x.errors||x.drawErrors)));
 }finally{await b.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});

