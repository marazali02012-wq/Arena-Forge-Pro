// Kor Yemini: only a live, attributable hero-spell buff can light these embers.
const afV310RealEmberReceipts=new WeakMap(),afV310RealEmberMeshes=new WeakMap();
let afV310RealEmberDraws=0;
function afV310RealEmberMark(unit){afV310RealEmberReceipts.set(unit,{start:elapsed,end:unit._af327BuffUntil});}
function afV310RealEmberClear(unit){afV310RealEmberReceipts.delete(unit);}
function afV310RealEmberMesh(s){
 let mesh=afV310RealEmberMeshes.get(s);if(mesh)return mesh;
 const packed=[];
 function surface(a,b,c,k){
  const d=b.map((q,i)=>q-a[i]),e=c.map((q,i)=>q-a[i]),n=[d[1]*e[2]-d[2]*e[1],d[2]*e[0]-d[0]*e[2],d[0]*e[1]-d[1]*e[0]],m=Math.hypot(...n)||1;
  for(const x of [a,b,c])packed.push(...x,...n.map(q=>q/m),k);
 }
 // The central coal has a blackened outer shell and a hot, asymmetrical folding tip.
 function coal(cx,cy,cz,r,h,seed){
  const sides=LOW_POWER_DEVICE?5:8;
  const rings=[
   [0,-.74,.00,0], [.52,-.40,-.13,.06], [.86,.14,-.08,-.04],
   [.66,.38,.07,.02],[.48,.66,.18,.06],[.31,.91,.41,-.06],[0,1.12,.57,-.03]
  ];
  const points=rings.map(([radius,z,sway,back],j)=>Array.from({length:sides},(_,i)=>{
   const a=(i+.14*j+seed)*Math.PI*2/sides,ir=radius*(.83+.22*Math.sin(i*7.94+seed+j*1.41));
   return [cx+r*(ir*Math.cos(a)+sway),cy+r*(ir*Math.sin(a)+back),cz+h*z];
  }));
  for(let j=0;j<rings.length-1;j++)for(let i=0;i<sides;i++){
   const l=(i+1)%sides,a=points[j][i],b=points[j][l],c=points[j+1][l],d=points[j+1][i];
   const k=j>3?4.45+j*.045:3.10+(j===2?.42:0)+((i+2*j)%4===0?.71:0);
   surface(a,b,c,k);surface(a,c,d,k+.09);
  }
  // Gold light escaping through discrete fissures, not a glowing flat outline.
  for(let i=0;i<sides;i+=2)for(let j=1;j<4;j++){
   if(j===1&&i%3===0)continue;
   const a=points[j][i],b=points[j+1][(i+1)%sides],z=points[j][(i+1)%sides];
   const lift=(p,k)=>[cx+(p[0]-cx)*1.012,cy+(p[1]-cy)*1.012,p[2]+k];
   const d=a.map((q,k)=>q*.925+z[k]*.075);
   surface(lift(a,.004),lift(b,.004),lift(d,.006),4.9);
  }
 }
 coal(-.06,.04,.13,.47,.75,.67);
 coal(-.69,-.28,-.11,.26,.41,1.47);
 coal(.61,.26,.12,.23,.35,2.36);
 if(!LOW_POWER_DEVICE){coal(.79,-.35,.34,.13,.28,.96);coal(-.38,.52,.55,.14,.23,3.36);}
 const {gl}=s,buf=gl.createBuffer();
 gl.bindBuffer(gl.ARRAY_BUFFER,buf);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(packed),gl.STATIC_DRAW);
 mesh={buf,vertices:packed.length/7};
 afV310RealEmberMeshes.set(s,mesh);return mesh;
}
function afV310RealEmberDraw(unit,v,now){
 const r=afV310RealEmberReceipts.get(unit),end=unit._af327BuffUntil;
 if(!r||unit.buffDamage!==1.3||!(unit.buffUntil>now)||end!==r.end||!(end>now)||now-r.start<.43||
    afV310RealEmberDraws>=(LOW_POWER_DEVICE?4:8)||unit._afBattleGhost)return false;
 try{
  if(afV310RealSpellSurface===undefined)afV310RealSpellSurface=afV310RealSpellInit();
  const s=afV310RealSpellSurface;if(!s||s.lost())return false;
  const {canvas,gl,u}=s,mesh=afV310RealEmberMesh(s);
  if(!afV310RealSpellFrame){
   const ratio=LOW_POWER_DEVICE?.60:.90,w=Math.max(1,Math.round(W*ratio)),h=Math.max(1,Math.round(H*ratio));
   if(canvas.width!==w)canvas.width=w;if(canvas.height!==h)canvas.height=h;
   gl.viewport(0,0,w,h);gl.uniform2f(u.Viewport,W,H);gl.clear(gl.COLOR_BUFFER_BIT);afV310RealSpellFrame=true;
  }
  const a=now-r.start,dir=unit.team==='ally'?1:-1;
  const x=v.x+dir*v.px*.55+Math.sin(a*2.45+unit.uid*.23)*v.px*.084,y=v.y-v.top*.14-Math.cos(a*3.55+unit.uid*.57)*2.7;
  const pulse=.91+.13*Math.sin(a*5.45+unit.uid*.36),rot=-.59+Math.sin(a*3.65)*.62;
  const span=Math.max(15,Math.min(27,v.px*.48));
  gl.uniform2f(u.Center,x,y);gl.uniform3f(u.Scale,span*pulse,span*.80,span*(.91+.09*Math.sin(a*3.8)));
  gl.uniform2f(u.Turn,Math.cos(rot),Math.sin(rot));gl.uniform1f(u.Dir,dir);
  gl.uniform1f(u.Opacity,Math.min(1,(a-.41)/.15,(end-now)/.20));
  s.bind(mesh.buf);
  try{gl.drawArrays(gl.TRIANGLES,0,mesh.vertices);}finally{s.bind(s.windBuffer);}
  afV310RealEmberDraws++;
  return true;
 }catch(_){afV310RealSpellSurface=null;afV310RealSpellFrame=false;return false;}
}
