'use strict';
// QA-only proposal. Derive the shared winner and seat label exclusively from a committed receipt.
const EPS=1e-7;
const ok=n=>Number.isFinite(n)&&n>=0&&n<=1e7;
function teamVerdict(receipt,team){
 if(!['A','B'].includes(team)||!receipt||!ok(receipt.unattributed)||!Array.isArray(receipt.seats)||receipt.seats.length!==4)return null;
 const sums={A:0,B:0},seen=new Set();
 for(const row of receipt.seats){
  if(!row||!Number.isInteger(row.seat)||row.seat<1||row.seat>4||seen.has(row.seat)||row.team!==(row.seat%2?'A':'B')||!ok(row.damage))return null;
  seen.add(row.seat);sums[row.team]+=row.damage;
 }
 const spread=sums.A-sums.B,lead=Math.abs(spread);
 // Unowned damage cannot be assigned or silently turn a possible tie into a win.
 const draw=lead<=EPS&&receipt.unattributed<=EPS;
 const winner=!draw&&lead>receipt.unattributed+EPS?(spread>0?'A':'B'):null;
 return {rule:'boss-damage-qa-v1',winner,outcome:draw?'draw':winner===null?'unresolved':winner===team?'win':'loss'};
}
module.exports={teamVerdict};
