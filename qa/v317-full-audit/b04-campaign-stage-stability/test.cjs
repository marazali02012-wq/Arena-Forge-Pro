const fs=require('node:fs'), vm=require('node:vm'), assert=require('node:assert/strict');
const s=fs.readFileSync(process.argv[2],'utf8'),a=s.indexOf('function afpCampaignBattleState(){'),b=s.indexOf('window.__AFPColossusPvEContext=',a);
assert(a>=0 && b>a && b-a<1600);
const cases=[
 [null,[1,1]],
 [{level:2,highest:1,history:[{level:1,result:'win'}]},[2,1]],
 [{level:72,highest:71},[72,71]],
 [{level:21,highest:28},[21,28]], // preserve an existing stored high-water mark
 [{level:250,highest:249},[250,249]],
 [{level:250,highest:250},[250,250]],
 [{level:999,highest:999},[250,250]],
 [{level:-20,highest:-5},[1,1]]
];
let failures=0;
for(const [initial,expected] of cases){
 const profile={afpCampaignBattle:initial};
 const box={profile};vm.runInNewContext(s.slice(a,b),box);
 const r=box.afpCampaignBattleState();
 try{assert.deepEqual([r.level,r.highest],expected);assert.equal(box.afpCampaignBattleState().highest,expected[1]);}
 catch(e){failures++; console.log('RED',expected,[r.level,r.highest]);}
}
console.log(cases.length-failures+'/'+cases.length);
assert.equal(failures,0);
