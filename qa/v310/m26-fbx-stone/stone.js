const afM26Kind='af37_tas_devi',afM26Fx=new WeakMap();
function afM26Pose(u,P){
 if(u.heroType!==afM26Kind||u.hp<=0||u._afBattleGhost||u.stunUntil>elapsed||af285Lite())return null;
 if(P){
  if(P.s===AF285_WIND)return {k:'slam',q:10*P.p};
  if(P.s===AF285_CAST)return {k:'slam',q:10+5*P.p};
  if(P.s===AF285_REC)return {k:'slam',q:15+11*P.p};
  return null;
 }
 const age=elapsed-(u._afHitAt??-90);
 if(age>=0&&age<.33)return {k:'normal',q:13+13*age/.33};
 if(u._af290WindEnd>elapsed&&u._af290WindEnd>u._af290WindAt)
  return {k:'normal',q:13*Math.max(0,Math.min(1,(elapsed-u._af290WindAt)/(u._af290WindEnd-u._af290WindAt)))};
 return null;
}
function afM26Draw(f,p){
 const m=afM26Fx.get(f);
 if(!m||af285Lite())return false;
 const o=af285At(f.lane,f.x0),U=Math.min(58,o.px),R=Math.abs(af285At(f.lane,f.x0+.12).x-o.x);
 const grow=1-(1-Math.min(1,p*4.1))**2,a=(1-p)**1.25, all=[];
 const loc=(x,z,y=0)=>[o.x+x*(1+z*.15),o.y+U*(.18*z-y)*(1+z*.15)];
 const face=(ink,pts)=>{ctx.fillStyle=ink;ctx.beginPath();ctx.moveTo(...pts[0]);for(let j=1;j<pts.length;j++)ctx.lineTo(...pts[j]);ctx.closePath();ctx.fill();};
 ctx.save();
 try{
  ctx.globalAlpha=a;
  // Low central compression, then independent flat-sided granite slabs; no ice spikes or shield ring.
  const cx=o.x,cy=o.y+U*.055,rx=Math.max(4,R*(.27+.72*grow)),ry=U*.125;
  const shadow=ctx.createRadialGradient(cx,cy,0,cx,cy,rx);
  shadow.addColorStop(0,'rgba(43,24,23,.85)');shadow.addColorStop(.64,'rgba(94,58,39,.48)');shadow.addColorStop(1,'rgba(54,36,34,0)');
  ctx.save();ctx.translate(cx,cy);ctx.scale(1,ry/rx);ctx.translate(-cx,-cy);ctx.fillStyle=shadow;ctx.fillRect(cx-rx,cy-rx,rx*2,rx*2);ctx.restore();
  for(let i=0;i<12;i++){
   const side=i%2===0?1:-1,k=(Math.floor(i/2)+.63)/6;
   if(k>grow+.06)continue;
   const z=.38+((i*7)%5)*.13, x=side*(.13+k*.87)*R;
   const w=U*(.088+.031*(i%4)),q=Math.min(1,Math.max(0,(p-k*.09)*4.8));
   const yy=(.17+.041*(i%3))*Math.sin(Math.PI*q)*(1-.37*k);
   const lp=[loc(x-w,z),loc(x+w*.73,z-.04),loc(x+w,z+.27),loc(x-w*.51,z+.33)];
   const tp=[loc(x-w*.74,z+.01,yy),loc(x+w*.55,z-.03,yy*.79),loc(x+w*.75,z+.25,yy*.91),loc(x-w*.36,z+.28,yy*1.05)];
   all.push([z,lp,tp,i]);
  }
  for(const [,b,t,i] of all.sort((x,y)=>x[0]-y[0])){
   face('#58352a',[b[0],b[3],t[3],t[0]]);face('#a77355',[b[2],b[3],t[3],t[2]]);
   const top=ctx.createLinearGradient(t[0][0],t[0][1],t[2][0],t[2][1]);
   top.addColorStop(0,i%2?'#e2c18c':'#d3ae88');top.addColorStop(.52,'#b58a69');top.addColorStop(1,'#7f5843');
   face(top,t);
   face('#a47a5c',[t[0],[(t[0][0]+t[1][0])*.5,t[0][1]+.7],[(t[0][0]+t[2][0])*.5,(t[0][1]+t[2][1])*.5]]);
  }
  // Local grit on targets whose HP actually fell, not the unaffected fifth or adjacent lane.
  if(p<.73)for(const [u,x] of m.hit){
   const h=af285At(f.lane,x),rad=U*(.035+.07*p);
   for(let j=0;j<3;j++){
    const ang=j*2.28+p*2.4,uX=h.x+Math.cos(ang)*rad*2,uY=h.y+U*(.065-.22*Math.sin(p*Math.PI))+Math.sin(ang)*rad*.38,v=U*.027*(1-p);
    face(j===0?'#ede0c0':'#bb996b',[[uX-v,uY],[uX,uY-v*1.2],[uX+v,uY],[uX,uY+v*.7]]);
   }
  }
 }finally{ctx.restore();}
 return m.hit.map(([u])=>u.uid);
}
