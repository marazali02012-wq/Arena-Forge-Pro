const afM34Kind='af37_muhendis_nisanci',afM34Flights=new WeakMap(),afM34Impact=new WeakMap();
function afM34Pose(u,P){
 if(!P||u.hp<=0||u._afBattleGhost||u.stunUntil>elapsed||af285Lite())return null;
 if(P.s===AF285_WIND)return {q:P.p*8};
 if(P.s===AF285_CAST)return {q:8+13*P.p};
 if(P.s===AF285_REC)return {q:21+11*P.p};
 return null;
}
function afM34Poly(color,ps){ctx.fillStyle=color;ctx.beginPath();ps.forEach(([x,y],i)=>i?ctx.lineTo(x,y):ctx.moveTo(x,y));ctx.closePath();ctx.fill();}
function afM34Draw(f,p){
 if(f.k==='ability_bolt'){
  const a=af285At(f.lane,f.x0),b=af285At(f.lane,f.x1),v=afM34Flights.get(f);if(!v)return false;
  if(!v.o){
   const st=v.u._af321,w=st?.K?.rig?.w?.[0];
   const q=w?.c&&st.M&&st.V&&AF321.bonePoint(st.K,st.M,AF321.BONES.WP[1],w.c[0],w.c[1],st.V);
   const home=[a.x,a.y-a.px*.54];v.o=q?.every?.(Number.isFinite)&&Math.hypot(q[0]-home[0],q[1]-home[1])<a.px*.90?q:home;
  }
  const [x,y]=v.o,xp=b.x-x,yp=b.y-a.px*.53-y,q=Math.min(1,p),s=Math.min(51,a.px)/38;
  ctx.translate(x+xp*q,y+yp*q);ctx.rotate(Math.atan2(yp,xp));ctx.scale(s,s);
  const L=af285Lite()?15:28,g=ctx.createLinearGradient(-L,0,4,0);
  g.addColorStop(0,'rgba(90,189,182,0)');g.addColorStop(.65,'rgba(117,236,223,.49)');g.addColorStop(1,'rgba(239,251,216,.97)');
  afM34Poly(g,[[-L,.75],[-6,-1.55],[2,-2.2],[5,0],[1,2.12],[-L,1.21]]);
  afM34Poly('#f9f3c0',[[-1,-2],[5,0],[0,.25],[-4,.12]]);
  afM34Poly('#6ba99c',[[5,0],[-.8,1.49],[-5,.64],[0,.25]]);
  return true;
 }
 const h=afM34Impact.get(f);if(!h)return false;
 const a=af285At(f.lane,f.x0),s=Math.min(49,a.px),x=a.x,y=a.y-s*.56,fade=(1-p)*(1-p),d=f.team==='ally'?1:-1;
 const halo=ctx.createRadialGradient(x,y,0,x,y,s*.53);
 halo.addColorStop(0,h.armor?'rgba(255,252,206,.98)':'rgba(192,250,227,.86)');
 halo.addColorStop(.43,h.armor?'rgba(95,231,211,.53)':'rgba(64,199,175,.35)');halo.addColorStop(1,'rgba(84,193,175,0)');
 ctx.globalAlpha=fade;ctx.fillStyle=halo;ctx.beginPath();ctx.ellipse(x,y,s*(h.armor?.52:.33),s*.24,0,0,Math.PI*2);ctx.fill();
 const count=af285Lite()?3:(h.armor?8:4);
 for(let j=0;j<count;j++){
  const ang=j*2.399+.35,cs=Math.cos(ang),sn=Math.sin(ang),r=s*(.042+.52*Math.sqrt(p))*(.74+j*.045);
  const a=x+cs*r*d+p*d*s*.11,b=y+sn*r*.62+p*p*s*.24,w=s*(.034+.020*(j%3))*(1-p);
  ctx.globalAlpha=(1-p)*.95;
  afM34Poly(j%3===0?'#ffeb9e':'#bfeee1',[[a+cs*w*d,b+sn*w],[a-sn*w*.75,b+cs*w*.52],[a-cs*w*d,b-sn*w],[a+sn*w*.56,b-cs*w*.4]]);
  afM34Poly(j%3===0?'#b3824e':'#4d8f8d',[[a+cs*w*d,b+sn*w],[a,b],[a+sn*w*.56,b-cs*w*.4]]);
 }
 return true;
}
