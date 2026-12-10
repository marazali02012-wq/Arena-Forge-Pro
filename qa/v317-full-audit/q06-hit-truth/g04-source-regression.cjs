// Isolated source regression, not a browser/game/render test.
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict'),crypto=require('node:crypto');
const src=fs.readFileSync(process.argv[2],'utf8');
const extract=n=>{const start=src.indexOf('function '+n+'(');assert(start>=0,n);const end=src.indexOf('\nfunction ',start+1);assert(end>start,n);return src.slice(start,end)};
const hit=extract('af323ApplyHit'),incoming=extract('af327Incoming'),rng=extract('af330Rand');
const identity=(a,b,d)=>d, noop=()=>{}, zero=()=>0, no=()=>false;
function run(code,team,lane,damage,hp,kind,oldFlash){
 const u={team,lane,x:.4,hp:100,maxHp:100,atk:damage,heroType:'test'},t={team:team==='ally'?'enemy':'ally',lane,x:.45,hp,maxHp:hp,hitFlash:oldFlash};
 if(kind==='immune')t.immuneUntil=20;
 if(kind==='dodge'){t.dodgeUntil=20;t.dodgeBuff=1;}
 if(kind==='absorb'||kind==='partial'){t.absorbUntil=20;t.absorb=kind==='absorb'?damage:Math.floor(damage/2)}
 let events=0,fx=0;
 const c={units:[u,t],elapsed:10,af330State:42,af378InLoop:false,matchStats:{damage:0,unitDamage:{}},af290Unit:()=>({delivery:'melee'}),afp179IsBuried:no,af264Buried:no,af264Hidden:no,af34033IsCloseCombat:()=>true,unitAttackRange:()=>.1,laneX:x=>x,laneY:()=>0,af320ChestY:zero,af323IsShooter:no,af264Pierce:zero,counterDamageMultiplier:()=>1,af317QuietMinion:no,addCombatText:noop,af327Text:noop,af327Pas:()=>null,af263MarkDefense:noop,af222Badge:noop,af267Run:(k,t,a,d)=>d,af327AuraFrom:zero,af264Armor:zero,af285CounterDamage:identity,af285CoverDamage:identity,af285FrostDamage:identity,af264IceHit:identity,af222HitSound:noop,af264CombatEvent:()=>events++,af327OnHit:noop,AFX:{hit:()=>fx++},u,t,damage};
 vm.createContext(c);vm.runInContext(rng+'\n'+incoming+'\n'+code+'\naf323ApplyHit(u,t,damage);',c);
 const expected=kind==='direct'?Math.min(hp,damage):kind==='partial'?Math.min(hp,damage-Math.floor(damage/2)):0;
 assert.equal(t.hp,hp-expected);assert.equal(t.hitFlash,expected>0?.13:oldFlash);assert.equal(events,expected>0?1:0);assert.equal(fx,expected>0?1:0);assert.equal(c.matchStats.damage,team==='ally'?expected:0);
 return {hp:t.hp,flash:t.hitFlash,events,fx};
}
let passed=0,mutantsRejected=0;
const mutant=hit.replace('if(dealt>0)target.hitFlash=.13;','target.hitFlash=.13;');assert.notEqual(mutant,hit,'mutation anchor missing');
for(const team of ['ally','enemy'])for(const lane of [0,1,2])for(const damage of [1,10,100])for(const hp of [5,100])for(const kind of ['direct','partial','absorb','immune','dodge'])for(const oldFlash of [0,.07]){
 run(hit,team,lane,damage,hp,kind,oldFlash);passed++;
 if(kind==='absorb'){assert.throws(()=>run(mutant,team,lane,damage,hp,kind,oldFlash),{name:'AssertionError'});mutantsRejected++;}
}
console.log(JSON.stringify({sha256:crypto.createHash('sha256').update(src).digest('hex'),passed,mutantsRejected,scope:'isolated actual af323ApplyHit, af327Incoming and af330Rand with dependency stubs; no browser, visuals, full battle or live server'}));
