// The bloom is keyed to HP actually received, not to the targeting list or haste.
const afV310VerdantReceipts=new WeakMap(),afV310VerdantMeshes=new WeakMap();
let afV310VerdantCount=0;
function afV310VerdantRecord(ev,u,h){
 if(h>0&&Number.isFinite(h)&&u.hp>0)afV310VerdantReceipts.set(u,{side:ev.side,born:elapsed,ratio:h/u.maxHp});
}
function afV310VerdantMesh(s){
 let m=afV310VerdantMeshes.get(s);if(m)return m;
 const vertices=[],low=LOW_POWER_DEVICE,leaves=low?5:8,segments=low?4:7;
 function tri(a,b,c,k){
  const d=b.map((x,i)=>x-a[i]),e=c.map((x,i)=>x-a[i]);
  const n=[d[1]*e[2]-d[2]*e[1],d[2]*e[0]-d[0]*e[2],d[0]*e[1]-d[1]*e[0]],l=Math.hypot(...n);
  if(l>1e-7)for(const p of [a,b,c])vertices.push(...p,...n.map(x=>x/l),k);
 }
 function quad(a,b,c,d,k){tri(a,b,c,k);tri(a,c,d,k);}
 for(let i=0;i<leaves;i++){
  const a=i*2*Math.PI/leaves,rows=[];
  const r=Math.sin(i*5.71),h=i%2?.89:.59;
  for(let j=0;j<=segments;j++){
   const t=j/segments,w=.014+.212*Math.sin(t*Math.PI)**.8,radius=.29+.76*t-.18*t*t,turn=a+.45*t;
   const z=.08+h*(t*t*.87+t*.13)+r*.11*t;
   const p=(x,y,d)=>[Math.cos(turn)*(radius+x)-Math.sin(turn)*y,Math.sin(turn)*(radius+x)+Math.cos(turn)*y,z+d];
   rows.push([p(0,-w,-w*.25),p(.06,0,.09*Math.sin(t*Math.PI)),p(0,w,-w*.27),
    p(-.025,0,-.052),p(.065,-.014,.105*Math.sin(t*Math.PI)+.012),p(.065,.014,.105*Math.sin(t*Math.PI)+.012)]);
  }
  for(let j=1;j<rows.length;j++){
   const p=rows[j-1],q=rows[j],h=j/segments;
   quad(p[0],q[0],q[1],p[1],-12.12-.25*h);
   quad(p[1],q[1],q[2],p[2],-12.52-.19*h);
   quad(p[2],q[2],q[3],p[3],-12.21);
   quad(p[3],q[3],q[0],p[0],-12.11);
   quad(p[4],q[4],q[5],p[5],-13.28);
  }
  for(const row of [rows[0],rows.at(-1)]){tri(row[0],row[1],row[3],-12.31);tri(row[1],row[2],row[3],-12.65);}
 }
 // Raised seeds in the openings between the folded leaves, rather than a full screen ring.
 for(let i=0;i<(low?5:9);i++){
  const a=i*2.39996,x=Math.cos(a)*(.77+.08*(i%3)),y=Math.sin(a)*.74,z=.28+.15*(i%5),r=.035+.013*(i%3);
  const v=[[x+r,y,z],[x,y+r,z],[x-r,y,z],[x,y-r,z]],p=[x,y,z+r*2.4],q=[x,y,z-r*1.3];
  for(let j=0;j<4;j++){tri(p,v[j],v[(j+1)%4],-13.61);tri(q,v[(j+1)%4],v[j],-12.82);}
 }
 const gl=s.gl,buffer=gl.createBuffer();if(!buffer)throw Error('No verdant mesh');
 gl.bindBuffer(gl.ARRAY_BUFFER,buffer);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(vertices),gl.STATIC_DRAW);
 m={buffer,count:vertices.length/7};afV310VerdantMeshes.set(s,m);return m;
}
function afV310VerdantDraw(u0,v,t){
 const r=afV310VerdantReceipts.get(u0);if(!r)return false;
 const age=t-r.born;
 if(u0.hp<=0||age<0||age>=1.00||(r.side!==af327S&&r.side!==af327E)){
  afV310VerdantReceipts.delete(u0);return false;
 }
 if(age<.13||afV310VerdantCount>=(LOW_POWER_DEVICE?3:6))return false;
 try{
  if(afV310RealSpellSurface===undefined)afV310RealSpellSurface=afV310RealSpellInit();
  const s=afV310RealSpellSurface;if(!s||s.lost())return false;
  const {gl,u,canvas}=s,m=afV310VerdantMesh(s);
  if(!afV310RealSpellFrame){
   const ratio=LOW_POWER_DEVICE?.60:.90,w=Math.max(1,Math.round(W*ratio)),h=Math.max(1,Math.round(H*ratio));
   if(canvas.width!==w)canvas.width=w;if(canvas.height!==h)canvas.height=h;
   gl.viewport(0,0,w,h);gl.uniform2f(u.Viewport,W,H);gl.clear(gl.COLOR_BUFFER_BIT);afV310RealSpellFrame=true;
  }
  const q=(age-.13)/.87,bloom=1-Math.pow(1-Math.min(1,q*2.8),2.15),angle=age*2.1+u0.x*6;
  const size=Math.max(17,Math.min(46,v.px*.61)),height=Math.max(18,Math.min(57,v.top*.85));
  const intensity=.82+Math.min(1,r.ratio/.3)*.18;
  gl.uniform2f(u.Center,v.x,v.y+1);
  gl.uniform1f(u.Dir,u0.team==='ally'?1:-1);
  gl.uniform2f(u.Turn,1,0);gl.uniform2f(u.Chain,Math.cos(angle),Math.sin(angle));
  gl.uniform3f(u.Scale,size*(.63+.49*bloom),size*.56,height*(.48+.57*bloom));
  gl.uniform1f(u.Opacity,Math.min(1,.28+q*6,Math.pow(1-q,.72)*2.2)*intensity);
  try{s.bind(m.buffer);gl.drawArrays(gl.TRIANGLES,0,m.count);}
  finally{s.bind(s.windBuffer);}
  if(s.lost())return false;
  afV310VerdantCount++;return true;
 }catch(_){afV310RealSpellSurface=null;afV310RealSpellFrame=false;return false;}
}
