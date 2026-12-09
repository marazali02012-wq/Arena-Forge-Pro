
// Read-only equipment animation from V310; never restarts an ability or writes unit state.
function afBulkDrawProps(u){
 const mallet=u.heroType==='afn_mantar_davulcusu';
 if(!mallet&&u.heroType!=='afn_sedef_pervane')return null;
 const phase=u._af285S,cast=u._af285C,v=u._vis;
 if(!v||!Number.isFinite(v.x)||!Number.isFinite(v.y)||!(v.px>0)||u._afBattleGhost||u.isBarrier||
    !af285Free(u)||af264Hidden(u)||!cast||u.lane!==cast.lane||
    (phase!==AF285_WIND&&phase!==AF285_CAST)||elapsed<u._af285A||elapsed>=u._af285B)return null;
 const t=(elapsed-u._af285A)/Math.max(.01,u._af285B-u._af285A);
 const dir=u.facingDir===-1?-1:u.facingDir===1?1:af285Dir(u),s=v.px;
 ctx.save();
 try{
  if(mallet){
   const q=phase===AF285_WIND?.58*t:.58+.42*t;
   const [dy,dz,tw,i]=afM56Read(q),x=v.x+dir*s*(.16+dy*.20),y=v.y-s*(.47+.40*dz);
   ctx.globalAlpha*=.91*Math.min(1,.18+q*10);
   afM56Mallet(x,y,s*.64,dir,tw);
   return [i,x,y];
  }
  const q=phase===AF285_WIND?.625*t:.625+.375*t;
  const [f,z,tw,i]=afM57Read(q),x=v.x+dir*s*(.21+f*.025),y=v.y-s*(.42+z*.025);
  ctx.globalAlpha*=.83*afM57Clamp(q*12);
  afM57Fan(x,y,s*.48,dir,q,tw,af285Lite()?4:7);
  return q>0?[i,x,y]:null;
 }finally{ctx.restore();}
}
