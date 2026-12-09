import assert from 'node:assert/strict';
import fs from 'node:fs';
import vm from 'node:vm';
const html=fs.readFileSync(process.argv[2],'utf8');
const start=html.indexOf('function afFtueStartBattle(');
const stop=html.indexOf('window.AFPGuideHost=',start);
assert(start>0&&stop>start);
for(const gold of [3,1]){
 let hp=null;
 const ctx={window:{},gold,energyCap:3,playing:false,enemySharedHP:39819,energyCost:()=>3,
  afFtueFixHand(){},af310PortalAmount:x=>x,
  startGame(){ctx.playing=true;hp=ctx.enemySharedHP;},
  updateHUD(){hp=ctx.enemySharedHP;}};
 vm.runInNewContext(html.slice(start,stop)+';afFtueStartBattle("alize",10186)',ctx);
 assert.equal(ctx.enemySharedHP,10186);
 assert.equal(hp,10186,'HUD must display the initialized training portal');
}
console.log('PASS both affordability paths');
