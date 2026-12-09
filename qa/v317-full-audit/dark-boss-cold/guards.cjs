const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
function scope(path) {
 const html=fs.readFileSync(path,'utf8');
 const a=html.indexOf('function af36BossPending(){'),b=html.indexOf('function af36TowerFloor(){',a);
 const seen=[],ctx=vm.createContext({af36Run:{level:5,bossSpawned:false},window:{},afpGuildRun:()=>null,
   afpCampaignBattleState:()=>({activeLevel:10}),af36TowerFloor:()=>5,
   af263DuelBossDef:()=>ctx.eligible?{key:'afp263:boss_bosluk_imparatoru'}:null,afp286Ensure:k=>seen.push(k)});
 vm.runInContext(html.slice(a,b),ctx);
 return {ctx,seen};
}
const [old,current]=process.argv.slice(2).map(scope);
let tests=0;
for(const gameMode of ['duel','arena','sky','tower','campaign','boss','flag','echo']){
 for(const elapsed of [0,1.99,2,20]){
  for(const eligible of [false,true])for(const spawned of [false,true]){
   for(const q of [old,current]){
    Object.assign(q.ctx,{gameMode,elapsed,eligible});q.ctx.af36Run.bossSpawned=spawned;q.seen.length=0;
   }
   assert.equal(current.ctx.af36BossPending(),old.ctx.af36BossPending());
   assert.equal(current.seen.length,Number(gameMode==='duel'&&elapsed>=2&&eligible&&!spawned));
   assert.equal(old.seen.length,0);tests++;
  }
 }
}
console.log(tests+' cases: boss eligibility unchanged; only eligible Dark asset prewarms after start.');
