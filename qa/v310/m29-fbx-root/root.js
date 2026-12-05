const afM29Kind='afn_kok_titani',afM29Fx=new WeakMap(),afM29AtImpact=new WeakMap(),afM29Count=new WeakMap();
window.__afM29Pose=function(u,now,age,rec,realWind){
 if(u.heroType!==afM29Kind||!(u.hp>0)||u._afBattleGhost||u.stunUntil>now||af285Lite())return null;
 const p=af285PoseOf(u);
 if(p){
  const exact=afM29AtImpact.get(u)===u._af285C;
  if(p.s===AF285_WIND)return {k:'root',q:34*p.p,f:p.p<.63?0:1};
  if(p.s===AF285_CAST)return !exact?{k:'root',q:34+23*p.p,f:2}:{k:'root',q:57+6*p.p,f:4};
  return {k:'root',q:65+25*p.p,f:p.p<.46?5:p.p<.80?6:7};
 }
 if(age>=0&&age<rec)return {k:'strike',q:12+28*Math.min(1,age/rec)};
 if(realWind){const v=(now-u._af290WindAt)/(u._af290WindEnd-u._af290WindAt);return {k:'strike',q:11*Math.max(0,Math.min(1,v))};}
 return null;
};
function afM29Draw(f,p){
 const e=afM29Fx.get(f);
 if(!e||af285Lite())return false;
 const z=af285At(f.lane,f.x0),px=Math.min(z.px,63),d=f.team==='ally'?1:-1;
 const pr=(x,y,dz)=>[z.x+d*x*px*(1+.19*dz),z.y+px*(dz*.28-y+.045)*(1+.19*dz)];
 const poly=(ink,P)=>{ctx.fillStyle=ink;ctx.beginPath();ctx.moveTo(...P[0]);for(let i=1;i<P.length;i++)ctx.lineTo(...P[i]);ctx.closePath();ctx.fill();};
 ctx.save();
 try{
  if(!e.t){
   const a=Math.min(1,p*4)*(1-p*.63),grow=Math.min(1,p*1.8);
   ctx.globalAlpha*=a*.62;
   for(let i=0;i<5;i++){
    const x=(i-2)*.11,k=(i%2?1:-1),w=(.18+.046*i)*grow;
    poly(i%2?'#c9bd71':'#7a6b3d',[pr(x+.06*k,0,.13),pr(x+.08*k,0,.21),pr(x+w*k,0,.36),pr(x+.21*k*grow,0,.25)]);
   }
   return ['cue',f.x0];
  }
  const u=e.t;
  if(u.hp<=0||u.lane!==f.lane||u._af264RootUntil<=elapsed)return ['off',u.uid];
  const grow=Math.min(1,p*4.7),rise=1-(1-grow)**2;
  const a=(1-p*p)*Math.min(1,.42+p*5);
  ctx.globalAlpha*=a;
  const branches=[
   [[-.41,0,-.19,.042],[-.27,.02,-.13,.054],[-.15,.17,-.13,.044],[-.11,.32,-.05,.021],[-.04,.34,-.02,.004]],
   [[.38,0,.20,.035],[.24,.02,.22,.053],[.12,.18,.14,.039],[.15,.30,.04,.030],[.09,.31,0,.004]],
   [[-.27,0,.26,.052],[-.11,.04,.24,.053],[.01,.18,.20,.036],[.15,.22,.19,.018],[.20,.24,.10,.005]],
  ];
  const fcs=[];
  const bark=['#4d3323','#765236','#aa804a','#e1b76a','#9d7647'];
  for(let j=0;j<branches.length;j++){
   const B=branches[j],rings=[];
   for(let i=0;i<B.length;i++){
    const [x,h,z,r]=B[i],k=i/4;
    if(k>rise+.18)break;
    const f=Math.min(1,(rise-k+.22)*4);
    const hh=h*f,rr=r*(.6+.4*f);
    rings.push(Array.from({length:5},(_,q)=>{
     const t=q*2*Math.PI/5+j*.64;
     return pr(x+Math.cos(t)*rr,hh+Math.sin(t)*rr,z+Math.sin(t)*rr*.89);
    }));
   }
   for(let i=0;i<rings.length-1;i++)for(let k=0;k<5;k++){
    const next=(k+1)%5;fcs.push([B[i][2]+(k===1?-.023:0),bark[(k+j)%5],[rings[i][k],rings[i+1][k],rings[i+1][next],rings[i][next]]]);
   }
  }
  for(const [,ink,pts] of fcs.sort((a,b)=>a[0]-b[0]))poly(ink,pts);
  if(rise>.48){
   for(let j=0;j<5;j++){
    const x=(j-2)*.092,d=(j%2?1:-1),h=.18+(j%3)*.049,dep=.02+(j%2)*.20;
    const a=pr(x,h,dep),b=pr(x+d*.061,h+.044,dep+.055),c=pr(x+d*.14,h+.045,dep+.02),v=pr(x+d*.075,h+.005,dep-.027),q=pr(x+d*.074,h+.026,dep+.016);
    poly('#8aa052',[a,b,q]);poly('#b6c674',[b,c,q]);poly('#526d39',[a,v,q,c]);
   }
  }
 }finally{ctx.restore();}
 return ['root',e.t.uid];
}
