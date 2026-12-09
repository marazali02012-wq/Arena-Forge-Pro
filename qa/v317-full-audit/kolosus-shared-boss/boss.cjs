'use strict';
// Only the boss chosen for this isolated match is neutral to both player sides.
function bossFoe(unit,target,boss,owners){
 return unit.team!==target.team||Boolean(target===boss&&unit!==target&&owners.has(unit));
}
function validateBossView(b){
 if(b===null)return b;
 if(!Number.isFinite(b?.hp)||!Number.isFinite(b?.maxHp)||b.maxHp<=0||b.hp<0||b.hp>b.maxHp)return undefined;
 return {hp:b.hp,maxHp:b.maxHp};
}
if(typeof module!=='undefined')module.exports={bossFoe,validateBossView};
