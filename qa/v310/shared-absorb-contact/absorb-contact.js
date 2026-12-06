// A quick fracture in the ward, not a new shield or a gameplay reaction.
function afSharedAbsorbContact(u,v,now){
 if(u._af263CueKind!=='absorb')return false;
 const left=u._af263CueUntil-now;if(!(left>0))return false;
 const age=Math.max(0,Math.min(1,1-left/.45)),r=Math.max(8,Math.min(16,v.px*.42));
 const cx=v.x,cy=v.y-v.top*.53,flow=1-(1-age)*(1-age),a=Math.min(1,left/.19);
 // Three folded crystal chips. xyz points are rotated, depth-sorted and projected into the fixed camera.
 const xyz=[[-.70,.74,0],[.62,.19,0],[.42,-.73,0],[-.74,-.38,0],[.06,.02,.61]];
 const facets=[[0,1,4],[1,2,4],[2,3,4],[3,0,4]];
 const cols=['#b5f8ff','#317889','#154252','#64bbce'];
 const chips=[[-.95,-.25,.42],[.87,-.43,.48],[.60,.57,.33]];
 ctx.save();try{
 for(let i=0;i<(LOW_POWER_DEVICE?2:3);i++){
  const [dx,dy,s]=chips[i],sz=r*s*(1-.28*flow),angle=.46+i*.93+flow*(i===1?-1.4:1.7);
  const co=Math.cos(angle),si=Math.sin(angle);
  const view=xyz.map(([x,y,z])=>{
   const d=x*si+z*co,xx=x*co-z*si,yy=y*.9-.26*d;
   return [cx+r*dx*(.92+.54*flow)+xx*sz,cy+r*dy*(.85+.56*flow)-r*flow*.22+yy*sz,d];
  });
  const order=facets.map((f,j)=>[j,f.reduce((s,n)=>s+view[n][2],0)]).sort((a,b)=>a[1]-b[1]);
  ctx.globalAlpha=a*(.96-i*.07);
  for(const [j] of order){
   const [p,q,t]=facets[j].map(n=>view[n]);
   ctx.fillStyle=cols[j];ctx.beginPath();ctx.moveTo(p[0],p[1]);ctx.lineTo(q[0],q[1]);ctx.lineTo(t[0],t[1]);ctx.closePath();ctx.fill();
  }
 }
 }finally{ctx.restore();}
 return true;
}
