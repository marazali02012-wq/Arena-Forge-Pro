window.__qaNatural=(()=>{
 const trace={peak:0,peakUpper:0,peakMixedUpper:0,foreignNumbers:0,damage:0,hud:0,damagedByUpper:0,shadowMisses:0,lanes:[0,0,0],peakByTeam:[0,0],portalDrops:0,topVisible:0};
 let shown=null,lo=null,ro=null,lastCuts='',canvasCtx=ctx;
 const damage=drawCombatTexts,ft=ctx.fillText,measure=CanvasRenderingContext2D.prototype.measureText,drawFn=draw;
 const nodes=[...document.querySelectorAll('#homeTowerScore,#enemyTowerScore,#matchTime')];
 let boundaries=[];
 function boxes(){ boundaries=nodes.map(n=>n.getBoundingClientRect()).filter(r=>r.width>0&&r.height>0); }
 ctx.fillText=function(t,x,y,...args){
  if(shown){
   const str=String(t);
   if(/^-[1-9]\d*$/.test(str)){
    trace.damage++;
    const m=measure.call(this,str),v=this.getTransform(),p=new DOMPoint(x,y).matrixTransform(v),k=this.canvas.getBoundingClientRect();
    const px=k.left+p.x*k.width/this.canvas.width,py=k.top+p.y*k.height/this.canvas.height;
    const fx=k.width/this.canvas.width,fy=k.height/this.canvas.height;
    const b=[px-m.actualBoundingBoxLeft*fx,py-m.actualBoundingBoxAscent*fy,px+m.actualBoundingBoxRight*fx,py+m.actualBoundingBoxDescent*fy];
    if(boundaries.some(d=>b[0]<d.right&&b[2]>d.left&&b[1]<d.bottom&&b[3]>d.top))trace.hud++;
   }else if(str.trim())trace.foreignNumbers++;
  }
  return ft.call(this,t,x,y,...args);
 };
 drawCombatTexts=function(...args){shown=playing;try{return damage.apply(this,args);}finally{shown=null;}};
 draw=function(...args){if(playing){const total=units.filter(u=>u.hp>0&&!u.isBarrier&&!u._afBattleGhost);const upper=total.filter(u=>u.lane===0);
  trace.peak=Math.max(trace.peak,total.length);trace.peakUpper=Math.max(trace.peakUpper,upper.length);
  if(upper.some(u=>u.team==='ally')&&upper.some(u=>u.team==='enemy'))trace.peakMixedUpper=Math.max(trace.peakMixedUpper,upper.length);
  trace.peakByTeam[0]=Math.max(trace.peakByTeam[0],total.filter(u=>u.team==='ally').length);
  trace.peakByTeam[1]=Math.max(trace.peakByTeam[1],total.filter(u=>u.team==='enemy').length);
  for(const u of total)trace.lanes[u.lane]=(trace.lanes[u.lane]||0)+1;
  if(lo!==null&&(allySharedHP<lo||enemySharedHP<ro))trace.portalDrops++;
  lo=allySharedHP;ro=enemySharedHP;if(!boundaries.length||trace.topVisible%90===0)boxes();
  trace.topVisible++;
 }
 return drawFn.apply(this,args);}
 const basePlay=af330ApplyAllyPlay;
 af330ApplyAllyPlay=function(...a){const out=basePlay.apply(this,a);if(out?.ok)trace.localPaidPlays=(trace.localPaidPlays||0)+1;return out;};
 return ()=>({...trace,lastElapsed:elapsed,netDamage:window.__AFPOnlineContext?.af317LastDamageNumber||0, cardDraws:battleDrawCount, localPaidPlays:trace.localPaidPlays||0});
})();
