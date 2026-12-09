// Archived wrist channels. The game clock and impact triggers remain authoritative.
const afBulkRig=__RIG_DATA__;
function afBulkMix(a,q){
 if(!Number.isFinite(q))return null;
 q=clamp(q,a[0][0],a[a.length-1][0]);
 const [x,y,t]=interpKeys(a,q);return x.map((v,j)=>lerp(v,y[j],t));
}
function afBulkPose(u,P,now){
 const d=afBulkRig[u.heroType];
 if(!d||u._afBattleGhost||u.hp<=0||u.stunUntil>now||u.isBoss||u._af205Boss||u.isCommander)return null;
 if(P){
   const s=P.s-1,p=clamp(P.p,0,1);
   if(s<0||s>2)return null;
   if(d.phaseClips){const a=d.phaseClips[s];return afBulkMix(a,lerp(a[0][0],a[a.length-1][0],p));}
   const c=d.special;if(!c)return null;
   const r=afBulkMix(c.keys,lerp(c.cuts[s],c.cuts[s+1],p));
   if(d.m===36&&r)r[8]*=s===0?p:s===1?1:1-p;
   return r;
 }
 if(!d.normal)return null;
 if(u._af290WindEnd>now&&u._af290WindEnd>u._af290WindAt)
   return afBulkMix(d.normal,-1+clamp((now-u._af290WindAt)/(u._af290WindEnd-u._af290WindAt),0,1));
 const age=now-(u._afHitAt??-999);
 return u._afHits>0&&age>=0&&age<.26?afBulkMix(d.normal,age/.26):null;
}
function afBulkHands(K,M,i,r){
 const R=K.rig,S=i?'R':'L',h=R['h'+S],p=apply(M,FA[i]*6,h[0],h[1]),d=afBulkRig[K.name];
 let x,y,w;
 if(d.model==='grip'){
  const a=r[3]*D2R;x=r[1]-(i?10*Math.cos(a):0);y=r[2]-(i?10*Math.sin(a):0);w=r[6];
 }else if(d.model==='scout'){
  const bow=R.wh===S;x=h[0]+R.f*(bow?r[1]*24:r[3]*27+11);y=h[1]-(bow?r[2]*55:r[4]*53);w=r[5];
 }else if(d.model==='shield'){
  if(!R.shd)return;
  const sh=R.shd.h===S;x=h[0]+R.f*r[sh?1:3];y=h[1]+r[sh?2:4];w=r[8];
 }else{x=r[i?4:1];y=r[i?5:2];w=r[8];}
 const ik=armIK(K,M,i,[lerp(p[0],x,w),lerp(p[1],y,w)]);
 mulRot(M,UA[i]*6,M,CHEST*6,R['s'+S][0],R['s'+S][1],ik[0]);
 mulRot(M,FA[i]*6,M,UA[i]*6,R['e'+S][0],R['e'+S][1],ik[1]);
}
