window.qaP28Combat=(()=>{
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);af316Raf=0};
 const ids=new WeakMap();
 let draws=[],damage=[],paint=[],end=[],seq=0,n=0,mathCalls=0,activeDraw=false,activeText=false,focus=null;
 const uid=u=>u?[u.uid??null,u.heroType??u.enemyType??null,u.team,u.lane]:null;
 const isBoss=u=>u?.isBoss||u?.enemyType==='boss';
 const ce=af264CombatEvent; af264CombatEvent=function(kind,v,a,num,...args){
   if(['damaged','kill','death'].includes(kind))damage.push([elapsed,kind,uid(v),uid(a),num??null,args[0]??null,v?.hp??null]);
   return ce.call(this,kind,v,a,num,...args);
 };
 const originalDraw=draw; draw=function(...args){
   const before=units.slice(),r=originalDraw.apply(this,args);
   if(before.length!==units.length||before.some((u,i)=>u!==units[i]))draws.push([elapsed,before.map(uid),units.map(uid)]);
   return r;
 };
 const origHero=drawHero;let body=[],bossFrame=null,bossRows=[];
 drawHero=function(u,...args){
   const r=origHero.call(this,u,...args);
   if(activeDraw&&u._vis){body.push({actor:u,id:uid(u),boss:!!isBoss(u),x:u.x,hp:u.hp,v:[u._vis.x,u._vis.y,u._vis.px]}); if(isBoss(u))bossFrame=u;}
   return r;
 };
 const originalSlot=af310UpperDamageSlot, originalTexts=drawCombatTexts, stroke=ctx.strokeText.bind(ctx);
 af310UpperDamageSlot=function(t,base,used,size,obstacles){
   const r=originalSlot.call(this,t,base,used,size,obstacles);
   if(activeText&&t.life>0){
      if(!ids.has(t))ids.set(t,++seq);
      const text=String(t.text);
      if(/^[-+−]\d+$/.test(text)){
        const m=ctx.measureText(text), pad=ctx.lineWidth/2;
        const box=r?[r.x-m.actualBoundingBoxLeft-pad,r.y-m.actualBoundingBoxAscent-pad,r.x+m.actualBoundingBoxRight+pad,r.y+m.actualBoundingBoxDescent+pad]:null;
        const cross=box?obstacles.filter(k=>box[0]<k.r&&box[2]>k.l&&box[1]<k.b&&box[3]>k.t).length:0;
        focus={id:ids.get(t),text,alpha:ctx.globalAlpha,base:[base.x,base.y],pos:r?[r.x,r.y]:null,box,cross,strokes:0};paint.push(focus);
      }
   }
   return r;
 };
 ctx.strokeText=function(t,...args){if(activeText&&focus&&focus.text===String(t)&&focus.pos?.[0]===args[0]&&focus.pos?.[1]===args[1])focus.strokes++;return stroke(t,...args);};
 drawCombatTexts=function(...args){activeText=true;try{return originalTexts.apply(this,args)}finally{activeText=false;focus=null;}};
 const drawAudit=draw;draw=function(...args){
   if(gameMode!=='boss')return drawAudit.apply(this,args);
   activeDraw=true;body=[];bossFrame=null;
   try{return drawAudit.apply(this,args)}finally{
    activeDraw=false;
    if(bossFrame){
     const b=bossFrame, m=units.find(u=>u.heroType==='af37_kilicli_asker'&&u.team==='ally'&&u._afTgt===b&&u.lane===b.lane&&u.hp>0);
     if(m){
      const bi=body.findIndex(z=>z.actor===b),mi=body.findIndex(z=>z.actor===m),dx=Math.abs(b.x-m.x);
      if(bossRows.length<500)bossRows.push({elapsed,boss:uid(b),minion:uid(m),bi,mi,dx,range:unitAttackRange(m),bhp:b.hp,mhp:m.hp,positions:body.filter(z=>z.actor===b||z.actor===m).map(({actor,...z})=>z),adjacent:Math.abs(bi-mi)===1});
     }
    }
   }
 };
 function make(type,team,lane,x,uid){
  const st=heroStats(type);
  return {uid,heroType:type,team,lane,x,hp:st.hp,maxHp:st.hp,atk:st.atk,cd:.2,attackPeriod:st.period,isRoster:true,speed:(team==='ally'?1:-1)*Math.abs(st.speed||.052),power:st.power,mass:st.mass,dots:{},showLabelUntil:0,spawnedAt:-20,facingDir:team==='ally'?1:-1,phase:(uid%17)*.037};
 }
 function seeded(seed){let m=seed;mathCalls=0;Math.random=()=>{mathCalls++;m=(Math.imul(m,1664525)+1013904223)>>>0;return m/4294967296;};af330SeedRng(seed);}
 return {
  ready(){draw(0);return window.__AFPBattleSceneArtReady===true;},
  start(){window.__afSeed=4225;window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;
   try{startGame('arena')}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false}stop();window.__AF321_FORCE_2D=true;af321Mode='2d';},
  setup(seed,negative){stop();elapsed=0;n=0;last=lastPresentedFrame=performance.now();
   af285ResetBattleEffects();AFX.clear();fallenUnits=[];shots=[];af323Shots=[];af323Resolved=[];combatTexts=[];
   if(af332B?.ally&&af332B?.enemy)af332B.ally.hero=af332B.enemy.hero='valen';
   const front=['afn_toprak_yarici','afn_gece_yirticisi','af37_kilicli_asker'];
   const back=['af37_orman_okcu','af37_kilicli_asker','af37_ates_buyucusu','af37_arbaletci'];
   units=[];draws=[];damage=[];paint=[];
   for(const [j,side] of ['enemy','ally'].entries())for(const lane of [2,0,1])for(let i=0;i<4;i++){
     const u=make(i?back[(lane+i)%back.length]:front[lane],side,lane,[.16,.5,.84][lane]+(j?-1:1)*(.028+i*.024),701+j*100+lane*10+i);
     units.push(u);
   }
   seeded(seed);
   const b=units.slice();if(negative)units.sort((a,b)=>a.x-b.x);draw(0);stop(); const mutation=b.some((u,i)=>u!==units[i]);
   return {mutation, roster:b.map(uid),engine:af321Mode};
  },
  run(count,extra){const rows=[];for(let i=0;i<count&&playing;i++){
    stop();if(extra){draw(0);draw(0);stop();}
    paint=[];damage=[];
    enemyClock=eventClock=enemyEnergy=enemyGoldClock=-1000;tick(last+40);stop();n++;
    rows.push({n,t:elapsed,rng:af330State,roster:units.map(u=>[uid(u),u.hp,u.x,u.cd,u.phase,uid(u._afTgt)]),
     visual:units.filter(u=>['afn_toprak_yarici','afn_gece_yirticisi','af37_orman_okcu'].includes(u.heroType)).map(u=>[uid(u),u._af285S??null,u._af285A??null,u._af285B??null,u._vis?.top??null,u._af321?.P?.m03Grip??null]),mathCalls,damage:damage.slice(),paint:paint.slice(),portal:[allySharedHP,enemySharedHP],err:window.__afLastDrawError||null,tickErrors:window.__arenaForgeTickErrors||0,orderChanges:draws.length});
   }return rows;},
  naturalStart(){const prev=window.__AF39OnEnd;window.__AF39OnEnd=function(...args){end.push(args[0]);return prev?.apply(this,args);};return window.__AFPSStartColossusBattleV36074(1);},
  naturalState(){return {t:elapsed,lanes:window.__AFP295Debug.snap().lanes,info:units.filter(x=>isBoss(x)||x.heroType==='af37_kilicli_asker').map(x=>[uid(x),x.hp,x.x]),bossRows,damage:damage.filter(d=>d[2]&&(/boss/i.test(d[2][1]||'')||d[2][1]==='af37_kilicli_asker')),end,playing,mode:gameMode,tickErrors:window.__arenaForgeTickErrors||0,drawError:window.__afLastDrawError||null,canvas:af321Mode};}
 };
})();
