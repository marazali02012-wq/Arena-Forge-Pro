// Can Külleşmesi: real closed fragments orbit the actual soul-burn target; no game state writes.
const afV310SoulMeshes=new WeakMap(),afV310SoulPending=new Set();
let afV310SoulCommitted=false;
function afV310SoulMesh(s){
 let mesh=afV310SoulMeshes.get(s);if(mesh)return mesh;
 const data=[], low=LOW_POWER_DEVICE;
 function tri(a,b,c,k){
  const x=b.map((v,i)=>v-a[i]),y=c.map((v,i)=>v-a[i]);
  const n=[x[1]*y[2]-x[2]*y[1],x[2]*y[0]-x[0]*y[2],x[0]*y[1]-x[1]*y[0]],l=Math.hypot(...n);
  if(!(l>1e-7))throw Error('Soul mesh degenerate');
  for(const p of [a,b,c])data.push(...p,n[0]/l,n[1]/l,n[2]/l,k);
 }
 const M=low?7:12;
 for(let i=0;i<M;i++){
  const a=i*2.39996,z=.22+(i*13%17)*.041,r=.50+(i*19%11)*.023,w=.135+(i%4)*.030,h=.205+(i%5)*.060;
  const shift=Math.sin(i*7.1)*.18;
  // Angular torn shell with thickness, ridged faces and hot exposed inner edge.
  const p=(t,d,Y)=>[(r+d)*Math.cos(a+t),(r+d)*Math.sin(a+t),z+Y];
  const A=p(-w,-.043,-h*.74),B=p(w*.79,-.034,-h*.61),C=p(w+.077,.067,h*.16),
        D=p(w*.24+shift,.065,h),E=p(-w+shift,.038,h*.46),F=p(-w-.095,.012,-h*.09),O=p(shift*.2,.118,h*.05);
  const front=[A,B,C,D,E,F], back=front.map(v=>[v[0]*.82,v[1]*.82,v[2]-.028]);
  const o=p(shift*.2,-.157,h*.04);
  for(let j=0;j<front.length;j++){
   const k=(j+1)%front.length,kind=j===1||j===4?15.57:15.13+i%4*.058;
   tri(front[j],front[k],O,kind);tri(back[k],back[j],o,15.32);
   tri(front[k],front[j],back[j],j%2?15.76:15.25);
   tri(front[k],back[j],back[k],j%2?15.61:15.27);
  }
  // An embedded serrated inner seam is 3D geometry, not a flat outline.
  const U=p(-w*.26,.122,-h*.36),V=p(shift*.2,.123,h*.05),T=p(shift*.69,.096,h*.54);
  const J=p(shift*.20+.044,.129,h*.12),K=p(shift*.20-.031,.106,h*.08);
  tri(U,V,J,15.92);tri(V,T,J,15.85);tri(U,K,V,15.71);tri(V,K,T,15.77);
 }
 for(let i=0;i<(low?11:22);i++){
  const a=i*2.39996+.6,r=.43+(i*37%23)*.021,z=.12+(i*13%29)*.040;
  const x=r*Math.cos(a),y=r*Math.sin(a),s=.022+(i%4)*.008;
  const p=[x,y,z+s*2.2],q=[x-s*.5,y,z-s],A=[x+s,y,z],B=[x,y+s,z+.006],C=[x-s,y,z],D=[x,y-s,z];
  const ring=[A,B,C,D],kind=(i%3===0?16.76:16.11+i%5*.10)+(i+1)*2;
  for(let j=0;j<4;j++){const k=(j+1)%4;tri(p,ring[j],ring[k],kind);tri(q,ring[k],ring[j],kind-.04);}
 }
 const gl=s.gl,b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(data),gl.STATIC_DRAW);
 mesh={b,count:data.length/7};afV310SoulMeshes.set(s,mesh);return mesh;
}
function afV310SoulDraw(unit,v,now){
 const effect=unit._af334SoulBurn,age=now-(effect?.started??NaN);
 if(!(unit.hp>0)||unit.isBarrier||!(now<effect?.until)||!(age>=.44))return false;
 try{
  if(afV310RealSpellSurface===undefined)afV310RealSpellSurface=afV310RealSpellInit();
  const s=afV310RealSpellSurface;if(!s||s.lost())return false;
  const {gl,u,canvas}=s,m=afV310SoulMesh(s);
  if(!afV310RealSpellFrame){
   const ratio=LOW_POWER_DEVICE?.60:.90,w=Math.max(1,Math.round(W*ratio)),h=Math.max(1,Math.round(H*ratio));
   if(canvas.width!==w)canvas.width=w;if(canvas.height!==h)canvas.height=h;
   gl.viewport(0,0,w,h);gl.uniform2f(u.Viewport,W,H);gl.clear(gl.COLOR_BUFFER_BIT);afV310RealSpellFrame=true;
  }
  const t=age-.44,side=effect.team==='ally'?1:-1,px=Math.max(29,Math.min(66,v.px));
  const roar=Math.exp(-1.87*t)*Math.sin(Math.min(Math.PI*.5,t*12));
  gl.uniform2f(u.Center,v.x,v.y+1);
  gl.uniform3f(u.Scale,px*(.76+.37*roar),px*.65,px*(.99+.27*roar));
  gl.uniform2f(u.Turn,1,0);gl.uniform1f(u.Dir,side);
  gl.uniform1f(u.Opacity,Math.min(1,t/.08+.48,(effect.until-now)/.31));
  gl.uniform2f(u.Soul,t,(Number(unit.uid)||0)%137*.73);
  s.bind(m.b);
  try{gl.drawArrays(gl.TRIANGLES,0,m.count);}finally{s.bind(s.windBuffer);}
  return !s.lost();
 }catch(_){afV310RealSpellSurface=null;afV310RealSpellFrame=false;return false;}
}
function afV310SoulLayers(){
 if(!playing||!af327S)return;
 const max=LOW_POWER_DEVICE?3:6;
 for(const u of units){
  if(afV310SoulPending.size>=max)break;
  if(u?._vis&&u._af334SoulBurn&&afV310SoulDraw(u,u._vis,elapsed))afV310SoulPending.add(u);
 }
}
