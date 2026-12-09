'use strict';
// A QA seat advances only with the authoritative V317 match clock, never client time.
// The callback invokes the native draw routine inside that seat's saved state.
function advanceResources(s,now,interval,draw,capAt=()=>s.cap){
 if(!Number.isFinite(now)||now<s.clock||!Number.isFinite(interval)||!(interval>0)||!(s.nextEnergy>s.clock))return false;
 while(s.nextEnergy<=now||s.draws[0]<=now){
  if(s.nextEnergy<=now&&!(s.draws[0]<s.nextEnergy)){
   s.cap=Math.max(s.cap,capAt(s.nextEnergy-1e-9));
   s.energy=Math.min(s.cap,s.energy+1);
   s.nextEnergy+=interval;
  }else{
   const due=s.draws.shift();
   s.cap=Math.max(s.cap,capAt(due));
   draw(s);
  }
 }
 s.cap=Math.max(s.cap,capAt(now));
 s.clock=now;
 return true;
}
if(typeof module!=='undefined')module.exports={advanceResources};
