function stoneContactProbe(M,V,K,cloud,bones,apply,posY,ground){
  return bones.map((bone,i)=>{
    const toe=K.rig[i?'fR':'fL'][1]-8, points=[];
    for(let id=0;id<cloud.length;id++){
      const q=cloud[id];
      if(!(q[1]>toe&&[0,1,2,3].some(j=>q[2+j]===bone&&q[6+j]>=.5)))continue;
      let x=0,y=0;
      for(let j=0;j<4;j++){
        const w=q[6+j]; if(!w)continue;
        const a=apply(M,q[2+j]*6,q[0],q[1]); x+=a[0]*w;y+=a[1]*w;
      }
      if(!Number.isFinite(x)||!Number.isFinite(y)||Math.abs(y-posY(M,q))>1e-4)throw Error('sole skinning mismatch');
      const sx=V[0]*x+V[2]*y+V[4],sy=V[1]*x+V[3]*y+V[5];
      if(!Number.isFinite(sx)||!Number.isFinite(sy))throw Error('invalid sole point');
      points.push([id,sx,sy]);
    }
    if(!points.length)throw Error('no sole points');
    const bottom=Math.max(...points.map(p=>p[2]));
    return {bottom,count:points.length,contact:points.filter(p=>bottom-p[2]<=.75&&Math.abs(p[2]-ground)<=1.5)};
  });
}
module.exports=stoneContactProbe;
