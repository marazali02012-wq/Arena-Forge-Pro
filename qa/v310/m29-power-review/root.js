  // Restore the green impulse at the actual rooted feet, not the retired full-screen/centered overlay.
  const beat=Math.sin(Math.PI*Math.min(1,p*1.65)),light=(1-p)**.72,ox=z.x,oy=z.y+px*.11;
  const wet=ctx.createRadialGradient(ox,oy,0,ox,oy,px*.54);
  wet.addColorStop(0,'rgba(193,241,79,.72)');wet.addColorStop(.46,'rgba(113,195,41,.43)');wet.addColorStop(1,'rgba(78,134,34,0)');
  ctx.save();
  ctx.translate(ox,oy);ctx.scale(1,.31);ctx.translate(-ox,-oy);
  ctx.globalAlpha*=.78*light;ctx.fillStyle=wet;ctx.fillRect(ox-px*.54,oy-px*.54,px*1.08,px*1.08);
  ctx.restore();
  for(let j=0;j<6;j++){
   const side=j%2?1:-1,v=.11+Math.floor(j/2)*.106,hh=(.06+.051*(j%3))*rise;
   const b=side*v,c=side*(v+.135*rise),dep=-.10+.080*j;
   poly(j%2?'#aabc3f':'#d4db64',[pr(b,0,dep),pr(b+side*.056,hh,dep+.035),pr(c,0,dep+.06),pr(b+side*.024,0,dep+.082)]);
  }
  // Brief light under the bark and heavier, upward curling roots at accepted impact.
  ctx.globalAlpha=a*(.76+.24*beat);
