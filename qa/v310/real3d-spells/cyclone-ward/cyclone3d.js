// Fırtına Siperi: generated, beveled storm canopy around the live portal.
const afV310CycloneMeshes=new WeakMap();
function afV310CycloneMesh(s){
 let o=afV310CycloneMeshes.get(s);if(o)return o;
 const vertices=[],low=LOW_POWER_DEVICE,n=low?13:23,sides=low?6:9;
 const tri=(a,b,c,k)=>{
  const d=b.map((x,i)=>x-a[i]),e=c.map((x,i)=>x-a[i]);
  const N=[d[1]*e[2]-d[2]*e[1],d[2]*e[0]-d[0]*e[2],d[0]*e[1]-d[1]*e[0]],m=Math.hypot(...N);
  if(m>1e-8)for(const p of [a,b,c])vertices.push(...p,...N.map(x=>x/m),k);
 };
 const quad=(a,b,c,d,k)=>{tri(a,b,c,k);tri(a,c,d,k);};
 // Two tapered wind walls lift in opposite time phases, with thick edges and open spaces.
 for(let h=0;h<2;h++){
  const path=[];
  for(let i=0;i<=n;i++){
   const t=i/n,a=t*5.07+h*Math.PI,r=.94-.53*t;
   const fade=Math.max(.05,Math.sin(Math.PI*t)**.6),z=-.08+t*1.39+h*.05;
   const p=(x,y)=>[Math.cos(a)*(r+x),Math.sin(a)*(r+x),z+y];
   path.push([p(-.072*fade,-.13*fade),p(.112*fade,-.078*fade),p(.206*fade,.018*fade),
    p(.05*fade,.178*fade),p(-.069*fade,.076*fade),p(-.091*fade,.005*fade)]);
  }
  for(let i=1;i<=n;i++)for(let j=0;j<6;j++){
   const k=(j+1)%6,mat=[-10.08,-10.30,-10.67,-11.42,-10.89,-10.24][j];
   quad(path[i-1][j],path[i][j],path[i][k],path[i-1][k],mat);
  }
  for(const r of [path[0],path[n]])for(let k=1;k<5;k++)tri(r[0],r[k],r[k+1],-10.40);
 }
 // Individual floating bronze vanes catch the light without filling the portal interior.
 for(let i=0;i<sides;i++){
  const a=i*2*Math.PI/sides+.18,p=(r,b,z)=>[r*Math.cos(a+b),r*Math.sin(a+b),z];
  const A=p(.88,-.13,.02),B=p(1.04,-.14,.05),C=p(1.05,.08,.12),D=p(.90,.17,.09),E=p(.98,.012,.23);
  tri(A,B,E,-11.55);tri(B,C,E,-11.18);tri(C,D,E,-11.62);tri(D,A,E,-10.99);quad(A,D,C,B,-10.25);
 }
 const gl=s.gl,buffer=gl.createBuffer();if(!buffer)throw Error('No cyclone mesh buffer');
 gl.bindBuffer(gl.ARRAY_BUFFER,buffer);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(vertices),gl.STATIC_DRAW);
 o={buffer,count:vertices.length/7};afV310CycloneMeshes.set(s,o);return o;
}
function afV310CycloneDraw(g,p,t,left,lane){
 const age=t-p._afxStart;
 if(p._afxId!=='va_cyclone'||!Number.isFinite(age)||age<.22||!(left>0))return false;
 try{
  if(afV310RealSpellSurface===undefined)afV310RealSpellSurface=afV310RealSpellInit();
  const s=afV310RealSpellSurface;
  if(!s||s.lost())return false;
  const {gl,u,canvas}=s,m=afV310CycloneMesh(s);
  if(!afV310RealSpellFrame){
   const ratio=LOW_POWER_DEVICE?.60:.90,w=Math.max(1,Math.round(W*ratio)),h=Math.max(1,Math.round(H*ratio));
   if(canvas.width!==w)canvas.width=w;if(canvas.height!==h)canvas.height=h;
   gl.viewport(0,0,w,h);gl.uniform2f(u.Viewport,W,H);gl.clear(gl.COLOR_BUFFER_BIT);afV310RealSpellFrame=true;
  }
  const fade=Math.min(1,left/.39),ramp=Math.min(1,.45+(age-.22)*5.9),angle=age*1.61+g.cy*.032;
  gl.uniform2f(u.Center,g.cx,g.cy+1.25);
  gl.uniform3f(u.Scale,g.rx*2.33*ramp,g.ry*.56,g.ry*.66);
  gl.uniform1f(u.Dir,g.enemy?-1:1);
  gl.uniform2f(u.Turn,1,0);gl.uniform2f(u.Chain,Math.cos(angle),Math.sin(angle));
  const next=lane<2?afPortalGeom(g.enemy?1:0,lane+1):null;
  // Soft projection limit keeps the neighbouring portal's countdown clear on short screens.
  const top=g.cy-g.ry*1.35+4,bottom=next?Math.min(g.cy+g.ry*.55,next.cy-next.ry*1.35-10):g.cy+g.ry*.55;
  const pixels=canvas.height/H;
  gl.uniform2f(u.CycloneClip,canvas.height-bottom*pixels,canvas.height-top*pixels);
  gl.uniform1f(u.Opacity,fade*(.86+.14*Math.sin(age*5.1)**2));
  try{s.bind(m.buffer);gl.drawArrays(gl.TRIANGLES,0,m.count);}
  finally{s.bind(s.windBuffer);}
  return !s.lost();
 }catch(_){afV310RealSpellSurface=null;afV310RealSpellFrame=false;return false;}
}
