/* Altın Nöbet draws only for recipients the original grant actually selected. */
var afM21Gold=new WeakMap();
const afM21Kind='af37_altin_muhafiz',afM21Bursts=new WeakMap(),afM21Sheet=new WeakMap();
function afM21Tag(t,u,main){
 if(t._af285DomeC===1&&t._af285Dome===elapsed)afM21Gold.set(t,{source:u,main,t0:elapsed});
}
function afM21Phase(u,env,P){
 if(env.dead||env.stun||!(u.hp>0)||u._afBattleGhost||af285Lite())return null;
 if(P?.s===AF285_WIND)return {k:'gift',q:-1+.72*P.p};
 if(P?.s===AF285_CAST)return {k:'gift',q:-.28+.28*P.p};
 if(P?.s===AF285_REC)return {k:'gift',q:P.p};
 if(!P){
  const age=elapsed-(u._afHitAt??-9);
  if(age>=0&&age<.26)return {k:'normal',q:age/.26};
  if(u._af290WindEnd>elapsed&&u._af290WindEnd>u._af290WindAt)
    return {k:'normal',q:Math.min(-.001,-1+(elapsed-u._af290WindAt)/(u._af290WindEnd-u._af290WindAt))};
 }
 return null;
}
function afM21GoldStyle(u){
 const m=afM21Gold.get(u);
 return m&&m.t0===u._af285Dome&&u._af285DomeC===1?m:null;
}
function afM21PalmCue(u,P){
 if(P.s!==AF285_WIND&&P.s!==AF285_CAST)return;
 const st=u._af321,v=af285Pos(u),s=Math.min(52,v.px),k=P.s===AF285_CAST?1:.23+.77*P.p;
 const h=st?.K&&st.M&&st.V?AF321.bonePoint(st.K,st.M,AF321.BONES.FA[1],178,150,st.V):null;
 const f=[v.x+af285Dir(u)*s*.30,v.y-s*.44];
 const q=h?.every(Number.isFinite)&&Math.hypot(h[0]-f[0],h[1]-f[1])<s*.84?h:f;
 const [x,y]=q,r=Math.max(3,s*(.066+.060*k));
 const g=ctx.createRadialGradient(x,y,0,x,y,r);
 g.addColorStop(0,'rgba(255,243,184,'+(.68*k)+')');g.addColorStop(.50,'rgba(231,181,81,'+(.42*k)+')');g.addColorStop(1,'rgba(175,102,34,0)');
 ctx.save();try{ctx.fillStyle=g;ctx.fillRect(x-r,y-r,r*2,r*2);}finally{ctx.restore();}
}
function afM21Filament(f,p){
 const z=afM21Bursts.get(f),u=z?.u,t=z?.t;
 if(!u||!t||!Number.isFinite(p))return false;
 if(!(p>=0&&p<.68)||t.hp<=0||(!units.includes(t))||!afM21GoldStyle(t))return true;
 const m=af285Pos(t),a=units.includes(u)?af285Pos(u):m,s=Math.min(m.px,53);
 const light=Math.min(1,.18+p*9)*Math.max(0,1-p/.68);
 const st=u._af321,hand=st?.K&&st.M&&st.V?AF321.bonePoint(st.K,st.M,AF321.BONES.FA[1],178,150,st.V):null;
 const palm=[a.x,a.y-a.px*.46];
 const from=hand?.every(Number.isFinite)&&Math.hypot(hand[0]-palm[0],hand[1]-palm[1])<a.px*.91?[...hand]:palm;
 const to=[m.x,m.y-s*.27];
 if(u===t){from[0]-=s*.36;from[1]-=s*.16;}
 const dx=to[0]-from[0],dy=to[1]-from[1];
 const pt=q=>[from[0]+dx*q,from[1]+dy*q-Math.sin(Math.PI*q)*s*.20];
 ctx.save();try{
  if(Math.hypot(dx,dy)>8){
   const g=ctx.createLinearGradient(...from,...to);
   g.addColorStop(0,'rgba(205,135,49,.25)');g.addColorStop(.55,'rgba(255,213,143,.71)');g.addColorStop(1,'rgba(255,247,204,.9)');
   ctx.strokeStyle=g;ctx.globalAlpha*=light;ctx.lineWidth=Math.max(1.4,s*.053);
   ctx.beginPath();ctx.moveTo(...from);
   for(let i=1;i<=8;i++)ctx.lineTo(...pt(i/8));
   ctx.stroke();
  }
  if(af285Lite())return true;
  const faces=[];
  for(let i=0;i<5;i++){
   const q=(i+.65)/6,loc=pt(q),r=(.026+.010*(i%3))*s,ang=Math.PI*p*4+i*.82;
   const project=(x,y,z)=>{const m=1/(1-z*.55);return [loc[0]+x*r*m,loc[1]+(y+z*.18)*r*m,z];};
   const ring=[];
   for(let k=0;k<4;k++){const x=Math.cos(k*Math.PI*.5+ang),z=Math.sin(k*Math.PI*.5+ang);ring.push(project(x,0,z*.28));}
   const hi=project(.10,-1.72,.035),lo=project(-.05,1.03,-.02);
   const colors=['#fff4ca','#af7736','#8c5d31','#f2cb77'];
   for(let k=0;k<4;k++){
    const j=(k+1)%4,dep=ring[k][2]+ring[j][2];
    faces.push([dep,colors[k],[ring[k],ring[j],hi]],[dep-.001,k===0?'#d6a153':'#895d33',[ring[k],ring[j],lo]]);
   }
  }
  ctx.globalAlpha=light*.93;
  for(const [,ink,v] of faces.sort((a,b)=>a[0]-b[0])){
   ctx.fillStyle=ink;ctx.beginPath();ctx.moveTo(v[0][0],v[0][1]);
   ctx.lineTo(v[1][0],v[1][1]);ctx.lineTo(v[2][0],v[2][1]);ctx.closePath();ctx.fill();
  }
 }finally{ctx.restore();}
 return true;
}
