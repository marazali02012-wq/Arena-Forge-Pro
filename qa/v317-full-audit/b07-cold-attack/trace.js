(()=>{
 const raw=afBatchDraw2D;
 const events={};
 let seq=0,unitsSeen=new WeakMap();
 window.__b07pool=()=>afBatchBitmapPool?.stats();
 window.__b07Seed=(n)=>{let x=n;Math.random=()=>((x=(Math.imul(x,1664525)+1013904223)>>>0)/4294967296);};
 window.__b07ArrangeHand=()=>{
   const matches=id=>battleCardMap[id]?.type==='af37_cuce_savasci';
   const at=battleDeckQueue.findIndex(matches);
   if(!battleHandSlots.some(matches)&&at>=0){
    [battleHandSlots[0],battleDeckQueue[at]]=[battleDeckQueue[at],battleHandSlots[0]];
    renderBattleRoster();
   }
   return battleHandSlots.some(matches);
 };
 window.__b07Reset=()=>{for(const k of Object.keys(events))delete events[k];seq=0;unitsSeen=new WeakMap();};
 window.__b07Read=()=>({keys:Object.keys(afBatch2DData).filter(k=>k==='af37_cuce_savasci'),events:Object.values(events)});
 afBatchDraw2D=function(u,K,st,env,...rest){
  let t=null;
  if(u.team==='ally'&&u.heroType==='af37_cuce_savasci'&&afBatch2DData[u.heroType]&&u.hp>0&&!u._afBattleGhost){
   if(!unitsSeen.has(u)){const id=++seq;unitsSeen.set(u,id);events[id]={seen:elapsed,bitmapOnFirstDraw:!!afBatchBitmapPool?.peek(u.heroType),ready:null,eligible:null,hit:null,drawn:null,missesBeforeHit:0};}
   t=events[unitsSeen.get(u)];
   if(t.ready===null&&afBatchBitmapPool?.peek(u.heroType))t.ready=elapsed;
   if(t.hit===null&&u._afHits>0)t.hit=u._afHitAt;
   if(!env.stun&&Number.isFinite(st.tau)&&((st.tau<0&&u._af290WindEnd>env.t)||(st.tau>=0&&u._afHits>0&&env.t-u._afHitAt<.5))&&!af285PoseOf(u)){
     if(t.eligible===null)t.eligible=elapsed;
     const ok=raw.call(this,u,K,st,env,...rest);
     if(ok&&t.drawn===null)t.drawn=elapsed;
     if(!ok&&t.hit===null)t.missesBeforeHit++;return ok;
   }
  }
  return raw.call(this,u,K,st,env,...rest);
 };
})();
