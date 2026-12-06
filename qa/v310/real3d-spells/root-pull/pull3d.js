// Keep exact before/after coordinates from the live AF334 position change.
const afV310PullReceipts=new WeakMap(),afV310PullMeshes=new WeakMap();
let afV310PullCount=0;
function afV310PullRecord(ev,u,from){
 if(ev.sp.id!=='te_roots'||!Number.isFinite(from)||from===u.x)return;
 let r=afV310PullReceipts.get(ev);
 if(!r){r={born:elapsed,paths:[]};afV310PullReceipts.set(ev,r);}
 r.paths.push({lane:u.lane,from,to:u.x});
}
function afV310PullMesh(s){
 let m=afV310PullMeshes.get(s);if(m)return m;
 const a=[],low=LOW_POWER_DEVICE,N=low?6:10,F=low?4:6;
 function tri(p,q,r,k){
  const u=q.map((v,i)=>v-p[i]),v=r.map((w,i)=>w-p[i]);
  const n=[u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]],l=Math.hypot(...n);
  if(l>1e-8)for(const x of [p,q,r])a.push(...x,...n.map(n=>n/l),k);
 }
 function tube(rows,k){
  const r=rows.map(([x,y,z,w],i)=>Array.from({length:F},(_,j)=>{
   const a=(j+.25*i)*Math.PI*2/F;
   return [x,y+Math.cos(a)*w,z+Math.sin(a)*w*.92];
  }));
  for(let i=1;i<r.length;i++)for(let j=0;j<F;j++){
   const u=r[i-1],v=r[i],k1=(j+1)%F,c=j%3===0?k-.49:k;
   tri(u[j],v[j],v[k1],c);tri(u[j],v[k1],u[k1],c);
  }
 }
 for(const sign of [-1,1]){
  const main=Array.from({length:N+1},(_,i)=>{
   const t=i/N,q=Math.sin(Math.PI*t);
   return [t-.5,sign*.26*q+.11*Math.sin(t*11.8+sign)*q,(.24+.19*Math.sin(t*10.8-sign))*q,.055+.09*q];
  });
  tube(main,-20.16);
  for(let i=0;i<(low?2:3);i++){
   const [x,y,z]=main[Math.round(N*(.23+i*.20))];
   tube([[x,y,z,.075],[x+.046,y+sign*.32,z+.08,.065],[x+.084,y+sign*.54,z+.28,.043],
    [x+.115,y+sign*.48,z+.49,.018]],-20.58);
  }
 }
 const [x,y,z]=[.476,0,.33],p=[x,y,z+.27],q=[x,y,z-.2];
 const b=[[x+.023,y+.19,z],[x-.053,y,z+.04],[x+.023,y-.19,z],[x+.032,y,z-.05]];
 for(let i=0;i<4;i++){tri(p,b[i],b[(i+1)%4],-21.61);tri(q,b[(i+1)%4],b[i],-21.23);}
 const gl=s.gl,buffer=gl.createBuffer();if(!buffer)throw Error('No pull buffer');
 gl.bindBuffer(gl.ARRAY_BUFFER,buffer);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(a),gl.STATIC_DRAW);
 m={buffer,count:a.length/7};afV310PullMeshes.set(s,m);return m;
}
function afV310PullDraw(ev,t){
 const r=afV310PullReceipts.get(ev);
 if(!r)return;
 const age=t-r.born;
 if(age<.11||age>=.78)return;
 try{
  if(afV310RealSpellSurface===undefined)afV310RealSpellSurface=afV310RealSpellInit();
  const s=afV310RealSpellSurface;if(!s||s.lost())return;
  const {gl,u,canvas}=s,m=afV310PullMesh(s);
  if(!afV310RealSpellFrame){
   const ratio=LOW_POWER_DEVICE?.60:.90,w=Math.max(1,Math.round(W*ratio)),h=Math.max(1,Math.round(H*ratio));
   if(canvas.width!==w)canvas.width=w;if(canvas.height!==h)canvas.height=h;
   gl.viewport(0,0,w,h);gl.uniform2f(u.Viewport,W,H);gl.clear(gl.COLOR_BUFFER_BIT);afV310RealSpellFrame=true;
  }
  const cut=LOW_POWER_DEVICE?4:7,q=(age-.11)/.67,fade=Math.min(1,.42+q*6,(1-q)*3.8);
  const shrink=q*q*.88;
  for(const p of r.paths){
   if(afV310PullCount>=cut)break;
   const x0=laneX(p.from+(p.to-p.from)*shrink),x1=laneX(p.to),dx=x1-x0;
   if(Math.abs(dx)<3.2)continue;
   const y0=laneY(p.lane,x0)-4,y1=laneY(p.lane,x1)-4;
   gl.uniform2f(u.Center,(x0+x1)*.5,(y0+y1)*.5);
   gl.uniform1f(u.Dir,1);gl.uniform2f(u.Turn,1,0);
   gl.uniform3f(u.Scale,Math.abs(dx),Math.min(31,20+Math.abs(dx)*.14),27);
   gl.uniform3f(u.PullArc,dx,y1-y0,q);
   gl.uniform1f(u.Opacity,fade);
   try{s.bind(m.buffer);gl.drawArrays(gl.TRIANGLES,0,m.count);}
   finally{s.bind(s.windBuffer);}
   if(s.lost())return;
   afV310PullCount++;
  }
 }catch(_){afV310RealSpellSurface=null;afV310RealSpellFrame=false;}
}
