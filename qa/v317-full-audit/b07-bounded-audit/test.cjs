/* Exercise exact runtime diagnostics without a renderer or any game state mutation. */
const vm=require('node:vm'),fs=require('node:fs'),assert=require('node:assert/strict');
const text=fs.readFileSync(process.argv[2],'utf8');
const first=text.indexOf('const AFP296_AUDIT='),last=text.indexOf('function drawAF342ArenaArt(',first);
assert(first>0&&last>first);
const g={window:{},console:{warn(){}},units:[],playing:true,elapsed:80,gameMode:'tower',
 af264Hidden:()=>false,af264Buried:()=>false,af285Busy:()=>false};
vm.runInNewContext(text.slice(first,last)+'\n globalThis.audit=AFP296_AUDIT;',g);
const make=(id,lane=9)=>({uid:id,x:.5,lane,hp:10,team:'ally'});
const u=make(29);g.units=[u];g.afp296Audit();
assert.equal(g.window.__AFP296Issues.length,1);
g.elapsed=81;g.afp296Audit();
assert.equal(g.window.__AFP296Issues.length,1,'same living minion/reason should only report once');
const phaseReset=text.includes('elapsed=0;afp296ResetAudit();AFX.clear()')&&typeof g.afp296ResetAudit==='function';
g.elapsed=.1;g.units=[make(29)];
if(phaseReset)g.afp296ResetAudit();
g.afp296Audit();
assert.equal(g.window.__AFP296Issues.length,2,'next match reused uid and clock: fresh warning must not be suppressed');
assert.equal(g.window.__AFP296Issues[1].t,.1);
assert.equal(Object.prototype.toString.call(g.audit.seen),'[object WeakMap]','diagnostics must not retain every minion from earlier matches');
for(let i=0;i<5000;i++)g.afp296Issue(make(i),'fixture');
assert.equal(g.window.__AFP296Issues.length,200);
assert.equal(g.window.__AFP296Issues.at(-1).uid,4999);
const same=make(3);
g.afp296Issue(same,'one'); g.afp296Issue(same,'two'); g.afp296Issue(same,'one');
assert.deepEqual(Array.from(g.window.__AFP296Issues.slice(-2),x=>x.reason),['one','two']);
console.log('PASS: next match clock, repeated uid, per-unit/reason WeakMap, 5,000 records capped to 200');
