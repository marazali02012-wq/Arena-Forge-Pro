// Paint only: keep the near fighter's contact pose readable in front of a large boss.
const af317BossContactCache=new WeakMap();
let af317BossPaintT=-Infinity,af317BossPaintSrc=null,af317BossPaintLen=-1,af317BossPaint=[];
function af317BossPaintRoster(){
 if(af317BossPaintT!==elapsed||af317BossPaintSrc!==units||af317BossPaintLen!==units.length){
   af317BossPaintT=elapsed;af317BossPaintSrc=units;af317BossPaintLen=units.length;
   af317BossPaint=units.filter(o=>o.hp>0&&(o.isBoss||o.enemyType==='boss')&&!o._af205Boss&&o._afpBossArtKey!=='colossus.stone_golem');
 }
 return af317BossPaint;
}
function af317BossContact(u,px){
 if(!playing||!af316DepthOrdinary(u)||(u._af285AirUntil||0)>elapsed||af323IsShooter(u))return 0;
 const cached=af317BossContactCache.get(u);
 if(cached&&cached.t===elapsed&&cached.w===W&&cached.h===H)return cached.dx;
 const x=laneX(u.x);
 let b=u._afTgt;
 const allowed=o=>o&&o.hp>0&&o.team!==u.team&&o.lane===u.lane&&
   (o.isBoss||o.enemyType==='boss')&&!o._af205Boss&&o._afpBossArtKey!=='colossus.stone_golem'&&
   !af264Hidden(o)&&!af264Buried(o)&&!afp179IsBuried(o);
 if(!allowed(b))b=af317BossPaintRoster().find(o=>o._afTgt===u&&allowed(o));
 let target=0;
 if(b){
   const bx=laneX(b.x), gap=Math.abs(bx-x), span=Math.abs(laneX(1)-laneX(0));
   const d=afp286Ensure(afp286KeyOf(b));
   const body=d?.norm?afp286ScreenH(b,d):0;
   if(body>px*1.55&&gap<span*.09){
    const direction=x===bx?(u.team==='ally'?-1:1):Math.sign(x-bx);
    const max=Math.min(px*.34,H*.043),blend=Math.max(0,Math.min(1,(span*.09-gap)/(span*.049)));
    const room=direction<0?x-laneX(.015):laneX(.985)-x;
    target=direction*Math.min(Math.max(0,room),max*blend);
   }
 }
 const dt=cached&&cached.w===W&&cached.h===H?elapsed-cached.t:0;
 const dx=dt>0&&dt<.25?cached.dx+(target-cached.dx)*Math.min(1,dt*15):target;
 if(dx||cached)af317BossContactCache.set(u,{t:elapsed,w:W,h:H,dx:Math.abs(dx)>.01?dx:0});
 return Math.abs(dx)>.01?dx:0;
}
