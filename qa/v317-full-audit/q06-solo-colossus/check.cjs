const fs=require('node:fs'), vm=require('node:vm'), assert=require('node:assert/strict');
function run(path,mode,key,hp,allies){
 const html=fs.readFileSync(path,'utf8'),a=html.indexOf('function af36BossSpecialAttackTick(){'),b=html.indexOf('\nconst af36BaseTick=tick;',a);
 const boss={team:'enemy',lane:1,x:.5,isBoss:true,hp,maxHp:120,atk:10,speed:-.07,attackPulse:0,_afpBossAbility:'slam',_afpBossArtKey:key,_afpBossPhase:1,_afpBossNextAbilityAt:0};
 const targets=Array.from({length:allies},(_,i)=>({team:'ally',lane:i%3,x:.12+i*.05,hp:100}));
 const notices=[],hits=[],bursts=[];
 const box=vm.createContext({playing:true,gameMode:mode,window:{__AFPColossusPvEContext:{active:mode==='boss'}},elapsed:35,units:[boss,...targets],
  showNotice:s=>notices.push(s),af327DealDamage:(u,amount,details)=>{hits.push([targets.indexOf(u),amount,details.kind]);u.hp-=amount;return amount;},
  burst:(...x)=>bursts.push(x),laneX:x=>x*620,laneY:lane=>70+lane*40});
 vm.runInContext(html.slice(a,b),box);box.af36BossSpecialAttackTick();
 return {notices,hits,bursts,targets,boss};
}
const [base,fix]=process.argv.slice(2);
for(const [mode,key] of [['tower','boss.ancient_giant'],['campaign','boss.ancient_giant'],['boss','colossus.stone_golem']]){
 for(const hp of [40,100])for(const n of [0,1,3,6]){
  const x=run(base,mode,key,hp,n),y=run(fix,mode,key,hp,n);
  const changed=x.notices.map(s=>key==='colossus.stone_golem'&&s==='KADİM DEV · YER SARSINTISI!'?'TAŞ KOLOSUS · YER SARSINTISI!':s);
  assert.deepEqual(y,{...x,notices:changed});
 }
}
console.log('24 notice/damage comparisons passed.');
