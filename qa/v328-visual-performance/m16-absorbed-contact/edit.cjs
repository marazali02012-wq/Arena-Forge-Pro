'use strict';
const old="  {const a14Absorb=u.heroType==='af37_iskelet_kalkanli'?(target.absorb||0):0;const af327d=af327Incoming(u,target,damage,'hit');if(af327d<0)return;damage=af327d>0?Math.max(1,Math.round(af327d)):0;if(!damage&&a14Absorb>0&&a14Absorb>(target.absorb||0))u._afA14ContactAt=elapsed;}";
const next="  {const a13Absorb=u.heroType==='af37_iskelet_savasci'?(target.absorb||0):0;"+old.slice(3,-1)+"if(!damage&&a13Absorb>0&&a13Absorb>(target.absorb||0))u._afA13ContactAt=elapsed;}";
module.exports={old,new:next};
