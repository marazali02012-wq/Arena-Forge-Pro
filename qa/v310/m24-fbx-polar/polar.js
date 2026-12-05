const afM24Kind='afn_kutup_kiricisi',afM24Lands=new WeakMap(),afM24Fx=new WeakMap();
window.__afM24Pose=function(u,now,age,rec,realWind){
 if(u.heroType!==afM24Kind||!(u.hp>0)||u._afBattleGhost||u.stunUntil>now||af285Lite())return null;
 const P=af285PoseOf(u),land=afM24Lands.get(u);
 if(P){
  if(P.s===AF285_WIND)return {k:'slam',q:13*P.p,f:Math.min(2,Math.floor(3*P.p))};
  if(P.s===AF285_CAST)return !land||land.c!==u._af285C?{k:'slam',q:13+3*P.p,f:2}:{k:'slam',q:17+6*P.p,f:3+Math.min(2,Math.floor(3*P.p))};
  return {k:'slam',q:24+8*P.p,f:6+Math.floor(P.p)};
 }
 if(age>=0&&age<rec)return {k:'normal',q:15+17*age/rec};
 if(realWind){const p=(now-u._af290WindAt)/(u._af290WindEnd-u._af290WindAt);return {k:'normal',q:Math.min(15,Math.max(0,15*p))};}
 return null;
};
function afM24Ground(f,p){
 const m=afM24Fx.get(f);
 if(!m||af285Lite())return false;
 const origin=af285At(f.lane,m.x),d=f.team==='ally'?1:-1,z=Math.min(origin.px,70);
 const front=af285At(f.lane,m.x+d*.147),width=Math.abs(front.x-origin.x);
 const k=Math.min(1,p*5.6),ease=1-(1-k)*(1-k);
 const a=Math.min(1,.68+p*8)*(1-p*p),faces=[];
 const proj=(xx,yy,zz)=>{const t=.97+zz*.16;return [origin.x+d*xx*t,origin.y+(zz*.22-yy)*z*t,zz];};
 ctx.save();try{
  ctx.globalAlpha*=a;
  // Ground shadow and cold bounced light under the broken slabs, not a shield ring.
  const cx=origin.x+d*(z*.3+width*.38*ease),cy=origin.y+z*.013,rx=Math.max(4,width*.48*ease),ry=Math.max(2,z*.075);
  const shade=ctx.createRadialGradient(cx,cy,0,cx,cy,rx);
  shade.addColorStop(0,'rgba(23,67,92,.68)');shade.addColorStop(.61,'rgba(26,60,83,.34)');shade.addColorStop(1,'rgba(18,31,46,0)');
  ctx.save();ctx.translate(cx,cy);ctx.scale(1,ry/rx);ctx.translate(-cx,-cy);
  ctx.fillStyle=shade;ctx.fillRect(cx-rx,cy-rx,rx*2,rx*2);ctx.restore();
  // Jagged cut on the floor. Two icy lips flank a dark, narrow split.
  for(let i=0;i<7;i++){
   const g=i/7,gn=(i+1)/7,shift=Math.sin(i*1.9)*.105,next=Math.sin((i+1)*1.9)*.105;
   if(g>=ease)break;
   const x=z*.20+g*width*.79,xn=z*.20+Math.min(ease,gn)*width*.79;
   const r=.037+.018*(i%2),h=.018+.008*(i%3);
   const draw=(ink,v)=>{ctx.fillStyle=ink;ctx.beginPath();ctx.moveTo(v[0][0],v[0][1]);for(let j=1;j<v.length;j++)ctx.lineTo(v[j][0],v[j][1]);ctx.closePath();ctx.fill();};
   draw('#193042',[proj(x,0,shift-r*1.8),proj(xn,0,next-r*1.8),proj(xn,0,next+r*1.8),proj(x,0,shift+r*1.8)]);
   draw('#81d6f1',[proj(x,h,shift-r*2.2),proj(xn,h,next-r*2.2),proj(xn,0,next-r),proj(x,0,shift-r)]);
   draw('#326d99',[proj(x,0,shift+r),proj(xn,0,next+r),proj(xn,h,next+r*2.7),proj(x,h,shift+r*2.7)]);
  }
  // Short raised prisms are grounded on the lane; they never become a head-height screen.
  for(let i=0;i<8;i++){
   const g=(i+.6)/9;if(ease<g)continue;
   const q=Math.min(1,(p-g*.105)*5),fade=Math.max(0,1-p*.87),w=(.058+.025*(i%4))*z;
   const xx=z*.22+width*.77*g,depth=(i%2?1:-1)*(.19+.08*(i%3));
   const hh=(.14+.035*((i+1)%3))*(.38+.62*Math.sin(q*Math.PI*.63))*fade;
   const pts=[proj(xx-w,0,depth-.09),proj(xx+w*.66,0,depth-.09),proj(xx+w*.31,0,depth+.12),
              proj(xx-w*.56,hh,depth-.11),proj(xx+w*.67,hh*.72,depth-.10),proj(xx+w*.32,hh*.63,depth+.105)];
   faces.push([depth-.01,'#4b92b6',[pts[0],pts[2],pts[5],pts[3]]],[depth,'#235579',[pts[1],pts[2],pts[5],pts[4]]],
     [depth+.01,i%3===0?'#d7f8ff':'#a2dbec',[pts[3],pts[4],pts[5]]]);
  }
  if(p<.65){
   for(let i=0;i<6;i++){
    const g=(i+.42)/7;if(ease<g)continue;
    const q=Math.max(0,Math.min(1,(p-.14*g)/.56)),dep=(i%2?1:-1)*(.27+i*.061);
    const x=z*.31+width*(g*.75+.115*q),h=(.115+.024*(i%3))*Math.sin(Math.PI*q);
    const r=z*(.042+.012*(i%3))*(1-q*.6),spin=i*1.7+q*4.3;
    const A=proj(x+Math.cos(spin)*r,h+.014,dep-.07),B=proj(x-Math.cos(spin)*r,h+.01,dep+.06);
    const C=proj(x+Math.sin(spin)*r*.55,h+r/z*.9,dep),D=proj(x,h-r/z*.23,dep-.015);
    faces.push([dep-.005,'#306788',[A,B,D]],[dep,'#afe1f4',[A,B,C]]);
   }
  }
  for(const [,ink,v] of faces.sort((a,b)=>a[0]-b[0])){ctx.fillStyle=ink;ctx.beginPath();ctx.moveTo(v[0][0],v[0][1]);
   for(let j=1;j<v.length;j++)ctx.lineTo(v[j][0],v[j][1]);ctx.closePath();ctx.fill();}
 }finally{ctx.restore();}
 return true;
}
