 // M09 metal impact: short perspective-projected bevels, not a generic white trail.
 const afM09FacetTets=[[0,2,1],[0,3,2],[0,4,3],[0,1,4],[5,1,2],[5,2,3],[5,3,4],[5,4,1]];
 const afM09MetalColors=[['#7f9fb0','#b7ced5','#e6ecdf','#71969e'],['#956c52','#d1a272','#f6d39a','#b0805d']];
 const afM09MetalShape=[[-.19,.07,.05,-.43,.57,.09,.12,0],[-.13,.03,.16,-.9,.49,.07,.07,0],
                         [.01,.01,.22,.22,.34,.062,.09,1],[.11,-.01,.08,-.28,.25,.047,.04,1],
                         [.17,.06,.12,-.47,.13,.044,.036,0],[.22,.07,-.12,.08,.13,.037,.03,1]];
 function afM09DrawLive(e,q,x,y){
   if(!(q>=0&&q<1)||scale()<.48||!Number.isFinite(x+y))return false;
   if(q>=.94)return true;
   const u=e.size*.94,out=[],invariant=Math.sin(Math.PI*Math.min(1,q+.16));
   for(let j=0;j<afM09MetalShape.length;j++){
     const [ox,oy,oz,az,len,w,d,c]=afM09MetalShape[j],a=az+q*(j%2?.52:-.27),b=.60+q*(j%2?1.4:-.94)+j*.16;
     const ax=Math.cos(a),ay=Math.sin(a),bx=Math.cos(b),by=Math.sin(b);
     const vx=ox+q*(.32+.026*j),vy=oy+q*(-.17+.05*j)+q*q*.22,vz=oz+q*(j%2?.22:-.16);
     const l=(len*(.68+.32*invariant))*(1-q*.34),thick=1-q*.52;
     const raw=[[0,0,0],[l*.41,w*thick,0],[l*.41,0,d*thick],[l*.41,-w*thick,0],[l*.41,0,-d*thick],[l,0,0]];
     const p=raw.map(([s,t,h])=>{
       const rx=s*bx+h*by,rz=-s*by+h*bx+vz,xx=rx*ax-t*ay+vx,yy=rx*ay+t*ax+vy+rz*.11,k=2.0/(2.0-rz);
       return [xx*k,yy*k,rz];
     });
     for(let i=0;i<afM09FacetTets.length;i++){
       const [A,B,C]=afM09FacetTets[i].map(k=>p[k]),m=(B[0]-A[0])*(C[1]-A[1])-(B[1]-A[1])*(C[0]-A[0]);
       if(m<=0)continue;
       out.push([A,B,C,afM09MetalColors[c][(i+j)%4],A[2]+B[2]+C[2]]);
     }
   }
   if(!out.length)return false;
   out.sort((a,b)=>a[4]-b[4]);ctx.save();
   try{
     ctx.translate(x,y);if(e.flip)ctx.scale(-1,1);
     ctx.globalAlpha*=Math.min(1,(1-q)*2.1)*e.alpha;ctx.globalCompositeOperation='source-over';
     for(const [a,b,c,col] of out){ctx.fillStyle=col;ctx.beginPath();ctx.moveTo(a[0]*u,a[1]*u);ctx.lineTo(b[0]*u,b[1]*u);ctx.lineTo(c[0]*u,c[1]*u);ctx.closePath();ctx.fill();}
   }finally{ctx.restore();}
   return true;
 }
