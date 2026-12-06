const afM35Kind='af37_savas_muhendisi',afM35Flights=new WeakMap(),afM35Blast=new WeakMap();
function afM35Pose(u,P){
 if(!P||u.hp<=0||u._afBattleGhost||u.stunUntil>elapsed||af285Lite())return null;
 if(P.s===AF285_WIND)return {q:28*P.p};
 if(P.s===AF285_CAST)return {q:28+20*P.p};
 if(P.s===AF285_REC)return {q:48+49*P.p};
 return null;
}
function afM35Poly(color,ps){
 ctx.fillStyle=color;ctx.beginPath();ps.forEach(([x,y],i)=>i?ctx.lineTo(x,y):ctx.moveTo(x,y));ctx.closePath();ctx.fill();
}
function afM35Flight(f,p){
 const v=afM35Flights.get(f);if(!v)return false;
 const a=af285At(f.lane,f.x0),b=af285At(f.lane,f.x1),s=Math.min(48,a.px),dt=Math.max(0,Math.min(1,p));
 if(!v.o){
  const st=v.u._af321,w=st?.K?.rig?.w?.[0];
  const m=w?.c&&st?.M&&st?.V&&AF321.bonePoint(st.K,st.M,AF321.BONES.WP[1],w.c[0],w.c[1],st.V),d=f.team==='ally'?1:-1;
  v.o=m?.every?.(Number.isFinite)&&Math.hypot(m[0]-a.x,m[1]-a.y)<a.px*1.2?m:[a.x+d*s*.19,a.y-s*.54];
 }
 const [x,y]=v.o,dx=b.x-x,dy=b.y-y;
 const proj=q=>[x+dx*q,y+dy*q-Math.sin(Math.PI*q)*s*.49];
 const n=af285Lite()?3:6;
 for(let j=n;j>0;j--){
  const k=dt-j*.064;if(k<0)continue;
  const [a,b]=proj(k),r=s*(.031+j*.014);
  ctx.globalAlpha=.70*(1-j/(n+1));ctx.fillStyle=j>2?'#a66b48':'#f6b66b';
  ctx.beginPath();ctx.ellipse(a,b,r*1.25,r*.76,0,0,Math.PI*2);ctx.fill();
 }
 const [a1,b1]=proj(dt),r=s*.10;
 const g=ctx.createRadialGradient(a1-r*.35,b1-r*.45,0,a1,b1,r*1.2);
 g.addColorStop(0,'#fff2ae');g.addColorStop(.48,'#f48a43');g.addColorStop(1,'#573d35');
 ctx.globalAlpha=.92;ctx.fillStyle=g;ctx.beginPath();ctx.ellipse(a1,b1,r*1.25,r*.84,0,0,Math.PI*2);ctx.fill();
 return true;
}
function afM35Draw(f,p){
 if(f.k==='ability_bolt')return afM35Flight(f,p);
 const o=afM35Blast.get(f);if(!o)return false;
 const m=af285At(f.lane,f.x0),a=af285At(f.lane,Math.max(0,f.x0-.078)),b=af285At(f.lane,Math.min(1,f.x0+.078)),s=Math.min(48,m.px);
 const rad=(b.x-a.x)*.5,k=Math.min(1,p*3.1),lo=af285Lite(),x=m.x,y=m.y;
 const shock=ctx.createRadialGradient(x,y,0,x,y,Math.max(3,rad));
 shock.addColorStop(0,'rgba(255,223,131,.79)');shock.addColorStop(.42,'rgba(244,121,55,.57)');shock.addColorStop(.79,'rgba(184,83,47,.42)');shock.addColorStop(1,'rgba(133,73,50,0)');
 ctx.globalAlpha=(1-p)*(o.count?.92:.69);ctx.fillStyle=shock;
 ctx.beginPath();ctx.ellipse(x,y,Math.max(3,rad*(.29+.71*k)),s*(.11+.045*k),0,0,Math.PI*2);ctx.fill();
 const rise=Math.sin(Math.PI*Math.min(1,p*1.67)),spread=Math.min(1,p*3.0);
 for(let j=0;j<(lo?3:6);j++){
  const v=(j-(lo?1:2.5))/(lo?1.3:2.8),depth=j%2?1:-1;
  const xx=x+v*rad*(.23+.60*spread),yy=y+depth*s*.055,rr=s*(.085+.032*(j%3)),hh=s*(.12+.25*rise)*(1-Math.abs(v)*.39);
  const core=[xx+v*s*.07,yy-hh],near=[xx+rr*.24,yy+rr*.26],left=[xx-rr,yy-rr*.07],right=[xx+rr,yy-rr*.17];
  ctx.globalAlpha=rise*(1-p)*.94*(o.count?1:.78);
  afM35Poly('#f68c42',[left,core,near]);
  afM35Poly('#ffd585',[core,right,near]);
  afM35Poly('#b75432',[left,near,right,[xx,yy+s*.055]]);
 }
  const smoke=['rgba(91,55,49,.60)','rgba(153,81,56,.61)','rgba(247,143,69,.61)'];
 for(let j=0;j<(lo?4:8);j++){
  const j3=j%3,n=(j-(lo?1.5:3.5))/(lo?2:4),X=x+n*rad*(.22+.72*k),Y=y-s*(.037+p*(.23+j3*.077)),rx=s*(.080+p*.147);
  ctx.globalAlpha=(1-p)*(.91-Math.abs(n)*.19);
  ctx.fillStyle=smoke[j3];ctx.beginPath();ctx.ellipse(X,Y,rx,rx*.72,0,0,Math.PI*2);ctx.fill();
 }
 for(let j=0;j<(lo?5:10);j++){
  const t=j*2.399,xc=Math.cos(t),zs=Math.sin(t),r=s*(.069+p*.35),x1=x+xc*r,y1=y+zs*r*.29-s*(Math.sin(Math.PI*p)*(.15+.028*(j%5)));
  const k=s*(1-p)*(.036+.013*(j%4));
  ctx.globalAlpha=(1-p)*.97;
  afM35Poly(j%2?'#ffdd87':'#e87b53',[[x1+xc*k,y1+zs*k],[x1-zs*k*.5,y1+xc*k*.5],[x1-xc*k*.57,y1-zs*k*.57],[x1+zs*k*.48,y1-xc*k*.48]]);
 }
 return true;
}
