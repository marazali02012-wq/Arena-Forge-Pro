/* Read-only predicate check isolated from Chromium evidence. */
const fs=require('node:fs'), assert=require('node:assert/strict');
const src=fs.readFileSync(process.argv[2],'utf8'), s=src.indexOf('function afA09GlyphLive(f,b){'), e=src.indexOf('\nAF285_DEFS.afn_kirik_kuklaci=',s);
assert(s>=0&&e>s);
const u={lane:1},player={hp:10,team:'enemy',lane:1},ally={hp:10,team:'ally',lane:1},pull={u,t:player};
const units=[u,player,ally],AF285_PULLS=[pull];
let free=true, valid=true,pushable=true;
const af285Free=()=>free,af285ValidTarget=()=>valid,af285Pushable=()=>pushable;
const invoke=eval('('+src.slice(s,e).trim()+')'), f={team:'ally',lane:1},b={t:player,pull};
assert.equal(invoke(f,b),true);
free=false;assert.equal(invoke(f,b),false);
free=true;valid=false;assert.equal(invoke(f,b),false);
valid=true;pushable=false;assert.equal(invoke(f,b),false);
pushable=true;player.lane=0;assert.equal(invoke(f,b),false);
player.lane=1;b.t=ally;assert.equal(invoke(f,b),false);
b.t=player;AF285_PULLS.pop();assert.equal(invoke(f,b),false);
b.done=true;assert.equal(invoke(f,b),true);
player.hp=0; assert.equal(invoke(f,b),false);
console.log('A09 V2 guard 9/9 (unit test, separate from runtime)');
