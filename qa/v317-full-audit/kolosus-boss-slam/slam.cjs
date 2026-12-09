'use strict';
// Input order is the original engine's nearest-first range-filtered candidates.
// When both player teams are in range, reserve one place for each; keep the original cap.
function selectSlamTargets(candidates, cap){
 const all=candidates.slice(0,cap);
 if(cap<2||!all.length)return all;
 const left=candidates.find(u=>u.team==='ally');
 const right=candidates.find(u=>u.team==='enemy');
 if(!left||!right)return all;
 const chosen=new Set([left,right]);
 for(const unit of candidates){if(chosen.size>=cap)break;chosen.add(unit);}
 return candidates.filter(u=>chosen.has(u));
}
if(typeof module!=='undefined')module.exports={selectSlamTargets};
