const afM40Kind='af37_mavi_buyucu',afM40Flights=new WeakMap(),afM40Contacts=[];
function afM40Pose(u,P){
 if(!P||u.hp<=0||u._afBattleGhost||u.stunUntil>elapsed||af285Lite())return null;
 if(P.s===AF285_WIND)return {q:17*P.p};
 if(P.s===AF285_CAST)return {q:P.p<1/3?17+69*P.p:40+22.5*(P.p-1/3)};
 if(P.s===AF285_REC)return {q:55+21*P.p};
 return null;
}
function afM40Hit(u,t,lane,i){
 afM40Contacts.push({id:t.uid,x:t.x,lane,i,team:u.team,t:elapsed});
 if(afM40Contacts.length>18)afM40Contacts.shift();
}
function afM40Poly(color,ps){ctx.fillStyle=color;ctx.beginPath();ps.forEach(([x,y],i)=>i?ctx.lineTo(x,y):ctx.moveTo(x,y));ctx.closePath();ctx.fill();}
function afM40Draw(f,p){
 const v=afM40Flights.get(f);if(!v)return false;
 const delay=v.i?.12:0;
 const dt=elapsed-f.t0-delay;if(dt<0)return true;
 const a=af285At(f.lane,f.x0),b=af285At(f.lane,f.x1),s=Math.min(a.px,52),d=f.team==='ally'?1:-1;
 if(!v.o){
  const st=v.u._af321,w=st?.K?.rig?.w?.[0];
  const m=w?.c&&st?.M&&st?.V&&AF321.bonePoint(st.K,st.M,AF321.BONES.WP[1],w.c[0],w.c[1],st.V),h=[a.x,a.y-s*.62];
  v.o=m?.every?.(Number.isFinite)&&Math.hypot(m[0]-h[0],m[1]-h[1])<a.px*1.04?m:h;
 }
 const [x,y]=v.o,q=Math.min(1,dt/Math.max(.01,f.life-delay)),dx=b.x-x,dy=b.y-s*.56-y,arc=v.i?s*.21:s*.06;
 ctx.translate(x+q*dx,y+q*dy-Math.sin(Math.PI*q)*arc);
 ctx.rotate(Math.atan2(dy-Math.cos(Math.PI*q)*arc*Math.PI,dx||d));
 const L=s*(af285Lite()?.38:.64),r=s*(v.i?.104:.091),glow=ctx.createLinearGradient(-L,0,r,0);
 glow.addColorStop(0,'rgba(90,153,247,0)');glow.addColorStop(.63,v.i?'rgba(90,230,248,.58)':'rgba(82,135,254,.67)');glow.addColorStop(1,'rgba(221,247,255,.99)');
 afM40Poly(glow,[[-L,r*.16],[-L*.42,-r*.65],[0,-r*1.10],[r*.94,0],[-.10*r,r*.99],[-L*.52,r*.40]]);
 afM40Poly(v.i?'#edffff':'#bfe9ff',[[-r*.9,0],[0,-r*.83],[r*1.09,0],[0,r*.56]]);
 if(v.i&&!af285Lite())afM40Poly('rgba(196,253,255,.54)',[[-L*.74,r*.66],[-L*.23,r*.75],[r*.65,0],[-L*.15,r*1.07]]);
 return true;
}
function afM40Impact(){
 for(let j=afM40Contacts.length-1;j>=0;j--){
  const f=afM40Contacts[j],age=elapsed-f.t;if(age<-.001||age>=.34){afM40Contacts.splice(j,1);continue;}
  const q=Math.max(0,age/.34),a=af285At(f.lane,f.x),s=Math.min(49,a.px),x=a.x,y=a.y-s*.56,fade=(1-q)*(1-q),lo=af285Lite();
  ctx.save();
  try{
   const g=ctx.createRadialGradient(x,y,0,x,y,s*(f.i?.49:.39));
   g.addColorStop(0,'rgba(230,254,255,.98)');g.addColorStop(.45,f.i?'rgba(91,228,230,.68)':'rgba(86,142,255,.64)');g.addColorStop(1,'rgba(56,113,230,0)');
   ctx.globalAlpha=fade;ctx.fillStyle=g;ctx.beginPath();ctx.ellipse(x,y,s*(f.i?.44:.36),s*.31,0,0,6.2832);ctx.fill();
   for(let k=0;k<(lo?3:f.i?7:5);k++){
    const t=k*2.399+.2,c=Math.cos(t),v=Math.sin(t),r=s*(.064+.32*Math.sqrt(q)),X=x+c*r,Y=y+v*r*.77-q*s*.09,w=s*(.029+.020*(k%4))*(1-q);
    ctx.globalAlpha=(1-q)*.96;
    afM40Poly(f.i?'#d8ffff':'#b6dbff',[[X+c*w,Y+v*w],[X-v*.5*w,Y+c*.5*w],[X-c*w,Y-v*w*.7]]);
    afM40Poly(f.i?'#4b9eae':'#576dbf',[[X+c*w,Y+v*w],[X-c*w,Y-v*w*.7],[X+v*.5*w,Y-c*.5*w]]);
   }
  }finally{ctx.restore();}
 }
}
