/* V310 M13: faceted axe-edge travel and localized steel sparks; draw only. */
const afM13Kind='af37_elit_kadin_savasci',afM13SpecialHit=new WeakMap(),afM13Affected=new WeakMap(),afM13Normals=[];
function afM13Phase(u,env,P){
 if(u.heroType!==afM13Kind||!(u.hp>0)||env.stun||u._afBattleGhost)return null;
 if(P?.s===AF285_WIND)return {kind:'wide',t:-1+.77*P.p};
 if(P?.s===AF285_CAST)return {kind:'wide',t:-.23+.23*P.p};
 if(P?.s===AF285_REC&&Math.abs((afM13SpecialHit.get(u)??-9)-u._af285A)<.09)
   return {kind:'wide',t:P.p};
 if(!P){
   const t=elapsed-(u._afHitAt??-9);
   if(t>=0&&t<.32)return {kind:'normal',t:t/.32};
   if(u._af290WindEnd>elapsed&&u._af290WindEnd>u._af290WindAt)
     return {kind:'normal',t:Math.min(-.003,-1+(elapsed-u._af290WindAt)/(u._af290WindEnd-u._af290WindAt))};
 }
 return null;
}
function afM13AxeHead(u){
 const s=u?._af321;
 if(!s?.K?.m13RigidPixels||!s.M||!s.V)return null;
 return AF321.bonePoint(s.K,s.M,AF321.BONES.WP[1],210,140,s.V);
}
function afM13Triangles(x,y,s,d,q,wide,hit=true){
 if(!(Number.isFinite(x+y+s)&&s>=10&&q>=0&&q<1))return;
 const cells=[],steps=wide?12:6;
 const fade=(1-q)**1.45;
 // The leading dark bevel and illuminated side are different depths
 // on a shallow, tapering radial slab. No compositing glow or flat line.
 const width=wide?.81:.40, rise=wide?.45:.28, interval=(wide?1.76:1.11)*(1-.40*q);
 const rows=[];
 for(let i=0;i<=steps;i++){
   const t=i/steps, a=(wide?-1.48:-.88)+interval*t+q*.56;
   const z=Math.sin(t*Math.PI)*(.133+.09*Math.sin(a))-(1-t)*.14;
   const thick=(.07+(wide?.097:.070)*Math.sin(t*Math.PI)**.68)*(1-.26*q);
   const radius=(.16+.83*t)*width*(1-.10*q);
   const basic=[Math.cos(a)*radius+.20*t,Math.sin(a)*rise+.10*t,z];
   rows.push([[-thick,.013,-.038],[0,-.031,.052],[thick,.043,-.017]].map(([ax,ay,az])=>{
    const h=basic[2]+az, sc=1/(1-h*.45);
    return [x+d*(basic[0]+ax)*s*sc,y+(basic[1]+ay-h*.29)*s*sc,h];
   }));
 }
 for(let i=1;i<rows.length;i++){
  const a=rows[i-1],b=rows[i],rim=i%3===0?'#ffecd6':'#e1e8f0';
  const face=wide?(i%3===0?'#9b9ac4':'#b3b3cf'):'#b7c0c8';
  for(const [l,r,t,c] of [[a[0],b[0],b[1],'#665779'],[a[0],b[1],a[1],face],[a[1],b[1],b[2],rim],[a[1],b[2],a[2],wide?'#c4a7c0':'#c5ced5']])
    cells.push([l,r,t,c,l[2]+r[2]+t[2]]);
 }
 cells.sort((a,b)=>a[4]-b[4]);
 ctx.save();try{
  ctx.globalAlpha*=fade*(hit?(wide?.70:.82):.26);
  for(const [a,b,c,col] of cells){ctx.fillStyle=col;ctx.beginPath();ctx.moveTo(a[0],a[1]);ctx.lineTo(b[0],b[1]);ctx.lineTo(c[0],c[1]);ctx.closePath();ctx.fill();}
 }finally{ctx.restore();}
}
function afM13Chips(x,y,s,d,q){
 if(!(q>=0&&q<1&&s>10))return;
 ctx.save();try{
  for(let i=0;i<3;i++){
   const a=-.83+i*.59,L=(.16+i*.035)*(1-.55*q)*s,dep=(i-1)*.08+q*.15,
     sc=1/(1-dep*.45),hx=x+d*(.08+i*.06+q*.33)*s*sc,hy=y+Math.sin(a)*q*s*.28-dep*.34*s;
   const dx=d*Math.cos(a)*L,dy=Math.sin(a)*L,wx=-dy*.46,wy=dx*.46;
   ctx.globalAlpha=(1-q)*.74;
   ctx.fillStyle=i===1?'#fff2cf':'#e1e7ff';
   ctx.beginPath();ctx.moveTo(hx+dx,hy+dy);ctx.lineTo(hx+wx,hy+wy);ctx.lineTo(hx-dx*.49,hy-dy*.49);ctx.closePath();ctx.fill();
   ctx.fillStyle=i===1?'#937a79':'#947fa4';
   ctx.beginPath();ctx.moveTo(hx+dx,hy+dy);ctx.lineTo(hx-dx*.49,hy-dy*.49);ctx.lineTo(hx-wx,hy-wy);ctx.closePath();ctx.fill();
  }
 }finally{ctx.restore();}
}
function afM13Sweep(f,p){
 const v=afM13Affected.get(f);
 if(!v||af285Lite()||!v.u._af321?.K?.m13RigidPixels||v.u._afBattleGhost)return false;
 if(!v.anchor){
  const h=afM13AxeHead(v.u),s=af285Pos(v.u),d=af285Dir(v.u),z=Math.min(s.px,57);
  const xy=[s.x+d*z*.23,s.y-z*.43];
  if(h?.every(Number.isFinite)&&Math.hypot(h[0]-xy[0],h[1]-xy[1])<z*.85){
   xy[0]=.68*xy[0]+.32*h[0];xy[1]=.68*xy[1]+.32*h[1];
  }
  v.anchor=[...xy,z,d];
  v.points=v.victims.map(e=>{const t=af285Pos(e),a=Math.min(t.px,48);return [t.x-a*.20*d,t.y-a*.40,a,d];});
 }
 afM13Triangles(...v.anchor,p/.79,true,v.points.length>0);
 // Three visibly separate contacts only for the victims from the real hit.
 for(const point of v.points)afM13Chips(...point,p/.50);
 return true;
}
function afM13Normal(u,t){
 if(af285Lite()||u._afBattleGhost||t._afBattleGhost||!u._af321?.K?.m13RigidPixels||u.lane!==t.lane||afM13Normals.length>=3)return false;
 afM13Normals.push({u,t,at:elapsed,lane:t.lane,origin:null});return true;
}
function afM13NormalDraw(){
 for(let i=afM13Normals.length-1;i>=0;--i){
  const e=afM13Normals[i],q=(elapsed-e.at)/.18;
  if(!(q>=0&&q<1)||!units.includes(e.u)||e.u.lane!==e.lane||e.t.lane!==e.lane){afM13Normals.splice(i,1);continue;}
  if(!e.origin){
   const s=af285Pos(e.t),a=Math.min(s.px,55),d=af285Dir(e.u),x=s.x-d*a*.27,y=s.y-a*.48,h=afM13AxeHead(e.u);
   const n=h?.every(Number.isFinite)&&Math.hypot(h[0]-x,h[1]-y)<a*.75;
   e.origin=[n?x*.61+h[0]*.39:x,n?y*.61+h[1]*.39:y,a,d];
  }
  afM13Triangles(...e.origin,q,false);
 }
}
