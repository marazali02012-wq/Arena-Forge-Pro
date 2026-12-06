const afM33Kind='af37_arbaletci',afM33Flights=new WeakMap(),afM33Hits=new WeakMap();
function afM33Pose(u,P){
 if(!P||u.hp<=0||u._afBattleGhost||u.stunUntil>elapsed||af285Lite())return null;
 if(P.s===AF285_WIND)return {q:8*Math.min(1,1.22*P.p)};
 if(P.s===AF285_CAST)return {q:8+8*P.p};
 if(P.s===AF285_REC)return {q:P.p<.45?13+5*P.p/.45:18+14*(P.p-.45)/.55};
 return null;
}
function afM33Poly(fill,pts){ctx.fillStyle=fill;ctx.beginPath();pts.forEach(([x,y],i)=>i?ctx.lineTo(x,y):ctx.moveTo(x,y));ctx.closePath();ctx.fill();}
function afM33Draw(f,p){
 const lite=af285Lite(),second=!!f.a;
 if(f.k==='bolt'){
  const v=afM33Flights.get(f);if(!v)return false;
  const dt=elapsed-f.t0,delay=second?.09:0,age=dt-delay;
  if(age<0)return true;
  if(v.u.hp<=0&&v.o==null)return true;
  const a=af285At(f.lane,f.x0),b=af285At(f.lane,f.x1),q=Math.min(1,age/Math.max(.01,f.life-delay));
  if(!v.o){
   const m=af285Muzzle(v.u);
   v.o=Number.isFinite(m.x+m.y)&&Math.hypot(m.x-a.x,m.y-(a.y-a.px*.48))<a.px*1.10?[m.x,m.y]:[a.x,a.y-a.px*.48];
  }
  const x=v.o[0],y=v.o[1],dx=b.x-x,dy=b.y-b.px*.55-y;
  ctx.translate(x+dx*q,y+dy*q-Math.sin(Math.PI*q)*a.px*.08+(second?-a.px*.055:0));
  ctx.rotate(Math.atan2(dy-Math.cos(Math.PI*q)*a.px*.08*Math.PI,dx));
  const s=Math.min(a.px,51)/36,n=lite?13:second?23:19;
  ctx.scale(s,s);
  const g=ctx.createLinearGradient(-n,0,2,0);
  g.addColorStop(0,'rgba(246,137,55,0)');g.addColorStop(.64,second?'rgba(255,141,51,.75)':'rgba(255,200,92,.70)');
  g.addColorStop(1,second?'rgba(255,229,141,.94)':'rgba(255,243,192,.94)');
  afM33Poly(g,[[-n,1],[-6,-1.9],[1,-2.1],[4,0],[.8,2.2],[-n,1.15]]);
  afM33Poly('#794528',[[-10,-.5],[-2,-.85],[2,-.3],[-2,1.05],[-10,.9]]);
  afM33Poly(second?'#fff0b0':'#fffce1',[[-2,-2],[4,-.15],[1,.43],[-2,.28]]);
  afM33Poly(second?'#b36b33':'#8f7554',[[4,-.15],[-2,2.2],[-.5,.34],[1,.43]]);
  return true;
 }
 const h=afM33Hits.get(f);if(!h)return false;
 const a=af285At(f.lane,f.x0),s=Math.min(a.px,49),dir=f.team==='ally'?1:-1,age=(elapsed-f.t0)/Math.min(.32,f.life);
 if(age>=1)return true;
 const x=a.x,y=a.y-s*.52,q=Math.max(0,age),pow=(1-q)*(1-q);
 const halo=ctx.createRadialGradient(x,y,0,x,y,s*(second?.41:.32));
 halo.addColorStop(0,h.hp?(second?'rgba(255,184,96,.96)':'rgba(255,246,208,.98)'):'rgba(255,219,158,.61)');halo.addColorStop(.45,second?'rgba(239,85,43,.56)':'rgba(255,180,74,.48)');halo.addColorStop(1,'rgba(241,132,58,0)');
 ctx.globalAlpha=pow;ctx.fillStyle=halo;ctx.beginPath();ctx.ellipse(x,y,s*.34,s*.23,0,0,Math.PI*2);ctx.fill();
 for(let j=0;j<(lite?3:second?8:5);j++){
  const t=j*2.399+.41,dx=Math.cos(t),dy=Math.sin(t),r=s*(.062+Math.sqrt(q)*(.17+j*.018)),l=s*(.04+(j%3)*.019)*Math.sqrt(1-q),a=x+(dx*r+(second?.1:.02)*s*q)*dir,b=y+dy*r*.67+q*q*s*.08;
  ctx.globalAlpha=(1-q)*.94;
  afM33Poly(second?(j%3===0?'#ffeac2':j%3===1?'#ffa452':'#df6537'):(j%3===0?'#fff7df':j%3===1?'#ffe2a0':'#d9a868'),[[a+dx*l*dir,b+dy*l],[a-dy*l*.34,b+dx*l*.34],[a-dx*l*.51*dir,b-dy*l*.51],[a+dy*l*.27,b-dx*l*.27]]);
 }
 if(h.push>1e-5&&second&&!lite){
  const z=a.y+1,xx=x+dir*q*s*.22;
  const ground=ctx.createRadialGradient(xx,z,0,xx,z,s*.45);
  ground.addColorStop(0,'rgba(254,181,100,.78)');ground.addColorStop(.47,'rgba(196,93,48,.52)');ground.addColorStop(1,'rgba(210,100,52,0)');
  ctx.fillStyle=ground;ctx.globalAlpha=(1-q)*.78;ctx.beginPath();ctx.ellipse(xx,z,s*.48,s*.13,0,0,Math.PI*2);ctx.fill();
  ctx.globalAlpha=(1-q)*.78;
  for(let j=0;j<5;j++){
   const b=(j-2)*.052,dr=(.06+q*(.21+.024*j))*s,xx2=x+dir*dr,zz=z+b*s;
   afM33Poly(j%2?'#e99850':'#ffc981',[[xx2-dir*.05*s,zz],[xx2+dir*.08*s,zz-s*(.025+q*.045)],[xx2+dir*.12*s,zz],[xx2+dir*.035*s,zz+.032*s]]);
  }
 }
 return true;
}
