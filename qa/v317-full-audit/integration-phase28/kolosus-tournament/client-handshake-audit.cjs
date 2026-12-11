'use strict';
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict'),{test}=require('node:test');
const [base,next]=process.argv.slice(2).map(p=>fs.readFileSync(p,'utf8'));
function extract(s){const a=s.indexOf('function createHandshake('),b=s.indexOf('  function parseFrame(',a);assert(a>=0&&b>a);return vm.runInNewContext(s.slice(a,b)+'\ncreateHandshake',{getMode:id=>['arena','colossus','lhs','flag','dark','secret','tower','campaign','sky','boss'].includes(id)?{engineMode:id,rewardScope:id,engineContext:id}:null,getSessionToken:()=> 'fake-token',PROTOCOL_VERSION:1,BUILD_ID:'v3.60.26',clientVersionCode:317,SAVE_KEY:'arenaForgeProProfileV19'});}
const f=extract(base),g=extract(next),id='00000000-0000-0000-0000-000000000001';
const normal=x=>JSON.parse(JSON.stringify(x));
test('RED exact original drops assigned Kolosus match ID; candidate preserves it',()=>{let x=normal(f('colossus',{tournamentMatchId:id})),y=normal(g('colossus',{tournamentMatchId:id}));assert.equal(x.tournamentMatchId,undefined);assert.equal(y.tournamentMatchId,id);delete y.tournamentMatchId;assert.deepEqual(x,y);});
test('Kolosus without tournament assignment is byte equivalent',()=>{for(const o of [{},{tournamentMatchId:''},{tournamentMatchId:null},{partySize:2}])assert.deepEqual(normal(f('colossus',o)),normal(g('colossus',o)));});
test('LHS existing tournament handshake unchanged',()=>{for(const o of [{},{tournamentMatchId:id}])assert.deepEqual(normal(f('lhs',o)),normal(g('lhs',o)));});
test('all other mode handshakes remain identical even with assignment option',()=>{for(const mode of ['arena','flag','dark','secret','tower','campaign','sky','boss'])for(const o of [{},{tournamentMatchId:id}])assert.deepEqual(normal(f(mode,o)),normal(g(mode,o)));});
test('party size remains two per actual match; four rejected',()=>{assert.throws(()=>g('colossus',{partySize:4,tournamentMatchId:id}),/iki oyunculudur/);assert.equal(g('colossus',{partySize:2,tournamentMatchId:id}).partySize,2);});
