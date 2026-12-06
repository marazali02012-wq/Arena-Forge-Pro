// Hero spell only. Cast receipts carry resolved positions, never damage or targeting authority.
const afV310RealHammerHits=new WeakMap(),afV310RealHammerMeshes=new WeakMap();
function afV310RealHammerRecord(ev,e,main,dealt){
 if(!main||e!==main&&!(dealt>0))return;
 let r=afV310RealHammerHits.get(ev);if(!r){r={at:elapsed,main:null,side:[]};afV310RealHammerHits.set(ev,r);}
 const p={x:e.x,lane:e.lane,damaged:dealt>0};
 if(e===main)r.main=p;else if(r.side.length<6)r.side.push(p);
}
function afV310RealHammerMesh(s){
 let ob=afV310RealHammerMeshes.get(s);if(ob)return ob;
 const a=[],b=[];
 function face(dst,p,q,r,k){
  const d=q.map((n,i)=>n-p[i]),e=r.map((n,i)=>n-p[i]),x=[d[1]*e[2]-d[2]*e[1],d[2]*e[0]-d[0]*e[2],d[0]*e[1]-d[1]*e[0]],m=Math.hypot(...x)||1;
  for(const t of [p,q,r])dst.push(...t,...x.map(v=>v/m),k);
 }
 const slab=(cx,cy,cz,w,d,h,lip,paint,angle=0)=>{
  function section(z,k){const W=w*.5-lip*(1-k),D=d*.5-lip*(1-k),c=lip*.86;
   return [[-W+c,-D], [W-c,-D],[W,-D+c],[W,D-c],[W-c,D],[-W+c,D],[-W,D-c],[-W,-D+c]].map(([x,y])=>[cx+x*Math.cos(angle)+z*Math.sin(angle),cy+y,cz+z*Math.cos(angle)-x*Math.sin(angle)]);
  }
  const rows=[section(-h*.5,0),section(-h*.5+lip,1),section(h*.5-lip,1),section(h*.5,0)];
  for(let l=0;l<3;l++)for(let i=0;i<8;i++){
   const j=(i+1)%8,p=rows[l][i],q=rows[l][j],r=rows[l+1][j],t=rows[l+1][i];
   const c=l===1?paint+(i%3===1?.18:0):paint+.25;
   face(a,p,q,r,c);face(a,p,r,t,c);
  }
  for(let j=1;j<7;j++){face(a,rows[0][0],rows[0][j+1],rows[0][j],paint);face(a,rows[3][0],rows[3][j],rows[3][j+1],paint);}
 };
 // Forged head: cold steel shell, bronze chamfered end caps, illuminated seams and a central blue coil.
 slab(0,0,-.12,1.60,.66,.61,.083,5.31,-.14);
 for(const d of [-1,1]){
  slab(d*.74,0,-.12,.229,.75,.66,.043,6.31,-.14);
  slab(d*.81,0,-.12,.135,.58,.51,.027,5.85,-.14);
 }
 slab(0,0,-.11,.45,.73,.68,.053,6.24,-.14);
 slab(0,-.367,-.10,.265,.080,.305,.023,7.25,.33);
 for(const d of [-1,1]){
  slab(d*.49,-.339,-.12,.38,.054,.058,.014,7.1,-.14);
  slab(d*.52,-.351,.045,.27,.034,.032,.009,7.16,-.14);
 }
 // A swept back haft, socket, wrapped bands, and counterweight at the tip.
 const t=.60;
 slab(.38,.026,.66,.25,.25,1.25,.06,5.21,t);
 for(const [x,z,k] of [[.092,.275,6.38],[.21,.488,5.65],[.34,.665,6.12],[.46,.85,5.65],[.59,1.045,6.11],[.68,1.17,6.35]]){
  slab(x,.026,z,k>6?.267:.25,k>6?.272:.24,.102,.024,k,t);
 }
 slab(.725,.026,1.25,.38,.33,.27,.052,5.83,t);
 // One non-radial sweep of lit fissures and angular strike fragments in true XYZ.
 const n=LOW_POWER_DEVICE?8:15;
 for(let i=0;i<n;i++){
  const ang=6.283*i/n,dx=Math.cos(ang),dy=Math.sin(ang),w=.069+((i*5)%7)*.014;
  const d=.49+(i%4)*.179,p=[dx*.21,dy*.16,.015],q=[dx*.51-dy*w,dy*.43+dx*w,.08],r=[dx*d,dy*d*.88,.18+i%3*.064];
  const e=[dx*.48+dy*w*.6,dy*.42-dx*w,.022],t=[q[0],q[1],q[2]+.085];
  face(b,p,q,e,7.10);face(b,e,q,t,7.29);face(b,q,r,t,7.56);face(b,t,r,e,7.16);
  const k=.63+(i%5)*.162,j=[k*dx,k*dy*.81,.235+i%3*.083],m=[j[0]+dx*.052,j[1]+dy*.052,j[2]-.075],o=[j[0]-dy*.042,j[1]+dx*.042,j[2]-.03],u=[j[0]+dy*.052,j[1]-dx*.052,j[2]+.08];
  face(b,j,m,o,6.08);face(b,j,o,u,7.3);face(b,j,u,m,6.51);
 }
 function gpu(xs){const buf=s.gl.createBuffer();s.gl.bindBuffer(s.gl.ARRAY_BUFFER,buf);s.gl.bufferData(s.gl.ARRAY_BUFFER,new Float32Array(xs),s.gl.STATIC_DRAW);return {buf,count:xs.length/7};}
 ob={main:gpu(a),sparks:gpu(b)};afV310RealHammerMeshes.set(s,ob);return ob;
}
function afV310RealHammerRender(f,now,pre){
 const ev=f.ev,rec=afV310RealHammerHits.get(ev);
 if(!ev||ev.sp.id!=='va_bolt'||ev.fizzled)return false;
 const dir=ev.side.team==='ally'?1:-1,p=pre?null:rec?.main;
 let t=pre?ev.target:null;
 if(pre&&(!t||!units.includes(t)||t.team===ev.side.team||t.lane!==ev.lane||!af281CanPickUnit(t)))
  t=af327Pick('strongest',ev.lane,ev.side);
 if(pre&&!t||!pre&&!p)return false;
 const age=pre?0:now-rec.at;
 if(!pre&&(age<0||age>.37||(age>=.14&&!p.damaged&&!rec.side.length)))return false;
 try{
  if(afV310RealSpellSurface===undefined)afV310RealSpellSurface=afV310RealSpellInit();
  const s=afV310RealSpellSurface;if(!s||s.lost())return false;
  const {gl,u,canvas}=s,m=afV310RealHammerMesh(s);
  if(!afV310RealSpellFrame){
   const ratio=LOW_POWER_DEVICE?.60:.90,w=Math.max(1,Math.round(W*ratio)),h=Math.max(1,Math.round(H*ratio));
   if(canvas.width!==w)canvas.width=w;if(canvas.height!==h)canvas.height=h;
   gl.viewport(0,0,w,h);gl.uniform2f(u.Viewport,W,H);gl.clear(gl.COLOR_BUFFER_BIT);afV310RealSpellFrame=true;
  }
  const lane=pre?t.lane:p.lane,wx=pre?t.x:p.x,x=laneX(wx),ground=laneY(lane,x);
  function paint(mesh,X,Y,kx,ky,kz,angle,alpha){
   gl.uniform2f(u.Center,X,Y);gl.uniform3f(u.Scale,kx,ky,kz);
   gl.uniform2f(u.Turn,Math.cos(angle),Math.sin(angle));gl.uniform1f(u.Dir,dir);gl.uniform1f(u.Opacity,alpha);
   s.bind(mesh.buf);gl.drawArrays(gl.TRIANGLES,0,mesh.count);
  }
  try{
   if(pre){
    const q=Math.max(0,Math.min(1,(now-f.t0)/(ev.t1-f.t0))),e=q*q;
    const from=Math.max(45,ground*.34),head=from+(ground-20-from)*e;
    const reach=(LOW_POWER_DEVICE?46:53)*(.69+e*.31);
    paint(m.main,x-dir*(1-e)*44,head,reach,reach*.88,reach*.79,-.37+(1-e)*1.06,.98);
   }else{
    if(age<.14){
     const k=1-.25*age/.14;
     paint(m.main,x,ground-20-8*age/.14,52*k,47*k,41*k,-.37-age*3.4,Math.min(1,(.14-age)/.041));
    }
    const q=age/.37,fade=Math.min(1,(.37-age)/.17);
    if(p.damaged)paint(m.sparks,x,ground+1,28+q*63,21+q*39,28+q*21,.27,fade*.97);
    for(const part of rec.side){
     const X=laneX(part.x),Y=laneY(part.lane,X);
     paint(m.sparks,X,Y,15+q*31,13+q*22,15+q*13,-.22,fade*.73);
    }
   }
  }finally{s.bind(s.windBuffer);}
  return true;
 }catch(_){afV310RealSpellSurface=null;afV310RealSpellFrame=false;return false;}
}
