const vm=require('node:vm');
const fs=require('node:fs');
const test=require('node:test');
const assert=require('node:assert/strict');
const source=fs.readFileSync(process.argv[2]||'candidate.html','utf8');
const m=source.match(/ function finishConcededReceipt\(c,x\)\{[\s\S]*?(?= function acceptTrophy\(c,x\)\{)/);
assert(m,'receipt function missing');
function fixture(){
  const profile={trophies:100,credits:250,xp:0,battles:8,af328:{name:'QA',stats:{wins:6,losses:2,battles:8},weekly:{progress:{battles:1}},history:[{res:'W'}]}};
  let saves=0,persisted=null,shouldSave=false;
  const ctx={modeId:'arena',conceded:true,concedeConfirmed:true,matchId:'local-only',concedeElapsed:3};
  const box={window:{profile,saveProfile:()=>{saves++;if(shouldSave)persisted=JSON.parse(JSON.stringify(profile));return shouldSave;},dispatchEvent(){}},document:{querySelectorAll:()=>[],getElementById:()=>null},Event:class{},leaveSoon(){}};
  const fn=vm.runInNewContext('('+m[0].trim()+')',box);
  const receipt={ok:true,applied:true,authoritative:true,roomId:'local-only',after:80,delta:-20};
  return {profile,ctx,fn,receipt,allow:()=>{shouldSave=true},saves:()=>saves,persisted:()=>persisted};
}
test('One local settled Arena receipt records exactly one loss and no progression',()=>{
  const t=fixture();t.allow();
  assert.equal(t.fn(t.ctx,t.receipt),true);
  assert.equal(t.profile.af328.stats.losses,3);
  assert.equal(t.profile.af328.stats.battles,9);
  assert.equal(t.profile.af328.history[0].res,'L');
  assert.equal(t.profile.af328.history[0].forfeit,true);
  assert.equal(t.profile.af328.history[0].cups,-20);
  assert.equal(t.profile.af328.history[0].sec,3);
  assert.equal(t.profile.af328.weekly.progress.battles,1);
  assert.equal(t.profile.battles,8);
  assert.equal(t.profile.credits,250);
  assert.equal(t.profile.xp,0);
  assert.equal(t.persisted().af328.stats.losses,3);
  assert.equal(t.persisted().trophies,80);
  assert.equal(t.fn({...t.ctx,concedeTrophyApplied:false},t.receipt),false);
  assert.equal(t.saves(),1);
});
test('Saving rejected restores original history and counters; retry saves once',()=>{
  const t=fixture(),old=t.profile.af328;
  assert.equal(t.fn(t.ctx,t.receipt),false);
  assert.equal(t.profile.af328,old);
  assert.equal(t.profile.trophies,100);
  assert.equal(t.profile.afpSettledOnlineMatchesV1,undefined);
  assert.equal(t.persisted(),null);
  t.allow();
  assert.equal(t.fn(t.ctx,t.receipt),true);
  assert.equal(t.profile.af328.stats.losses,3);
  assert.equal(t.profile.af328.history.length,2);
  assert.equal(t.saves(),2);
});
test('A receipt not yet settled or belonging to a different room does not write',()=>{
  const t=fixture();t.allow();
  assert.equal(t.fn(t.ctx,{...t.receipt,roomId:'another-local-room'}),false);
  assert.equal(t.fn(t.ctx,{...t.receipt,applied:false}),false);
  assert.equal(t.saves(),0);
  assert.equal(t.profile.af328.stats.losses,2);
});
test('No change to the existing non-Arena receipt path',()=>{
  const t=fixture();t.allow();t.ctx.modeId='flag';
  assert.equal(t.fn(t.ctx,t.receipt),true);
  assert.equal(t.profile.trophies,80);
  assert.equal(t.profile.af328.stats.losses,2);
});
