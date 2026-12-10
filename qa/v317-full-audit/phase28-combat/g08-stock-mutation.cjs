// G08 standalone candidate, exact Phase28; no actual match or visual approval.
const fs=require('node:fs'),crypto=require('node:crypto'),vm=require('node:vm'),assert=require('node:assert/strict');
const BASE='fd50ab1fd41e46c68146662ad8c288afb788f18bda5df3effc6f9cb884e64468';
const CANDIDATE='d47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b';
const sha=x=>crypto.createHash('sha256').update(x).digest('hex');
const raw=fs.readFileSync(process.argv[2]);assert.equal(sha(raw),CANDIDATE);const stock=raw.toString('utf8');
const old="if((gameMode==='echo'||afpGuildRun())&&u.team==='ally'&&!u.isCommander&&!u.isBarrier&&u.x>=.99)return false;";
const fix=old.replace('&&u.x>=.99','&&!(u.hp<=0&&af311UsesGrave(u))&&u.x>=.99');
assert.equal(stock.split(fix).length,2);const base=stock.replace(fix,old),candidate=stock;assert.equal(sha(base),BASE);assert.equal(base.replace(old,fix),stock);assert.equal(sha(candidate),CANDIDATE);assert.equal(candidate.replace(fix,old),base);
function cleanup(s,line){const i=s.indexOf(line),a=s.lastIndexOf('units=units.filter(u=>{',i),b=s.indexOf('\n  af379NormalizePortalHP();',i);assert(i>=0&&a>=0&&b>i);return s.slice(a,b);}
const grave=base.match(/function af311UsesGrave\(u\)\{[^}]+\}/)[0];
const ids=JSON.parse(base.match(/const AF59_SELECTED_IDS=Object.freeze\((\[[^\]]+\])\);/)[1]);assert.equal(ids.length,59);assert.equal(new Set(ids).size,59);
function tester(src,line){const events=[];const c={window:{},af285Death:u=>events.push(['deathHook',u.heroType]),af264CombatEvent:(k,u)=>events.push([k,u.heroType]),af320Resolve:u=>({kind:u.heroType}),af310ArcherVisualState:new Map(),af304LaneDY:n=>n,af320BodyPx:()=>50,af34034MeleeFlankOffset:()=>0,afp286FallenInfo:()=>null,AFX:{death:u=>events.push(['deathFx',u.heroType])},af274Beep:()=>{},af222Ok:()=>false,elapsed:10,showNotice:()=>{},afpGuildRun:()=>c.guild};vm.createContext(c);const run=new vm.Script(grave+'\n'+cleanup(src,line));
 return ({id,mode,team,lane,x,hp,kind='roster',prefill=0})=>{events.length=0;const u={heroType:id,team,lane,x,hp,isRoster:kind==='roster',isBoss:kind==='boss',isBarrier:kind==='barrier',isCommander:kind==='commander',_expired:kind==='expired',enemyType:kind==='enemyBoss'?'boss':undefined,killedBy:team==='ally'?'enemy':'ally',_af264Killer:{heroType:'killer'}};Object.assign(c,{units:[u],fallenUnits:Array.from({length:prefill},(_,i)=>({grave:true,graveId:'old'+i})),gameMode:mode==='guild'?'boss':mode,guild:mode==='guild',lastHeroFallNotice:10,matchStats:{kills:0,alliesLost:0}});run.runInContext(c);const out={remaining:c.units.length,graves:c.fallenUnits.filter(f=>f.grave).map(f=>({id:f.graveId,x:f.x,lane:f.lane,life:f.life})),events,stats:c.matchStats};return JSON.parse(JSON.stringify(out));};}
const before=tester(base,old),after=tester(candidate,fix);let cases=0,fixed=0,same=0;
for(const id of ids)for(const mode of ['arena','echo','guild'])for(const team of ['ally','enemy'])for(const lane of [0,1,2])for(const x of [.98,.99,1])for(const hp of [-1,0,1]){
 const p={id,mode,team,lane,x,hp},a=before(p),b=after(p);cases++;
 if(mode!=='arena'&&team==='ally'&&x>=.99&&hp<=0){assert.equal(a.graves.length,0);assert.deepEqual(a.events,[]);assert.equal(a.stats.alliesLost,0);assert.equal(b.remaining,0);assert.deepEqual(b.graves,[{id,x,lane,life:2.45}]);assert.deepEqual(b.events,[['deathHook',id],['death',id],['kill','killer']]);assert.equal(b.stats.alliesLost,1);fixed++;}
 else {assert.deepEqual(a,b,JSON.stringify(p));same++;}
}
let preserved=0;for(const kind of ['boss','barrier','commander','expired','enemyBoss'])for(const mode of ['arena','echo','guild'])for(const team of ['ally','enemy'])for(const x of [.98,.99,1])for(const hp of [0,1]){const p={id:ids[0],mode,team,lane:1,x,hp,kind};assert.deepEqual(before(p),after(p),JSON.stringify(p));preserved++;}
let queue=0;for(const mode of ['echo','guild'])for(const lane of [0,1,2])for(const prefill of [0,39,40]){const id=ids[0];const b=after({id,mode,team:'ally',lane,x:.99,hp:0,prefill});assert.equal(b.graves.length,Math.min(40,prefill+1));assert.equal(b.graves.at(-1).id,id);if(prefill===40)assert.equal(b.graves[0].id,'old1');queue++;}
// Syntax-check the changed inline script, not just the extracted cleanup function.
const sections=[...candidate.matchAll(/<script\b[^>]*>([\s\S]*?)<\/script\s*>/gi)].filter(m=>m[1].includes(fix));assert.equal(sections.length,1);new vm.Script(sections[0][1],{filename:'g08-candidate-inline.js'});
// Source remains untouched; the old guard mutant exists only in memory.
console.log(JSON.stringify({baseSHA:BASE,candidateSHA:CANDIDATE,rosterIds:ids.length,cases,fixed,same,preserved,queue,syntax:'changed inline script parsed',rollback:'exact base SHA',scope:'actual cleanup and grave predicate, synthetic roster states/stub callbacks; not natural matches, real effects or visual acceptance'}));

