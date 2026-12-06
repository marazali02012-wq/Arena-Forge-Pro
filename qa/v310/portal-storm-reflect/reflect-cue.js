// Visual receipt for real Fırtına Siperi retaliation. Never creates damage.
const afDivineEchoes=[];
let afDivineEchoOwner=null;
function afDivineEchoSync(){
 if(afDivineEchoOwner!==af327S){afDivineEchoOwner=af327S;afDivineEchoes.length=0;}
}
function afDivineEcho(u,side,lane){
 afDivineEchoSync();
 if(afDivineEchoes.length>=(LOW_POWER_DEVICE?6:10))afDivineEchoes.shift();
 afDivineEchoes.push({team:side.team,lane,x:u.x,t:elapsed});
}
function afDrawDivineEchoes(now){
 afDivineEchoSync();
 if(!afDivineEchoes.length)return;
 for(let i=afDivineEchoes.length-1;i>=0;i--){
  const e=afDivineEchoes[i],age=now-e.t,life=.31;
  if(age<0||age>=life){afDivineEchoes.splice(i,1);continue;}
  const side=e.team==='ally'?0:1,start=afPortalGeom(side,e.lane);
  const dx=laneX(e.x),dy=laneY(e.lane,dx)-Math.max(8,Math.min(16,H*.034));
  const travel=Math.min(1,age/.17),remain=Math.min(1,(life-age)/.14);
  const dir=side===0?1:-1,sx=start.cx+dir*Math.min(9,start.rx*.28),sy=dy+3;
  const d=Math.max(0,Math.min(1,age/.31)),width=Math.max(3,Math.min(7,H*.016));
  ctx.save();try{
   // A folded amber vane returns to the attacker, with short separated afterimages.
   // xyz points are rotated around its flight axis then projected to the arena camera.
   const points=[[1.18,0,0],[-.22,-.79,0],[-.68,-.38,0],[-.68,.38,0],[-.22,.79,0],[-.08,0,.71]];
   const facets=[[0,1,5],[1,2,5],[2,3,5],[3,4,5],[4,0,5]];
   const cols=['#fff1be','#f5d58c','#a9632f','#a9632f','#e0b55d'];
   for(let q=(LOW_POWER_DEVICE?1:2);q>=0;q--){
    const pos=Math.max(0,travel-q*.19);
    if(q&&pos<=.02)continue;
    if(travel===1&&d>.79&&q)continue;
    const k=width*(q===0?1.27:.66-q*.10);
    const px=sx+(dx-sx)*pos,py=sy+(dy-sy)*pos-18*Math.sin(Math.PI*pos);
    const twist=.35+travel*2.25+q*.18,co=Math.cos(twist),si=Math.sin(twist);
    const view=points.map(([x,y,z])=>{
     const v=y*co-z*si,depth=y*si+z*co;
     return [px+dir*k*(x-.18*depth),py+k*(v-.22*depth),depth];
    });
    const order=facets.map((f,j)=>[j,f.reduce((a,n)=>a+view[n][2],0)]).sort((a,b)=>a[1]-b[1]);
    ctx.globalAlpha=remain*(q===0?1:q===1?.60:.37)*Math.min(1,.42+age*19);
    for(const [j] of order){
     const [a,b,c]=facets[j].map(n=>view[n]);
     ctx.fillStyle=cols[j];ctx.beginPath();ctx.moveTo(a[0],a[1]);ctx.lineTo(b[0],b[1]);ctx.lineTo(c[0],c[1]);ctx.closePath();ctx.fill();
    }
   }
   if(travel===1){
    const k=width*(.84+(d-.52)*1.15);
    ctx.globalAlpha=remain*.82;ctx.fillStyle='#f5d58c';
    ctx.beginPath();ctx.moveTo(dx,dy-k);ctx.lineTo(dx+k*.72,dy);ctx.lineTo(dx,dy+k*.50);
    ctx.lineTo(dx-k*.72,dy);ctx.closePath();ctx.fill();
   }
  }finally{ctx.restore();}
 }
}
