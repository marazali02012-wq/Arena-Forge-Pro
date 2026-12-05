 // M01 blade contact: actual moving XYZ solids, baked contact remains the low-cost fallback.
 const af310M01NormalSolids=[
   // vx, vy, vz, length, height, depth, tilt, spin
   [.18,-.16,.05,.38,.095,.13,-.52, 2.8],
   [.25, .01,.23,.31,.074,.09, -.66, 3.7],
   [.32, .19,.15,.21,.058,.10, -.84, 4.2],
   [.41,-.27,.29,.115,.047,.073,-.32, 5.1],
   [.51,.091,.34,.121,.052,.091, -.58,-4.2]
 ];
 const af310M01NormalBox=[[-1,-1,-1],[1,-1,-1],[1,1,-1],[-1,1,-1],[-1,-1,1],[1,-1,1],[1,1,1],[-1,1,1]];
 const af310M01NormalFaces=[
   [0,3,2,1], [4,5,6,7], [0,1,5,4], [1,2,6,5], [2,3,7,6], [3,0,4,7]
 ];
 const af310M01NormalSteel=['#688ca4','#d9eff3','#929c9c','#9ed2dc','#42657b','#c0e4ed'];
 const af310M01NormalCopper=['#37778a','#c9f5fe','#539cab','#70c5d4','#2c5262','#a2edfa'];
 function af310M01NormalDrawVolume(e,age,x,y){
   if(scale()<.38||!Number.isFinite(age)||age<0)return false;
   const q=Math.min(1,age),reach=.42*(1-Math.pow(1-q,2)),turn=.43+q*1.46;
   const a=.86*(q<.40?1:1-(q-.40)/.60);
   const faces=[];
   for(let j=0;j<af310M01NormalSolids.length;j++){
     const [dx,dy,dz,w,h,d,tilt,spin]=af310M01NormalSolids[j];
     const az=tilt+Math.sin(q*2.45)*.218, ay=turn+q*spin+j*.26;
     const cz=Math.cos(az),sz=Math.sin(az),cy=Math.cos(ay),sy=Math.sin(ay);
     const cx=(-.11+dx*.46)+reach*(.59+dx), vy=dy*(.70+reach*1.5),vz=dz+reach*.23;
     const P=af310M01NormalBox.map(([u,v,z])=>{
       const taper=u<0?.86:.12;
       const xx=u*w, yy=v*h*taper, zz=z*d*taper;
       const tx=xx*cz-yy*sz, ty=xx*sz+yy*cz;
       const Z=-tx*sy+zz*cy+vz,X=tx*cy+zz*sy+cx,Y=ty+vy+Z*.12;
       const k=2.3/(2.3-Z);
       return [X*k,Y*k,Z];
     });
     for(let fi=0;fi<af310M01NormalFaces.length;fi++){
       const f=af310M01NormalFaces[fi], p0=P[f[0]],p1=P[f[1]],p2=P[f[2]];
       const cross=(p1[0]-p0[0])*(p2[1]-p0[1])-(p1[1]-p0[1])*(p2[0]-p0[0]);
       if(cross<=0)continue;
       faces.push({f,P,shade:(j===1||j===4?af310M01NormalCopper:af310M01NormalSteel)[fi],z:(p0[2]+p1[2]+p2[2]+P[f[3]][2])*.25});
     }
   }
   faces.sort((l,r)=>l.z-r.z);
   const px=Math.min(46,e.size*1.10);
   ctx.save();
   try{
     ctx.translate(x,y);
     if(e.flip)ctx.scale(-1,1);
     ctx.globalAlpha*=a;
     ctx.globalCompositeOperation='source-over';
     for(const {f,P,shade} of faces){
       ctx.beginPath();ctx.moveTo(P[f[0]][0]*px,P[f[0]][1]*px);
       for(let i=1;i<4;i++)ctx.lineTo(P[f[i]][0]*px,P[f[i]][1]*px);
       ctx.closePath();ctx.fillStyle=shade;ctx.fill();
     }
   }finally{ctx.restore();}
   return faces.length>0;
 }
