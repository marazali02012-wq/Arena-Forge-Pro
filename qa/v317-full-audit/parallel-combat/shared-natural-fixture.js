window.qaSharedNatural=(()=>{
 const ev=[],ends=[]; let paints=0,peak=0;
 const start=af332OnAllySpawn;
 af332OnAllySpawn=function(u,...z){const r=start(u,...z); if(u?.isRoster&&u.team==='ally'&&u.lane>=0&&u.lane<=2)ev.push([elapsed,u.heroType,u.lane,u.x]);return r;};
 const stroke=ctx.strokeText.bind(ctx);
 ctx.strokeText=function(t,...z){if(playing&&/^[-+−]\\d+$/.test(String(t)))paints++;return stroke(t,...z);};
 return {
  start(){const prev=window.__AF39OnEnd;window.__AF39OnEnd=function(...z){ends.push(z[0]);return prev?.apply(this,z);};
   window.__afVsPass=true;window.__AFPQueueFallbackBypass=true;try{__AFP171Bridge.startGame('arena');}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false;}},
  state(){const s=window.__AFP295Debug.snap();peak=Math.max(peak,s.units.length);return {s,health:[allySharedHP,enemySharedHP],ev:ev.slice(),ends:ends.slice(),paints,peak,clock:elapsed,renderer:af321Mode,errors:window.__arenaForgeTickErrors||0};}
 };
})();