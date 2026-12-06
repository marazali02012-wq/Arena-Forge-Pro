const afM32Kind='af37_kesifci',afM32Flights=new WeakMap(),afM32Marks=new WeakMap();
function afM32Pose(u,P){
 if(!P||u.hp<=0||u._afBattleGhost||u.stunUntil>elapsed||af285Lite())return null;
 if(P.s===AF285_WIND)return {q:40*P.p};
 if(P.s===AF285_CAST)return {q:41+22*P.p};
 if(P.s===AF285_REC)return {q:63+18*P.p};
 return null;
}
function afM32Poly(fill,coords){
 ctx.fillStyle=fill;ctx.beginPath();coords.forEach(([x,y],i)=>i?ctx.lineTo(x,y):ctx.moveTo(x,y));ctx.closePath();ctx.fill();
}
function afM32Draw(f,p){
 const lite=af285Lite();
 if(f.k==='scout_arrow'){
  const v=afM32Flights.get(f);if(!v)return false;
  const a=af285At(f.lane,f.x0),b=af285At(f.lane,f.x1);
  if(!v.origin){
   const s=v.u._af321,hand=!lite&&s?.P?.m32Grip&&s.M&&s.V&&AF321.muzzlePoint(s.K,s.M,s.V);
   const home=[a.x,a.y-a.px*.52];
   v.origin=hand?.every?.(Number.isFinite)&&Math.hypot(hand[0]-home[0],hand[1]-home[1])<a.px*.89?hand:home;
  }
  const [x,y]=v.origin,dx=b.x-x,dy=b.y-b.px*.54-y;
  const q=Math.max(0,Math.min(1,p)),arc=Math.sin(Math.PI*q)*a.px*.16;
  ctx.translate(x+dx*q,y+dy*q-arc);
  ctx.rotate(Math.atan2(dy-Math.cos(Math.PI*q)*a.px*.16*Math.PI,dx));
  const s=Math.min(43,a.px)/38,trail=lite?11:17;
  ctx.scale(s,s);
  const blur=ctx.createLinearGradient(-trail,0,-3,0);
  blur.addColorStop(0,'rgba(162,221,105,0)');blur.addColorStop(.73,'rgba(179,230,120,.50)');blur.addColorStop(1,'rgba(238,249,191,.91)');
  afM32Poly(blur,[[-trail,-1.5],[-3,-1.8],[-3,1.7],[-trail,.35]]);
  afM32Poly('#504121',[[-12,-.3],[-3,-.8],[0,0],[-3,1.15],[-12,.8]]);
  afM32Poly('#c5e982',[[-12,-.3],[-9,-2],[-7,-.7],[-9,.25]]);
  afM32Poly('#e8ef9a',[[-4,-.9],[0,-2.6],[5,0],[0,.2],[-2,.75]]);
  afM32Poly('#a77635',[[5,0],[0,2.2],[-4,1.2],[0,.2]]);
  return true;
 }
 const hit=afM32Marks.get(f);
 if(!hit)return false;
 const {t,u}=hit;if(t.hp<=0||!units.includes(t)||t._af285MarkBy!==u||t._af285MarkUntil<=elapsed)return true;
 const a=af285Pos(t),s=Math.min(47,a.px),th=p*Math.PI*3;
 const x=a.x,y=a.y-s*.88;
 const op=Math.min(1,Math.max(0,(1-p)*8))*(.74+.24*Math.exp(-p*9));
 ctx.globalAlpha=op;
 // Small beveled green survey marker centered above the actual marked unit.
 for(let j=0;j<3;j++){
  const z=Math.cos(th+j*2.0944),off=Math.sin(th+j*2.0944)*s*.13,k=s*(.091+z*.022);
  if(z<-.32)continue;
  afM32Poly('#224827',[[x+off,y-2*k],[x+off+k,y-k],[x+off,y+.35*k],[x+off-k,y-k]]);
  afM32Poly('#c3f385',[[x+off,y-2*k],[x+off+k,y-k],[x+off,y-.12*k]]);
  afM32Poly('#7ca753',[[x+off,y-2*k],[x+off,y-.12*k],[x+off-k,y-k]]);
 }
 if(p<.13&&!lite){
  const q=p/.13;ctx.globalAlpha=(1-q)*.93;
  const hx=a.x,hy=a.y-s*.52;
  for(let j=0;j<6;j++){
   const A=j*1.04+.16,R=s*(.04+q*.24),dx=Math.cos(A),dy=Math.sin(A);
   const m=hx+dx*R,n=hy+dy*R,k=s*(1-q)*.075;
   afM32Poly(j%2?'#e9f9a1':'#8fcf68',[[m+dx*k,n+dy*k],[m-dy*k*.42,n+dx*k*.42],[m-dx*k*.68,n-dy*k*.68],[m+dy*k*.42,n-dx*k*.42]]);
  }
 }
 return true;
}
