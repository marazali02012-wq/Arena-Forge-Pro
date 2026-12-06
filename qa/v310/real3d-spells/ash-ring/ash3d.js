// Kül Çemberi visual identity is attached to a native zone, never inferred from colour/kind.
const afV310AshZones=new WeakSet(),afV310AshMeshes=new WeakMap();
let afV310AshCount=0;
function afV310AshMesh(s){
 let m=afV310AshMeshes.get(s);if(m)return m;
 const TAU=2*Math.PI,rock=[],fire=[],chips=[],n=LOW_POWER_DEVICE?15:23;
 function face(out,a,b,c,k){
  const p=b.map((x,i)=>x-a[i]),q=c.map((x,i)=>x-a[i]);
  const v=[p[1]*q[2]-p[2]*q[1],p[2]*q[0]-p[0]*q[2],p[0]*q[1]-p[1]*q[0]],l=Math.hypot(...v)||1;
  for(const t of [a,b,c])out.push(...t,...v.map(x=>x/l),k);
 }
 // Invert the shared camera's ground-plane shear. At r=1 the ellipse aligns with the native zone.
 function pt(a,r,z,k=0){const y=Math.sin(a)*r;return [Math.cos(a)*r-y*(.34/.59*.25)+k,y,z];}
 function noise(i){return .5+.5*Math.sin(i*129.71+Math.cos(i*3.187)*17.91);}
 for(let i=0;i<n;i++){
  const turn=TAU*i/n,half=TAU/n*(.33+.13*noise(i)),h=.17+noise(i*3+17)*.35;
  const width=.070+.045*noise(i+80),rad=.917+.025*noise(i+50);
  // Angular basalt pieces, lipped toward the outer boundary, with irregular crown planes.
  const ring=[pt(turn-half,rad-width,0),pt(turn+half,rad-width,0),pt(turn+half*.88,rad+width*.68,0),pt(turn-half*.83,rad+width*.68,0)];
  const top=[pt(turn-half*.78,rad-width*.64,h*.60),pt(turn+half*.84,rad-width*.59,h*.74),pt(turn+half*.70,rad+width*.25,h*.87),pt(turn-half*.70,rad+width*.36,h)];
  for(let j=0;j<4;j++){
   const k=(j+1)%4,kind=11.04+.19*noise(i*5+j);
   face(rock,ring[j],top[j],ring[k],kind);face(rock,ring[k],top[j],top[k],kind+.045);
  }
  face(rock,top[0],top[1],top[2],11.29);face(rock,top[0],top[2],top[3],11.31);
  // Hot cut seam through the two top facets, not a continuous outline.
  const notch=pt(turn+half*.17,rad,h*.82);
  face(rock,top[0],notch,top[2],11.48);
  face(rock,top[0],pt(turn-half*.19,rad+.028,h*.85),notch,11.55);
  if(i%5===1)continue;
  const height=.52+.72*noise(i*2+63),lean=(noise(i+76)-.47)*.26;
  const a0=turn+half*.03,w=half*(.63+.28*noise(i+12)),rows=LOW_POWER_DEVICE?4:6;
  function tongue(j,k,sway){
   const t=j/rows,span=w*Math.pow(1-t,.68);
   return pt(a0+lean*t*t+k*span,rad-.035+.09*Math.sin(Math.PI*t+sway),.03+height*t,.028*Math.sin(t*9+sway));
  }
  for(let j=0;j<rows;j++)for(let k=0;k<2;k++){
   const a=tongue(j,k-1,.04),b=tongue(j+1,k-1,.04),c=tongue(j+1,k,.34),d=tongue(j,k,.34);
   if(j===rows-1&&k===1){face(fire,a,c,d,12.07);continue;}
   const t=j/rows,kind=12.02+(.82-.58*t)*(k===0?.92:.49);
   face(fire,a,b,c,kind);face(fire,a,c,d,kind+.07);
  }
  if(i%2===0){
   const a=turn+half*.12,p=pt(a,rad-.035,.52+noise(i+19)*.65);
   const sz=.018+noise(i+82)*.026,up=[p[0],p[1],p[2]+sz*4],down=[p[0],p[1],p[2]-sz*2],x=[p[0]+sz,p[1],p[2]],y=[p[0]-sz*.45,p[1]+sz,p[2]],z=[p[0]-sz*.89,p[1]-sz*.56,p[2]];
   face(chips,up,x,y,12.84);face(chips,up,y,z,12.56);face(chips,up,z,x,12.69);
   face(chips,down,y,x,12.66);face(chips,down,z,y,12.38);face(chips,down,x,z,12.44);
  }
 }
 function upload(data){const gl=s.gl,b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(data),gl.STATIC_DRAW);return {b,count:data.length/7};}
 m={rock:upload(rock),fire:upload(fire),chips:upload(chips)};
 afV310AshMeshes.set(s,m);return m;
}
function afV310AshDraw(z,x,y,r,now){
 if(!afV310AshZones.has(z)||now<z.t0||now>=z.until||r<=0||afV310AshCount>=(LOW_POWER_DEVICE?2:4))return false;
 try{
  if(afV310RealSpellSurface===undefined)afV310RealSpellSurface=afV310RealSpellInit();
  const s=afV310RealSpellSurface;if(!s||s.lost())return false;
  const {gl,u,canvas}=s,m=afV310AshMesh(s);
  if(!afV310RealSpellFrame){
   const ratio=LOW_POWER_DEVICE?.60:.90,w=Math.max(1,Math.round(W*ratio)),h=Math.max(1,Math.round(H*ratio));
   if(canvas.width!==w)canvas.width=w;if(canvas.height!==h)canvas.height=h;
   gl.viewport(0,0,w,h);gl.uniform2f(u.Viewport,W,H);gl.clear(gl.COLOR_BUFFER_BIT);afV310RealSpellFrame=true;
  }
  const age=now-z.t0,left=z.until-now,show=Math.min(1,.38+age*11,left/.35);
  const burst=Math.sin(Math.PI*Math.min(1,age/.57))**1.4,pulse=.84+.16*Math.sin(age*8.3);
  const height=Math.min(29,H*.083),boil=Math.min(41,H*.112);
  gl.uniform2f(u.Center,x,y);gl.uniform2f(u.Turn,1,0);gl.uniform1f(u.Dir,1);
  const Y=r*.34/.59;
  function paint(mesh,zscale,alpha){
   gl.uniform3f(u.Scale,r,Y,zscale);gl.uniform1f(u.Opacity,alpha);
   s.bind(mesh.b);gl.drawArrays(gl.TRIANGLES,0,mesh.count);
  }
  try{
   paint(m.rock,13+7*burst,show*.96);
   paint(m.fire,height*(.62+.18*pulse)+boil*.63*burst,show*(.75+.24*burst));
   if(burst>.055||!LOW_POWER_DEVICE)paint(m.chips,18+boil*burst+4*pulse,show*Math.min(1,.41+burst*.7));
  }finally{s.bind(s.windBuffer);}
  afV310AshCount++;
  return true;
 }catch(_){afV310RealSpellSurface=null;afV310RealSpellFrame=false;return false;}
}
