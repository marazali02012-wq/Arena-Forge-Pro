// Live stuns are distinct from an obvious ice shell and from the hammer's authored stars.
function afV310StunSpark(u,v,now){
 const left=(u.stunUntil||0)-now;
 if(!(left>0))return;
 const iced=(u.frozenUntil||0)>now;
 if(iced&&!(gameMode==='boss'&&u._afprRaidVfxFreeze))return;
 if(u._af285Dizzy>now&&typeof AF285_CUE.dizzy==='function')return;
 const n=LOW_POWER_DEVICE?2:3,top=v.y-v.top,rad=Math.max(3.5,Math.min(6,v.px*.16));
 const x=v.x+(u.team==='ally'?-1:1)*Math.max(10,Math.min(17,v.px*.52));
 const y=top+Math.max(4,Math.min(9,v.top*.17));
 const scale=Math.max(2.7,Math.min(4.5,v.px*.11));
 const cols=['#fcdf85','#bf843e','#fff2b9'];
 ctx.save();try{
  for(let i=0;i<n;i++){
   const angle=now*5+i*2*Math.PI/n,depth=Math.sin(angle),sz=scale*(1+depth*.15),cx=x+Math.cos(angle)*rad,cy=y+depth*3;
   const p=[[cx,cy-sz],[cx+sz*.84,cy],[cx,cy+sz*.92],[cx-sz*.76,cy],[cx+.60*depth,cy+.24]];
   const fs=[[0,1,4],[1,2,3,4],[3,0,4]];
   ctx.globalAlpha=(.79+depth*.09)*Math.min(1,left/.15);
   for(let j=0;j<fs.length;j++){
    ctx.fillStyle=cols[j];ctx.beginPath();
    for(let k=0;k<fs[j].length;k++){const q=p[fs[j][k]];if(k)ctx.lineTo(q[0],q[1]);else ctx.moveTo(q[0],q[1]);}
    ctx.closePath();ctx.fill();
   }
  }
 }finally{ctx.restore();}
}
