const old="   st.walkAt = moving ? now : null;\n   if (!afFLStep(st, type, x, px, facing, moving) && moving) st.walk = (st.walk + distance / geometry[type].stride) % 1;";
const next=`   // M59 alternate same-tick projection must not seed the next canonical foot-lock sample.
   const m59=type==='afn_zincir_kiran',m59Reproject=m59&&now===st.m59T&&u.x===st.x&&u.lane===st.lane&&facing===st.m59Dir&&(x!==st.flX||px!==st.m59Px);
   if(m59Reproject)st={...st};
   else if(m59){st.m59T=now;st.m59Dir=facing;st.m59Px=px;}
   st.walkAt = moving ? now : null;
   if (!m59Reproject && !afFLStep(st, type, x, px, facing, moving) && moving) st.walk = (st.walk + distance / geometry[type].stride) % 1;`;
module.exports={old,new:next};
