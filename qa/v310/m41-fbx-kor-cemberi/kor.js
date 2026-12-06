const afM41Kind='af37_ates_buyucusu';
function afM41Pose(u,P){
 if(!P||u.hp<=0||u._afBattleGhost||u.stunUntil>elapsed||af285Lite())return null;
 if(P.s===AF285_WIND)return {k:'enter',q:16*P.p};
 if(P.s===AF285_CAST)return {k:'shoot',q:15*P.p};
 if(P.s===AF285_REC)return {k:'exit',q:13*P.p};
 return null;
}
function afM41Ellipse(x,y,rx,ry){
 ctx.beginPath();ctx.ellipse(x,y,rx,ry,0,0,Math.PI*2);
}
function afM41Path(points){
 ctx.beginPath();points.forEach(([x,y],i)=>i?ctx.lineTo(x,y):ctx.moveTo(x,y));ctx.closePath();
}
function afM41Draw(f,p){
 const warning=f.k==='ember_ring',lo=af285Lite(),c=af285At(f.lane,f.x0);
 const A=af285At(f.lane,f.x0-(warning?f.a:.065)),B=af285At(f.lane,f.x0+(warning?f.a:.065));
 const R=Math.abs(B.x-A.x)/2,r=R*.24,s=Math.min(c.px,52);
 if(!(R>0&&s>0&&Number.isFinite(c.x+c.y)))return false;
 const x=c.x,y=c.y+1;
 if(warning){
  const g=ctx.createLinearGradient(0,y-r,0,y+r);
  g.addColorStop(0,'rgba(106,35,22,.14)');g.addColorStop(.7,'rgba(101,29,13,.25)');g.addColorStop(1,'rgba(136,37,11,.47)');
  ctx.globalAlpha=.71+.29*p;ctx.fillStyle=g;afM41Ellipse(x,y,R,r);ctx.fill();
  ctx.lineWidth=3.3;ctx.strokeStyle='rgba(34,14,13,.78)';ctx.stroke();
  ctx.lineWidth=1.1+1.1*p;ctx.strokeStyle=p>.72?'#ffc178':'#d76c3f';ctx.stroke();
  if(!lo){
   const q=Math.PI*2*p;
   ctx.globalAlpha=.32+.34*p;ctx.strokeStyle='#ffe09a';ctx.lineWidth=1.5;
   ctx.beginPath();ctx.ellipse(x,y,R*.95,r*.88,0,Math.PI*.5,Math.PI*.5+q);ctx.stroke();
   for(let j=0;j<4;j++){
    const a=j*Math.PI/2,dx=Math.cos(a),dy=Math.sin(a);ctx.globalAlpha=.46+.34*p;ctx.fillStyle='#fff0bc';
    afM41Path([[x+dx*(R-1),y+dy*r],[x+dx*(R-5)-dy*1.8,y+dy*(r-3)+dx*1.2],[x+dx*(R-8),y+dy*(r-4)],[x+dx*(R-5)+dy*1.8,y+dy*(r-3)-dx*1.2]]);ctx.fill();
   }
  }
  return ['warning',f.lane,f.x0,R];
 }
 // A bounded ground release, not a per-unit hit. Original #4 stays unchanged.
 const q=Math.min(1,p/.78),fade=(1-q)*(1-q),n=lo?3:7;
 if(fade<.012)return ['spent',f.lane,f.x0,f.a];
 const lit=f.a>0;
 const glow=ctx.createRadialGradient(x,y,0,x,y,R*.86);
 glow.addColorStop(0,lit?'rgba(255,225,148,.52)':'rgba(247,157,82,.31)');glow.addColorStop(1,'rgba(210,70,20,0)');
 ctx.globalAlpha=fade;ctx.fillStyle=glow;afM41Ellipse(x,y,R*.94,r*.9);ctx.fill();
 // Fire filaments on front/back points of a world-space ellipse. Near side gets wider/bolder.
 for(let j=0;j<n;j++){
  const a=(j+.5)*Math.PI/n,cx=Math.cos(a),sz=Math.sin(a),jx=x+cx*R*(.32+.64*q);
  for(const z of [-sz,sz]){
   const base=y+z*r*(.46+.47*q),scale=.8+z*.19;
   const h=s*(lit?.29:.16)*scale*(.35+.95*Math.sin(Math.min(1,q+.22)*2.7))*(.8+.1*(j%3)),w=s*.075*scale;
   const g=ctx.createLinearGradient(0,base-h,0,base+2);
   g.addColorStop(0,'rgba(255,98,38,0)');g.addColorStop(.55,'#ff7938');g.addColorStop(.88,'#ffe19f');g.addColorStop(1,'#9f3619');
   ctx.globalAlpha=fade*(z>0?.92:.59);ctx.fillStyle=g;ctx.beginPath();ctx.moveTo(jx-w,base);
   ctx.bezierCurveTo(jx-w*.42,base-h*.32,jx+cx*w*.2,base-h*.58,jx+cx*w,base-h);
   ctx.bezierCurveTo(jx+cx*w*.77,base-h*.61,jx+w*1.5,base-h*.25,jx+w,base);ctx.closePath();ctx.fill();
  }
 }
 return ['release',f.lane,f.x0,f.a];
}
