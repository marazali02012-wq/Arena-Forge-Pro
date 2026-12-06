 // The shield is already broken here. A refractive foot-level release bridges the gap until the flying shards.
 const flash=(1-p)**1.95,burst=Math.min(1,.59+p*4.8);
 const cy=o.y-U*.08,cx=o.x,wave=U*(.49+.49*p),halo=ctx.createRadialGradient(cx,cy,0,cx,cy,wave);
 halo.addColorStop(0,'rgba(157,237,255,.50)');halo.addColorStop(.57,'rgba(87,178,236,.31)');halo.addColorStop(1,'rgba(38,123,212,0)');
 ctx.save();ctx.translate(cx,cy);ctx.scale(1,.42);ctx.translate(-cx,-cy);
 ctx.globalAlpha=flash*.9;ctx.fillStyle=halo;ctx.fillRect(cx-wave,cy-wave,wave*2,wave*2);ctx.restore();
 for(let j=0;j<9;j++){
  const t=j*Math.PI*2/9,r=.35+.52*p,d=.09+(.14*Math.sin(t));
  const A=map(r*Math.cos(t),d*.29,r*Math.sin(t)*.62);
  const B=map(r*Math.cos(t+.41),d*.37,r*Math.sin(t+.41)*.66);
  const C=map((r+.10)*Math.cos(t+.31),(d+.16)*burst,(r+.10)*Math.sin(t+.31)*.68);
  const D=map((r+.061)*Math.cos(t+.10),(d+.09)*burst,(r+.061)*Math.sin(t+.10)*.64);
  ctx.globalAlpha=flash*(j%2?.66:.89);poly(j%2?'#7fd4f4':'#c6f4ff',[A,B,C,D]);
 }
