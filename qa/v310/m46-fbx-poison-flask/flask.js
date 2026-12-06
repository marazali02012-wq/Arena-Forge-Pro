const afM46Kind='af37_zehirci';
const afM46Throws=new WeakMap();let afM46Poison=new WeakMap();
function afM46Pose(u,P){
 if(!P||u.hp<=0||u._afBattleGhost||u.stunUntil>elapsed||af285Lite())return null;
 if(P.s===AF285_WIND)return {q:17*P.p};
 if(P.s===AF285_CAST)return {q:17+17*P.p};
 if(P.s===AF285_REC)return {q:34+14*P.p};
 return null;
}
function afM46Poly(pts,color){
 ctx.fillStyle=color;ctx.beginPath();pts.forEach(([x,y],i)=>i?ctx.lineTo(x,y):ctx.moveTo(x,y));ctx.closePath();ctx.fill();
}
function afM46Vial(f,p){
 const e=afM46Throws.get(f);if(!e)return false;
 const A=af285At(f.lane,f.x0),B=af285At(f.lane,f.x1),s=Math.min(A.px,48),d=f.team==='ally'?1:-1;
 if(!e.o){
  const a=[A.x+d*s*.12,A.y-s*.67],st=e.u._af321, R=st?.K?.rig;
  if(R&&st.M&&st.V){
   const h=R.hR,w=AF321.bonePoint(st.K,st.M,AF321.BONES.FA[1],h[0],h[1],st.V);
   if(w?.every?.(Number.isFinite)&&Math.hypot(w[0]-a[0],w[1]-a[1])<s*.63){a[0]=w[0];a[1]=w[1];}
  }
  e.o=a;
 }
 const end=[B.x,B.y-s*.52],q=Math.max(0,Math.min(1,p)),xy=t=>[e.o[0]+(end[0]-e.o[0])*t,e.o[1]+(end[1]-e.o[1])*t-s*.48*Math.sin(Math.PI*t)];
 const [x,y]=xy(q),w=s*.095,h=s*.177;
 if(!af285Lite())for(let k=3;k>0;k--){
  if(q<k*.075)continue;const [a,b]=xy(q-k*.075);ctx.globalAlpha=.49-k*.09;ctx.fillStyle='#b6f06d';
  ctx.beginPath();ctx.ellipse(a,b,s*(.041-k*.006),s*.026,0,0,Math.PI*2);ctx.fill();
 }
 ctx.globalAlpha=1;ctx.translate(x,y);ctx.rotate(d*(.90+q*4.35));
 afM46Poly([[-w*.44,-h],[w*.44,-h],[w*.45,-h*.56],[w,-h*.08],[w,h*.65],[w*.60,h],[-w*.62,h],[-w,h*.65],[-w,-h*.10],[-w*.45,-h*.57]],'#263725');
 afM46Poly([[-w*.31,-h*.51],[-w*.77,-h*.05],[-w*.78,h*.61],[-w*.53,h*.82],[w*.53,h*.82],[w*.78,h*.55],[w*.77,-h*.02],[w*.31,-h*.53]],'#a1cc72');
 afM46Poly([[-w*.65,h*.04],[-w*.53,h*.70],[w*.55,h*.73],[w*.67,h*.47],[w*.66,-h*.09],[w*.24,h*.09]],'#628a35');
 afM46Poly([[-w*.64,h*.19],[-w*.58,h*.64],[-w*.13,h*.72],[-w*.16,h*.15]],'#cef171');
 afM46Poly([[-w*.49,-h*1.11],[w*.49,-h*1.11],[w*.44,-h*.79],[-w*.43,-h*.79]],'#cc9960');
 afM46Poly([[-w*.31,-h*.41],[-w*.65,-h*.04],[-w*.61,h*.26],[-w*.49,h*.13],[-w*.50,-h*.03]],'#f6facc');
 return ['vial',f.lane,f.x0,f.x1,f.t0];
}
function afM46Draw(){
 const out=[];
 for(const t of units){
  const m=afM46Poison.get(t);if(!m)continue;
  const dot=t.dots?.poison;
  if(t.hp<=0||t._afBattleGhost||dot!==m.dot||dot.source!==m.u||dot.until<=elapsed){afM46Poison.delete(t);continue;}
  const a=af285Pos(t),s=Math.min(a.px,45),x=a.x,y=a.y+s*.02;
  if(!(s>0&&Number.isFinite(x+y)))continue;
  out.push(['poison',t.uid,t.lane,dot.until,dot.dps]);
  ctx.save();
  try{
   const f=Math.min(1,(dot.until-elapsed)/.25),n=af285Lite()?3:5;
   const grd=ctx.createRadialGradient(x,y,0,x,y,s*.34);
   grd.addColorStop(0,'rgba(81,123,45,.48)');grd.addColorStop(.53,'rgba(71,113,53,.28)');grd.addColorStop(1,'rgba(43,77,43,0)');
   ctx.globalAlpha=f;ctx.fillStyle=grd;ctx.beginPath();ctx.ellipse(x,y,s*.35,s*.13,0,0,Math.PI*2);ctx.fill();
   for(let k=0;k<n;k++){
    const p=(elapsed*1.45+k*.27+t.uid*.033)%1,dx=Math.cos(k*2.399)*s*(.20+.12*p),yy=y-s*(.04+.38*p),r=s*.057*(.53+.63*p);
    ctx.globalAlpha=f*(Math.sin(Math.PI*p)*.88);ctx.fillStyle=k%2?'#9ac853':'#6da644';
    ctx.beginPath();ctx.ellipse(x+dx,yy,r,r*.75,0,0,Math.PI*2);ctx.fill();
    ctx.fillStyle='#eef6a3';ctx.beginPath();ctx.ellipse(x+dx-r*.24,yy-r*.25,r*.27,r*.25,0,0,Math.PI*2);ctx.fill();
   }
  }finally{ctx.restore();}
 }
 return out;
}
