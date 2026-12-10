// G08 exact Phase 28 cleanup probe and reversible candidate. No live/visual acceptance.
const fs=require('node:fs'),crypto=require('node:crypto'),vm=require('node:vm'),assert=require('node:assert/strict');
const raw=fs.readFileSync(process.argv[2]);const sha=x=>crypto.createHash('sha256').update(x).digest('hex');
assert.equal(sha(raw),'c6d1b0db05a27bb5708ed4a031a57b2329aa3764f269d197eafea76148106e2c');
const src=raw.toString('utf8');const old="if((gameMode==='echo'||afpGuildRun())&&u.team==='ally'&&!u.isCommander&&!u.isBarrier&&u.x>=.99)return false;";
const fix=old.replace("&&u.x>=.99", "&&!(u.hp<=0&&af311UsesGrave(u))&&u.x>=.99");assert.equal(src.split(old).length,2);
const start=src.lastIndexOf('units=units.filter(u=>{',src.indexOf(old));const end=src.indexOf('\n  af379NormalizePortalHP();',start);assert(start>=0&&end>start);
const cleanup=src.slice(start,end);const grave=src.match(/function af311UsesGrave\(u\)\{[^}]+\}/)[0];
function run(code,mode,team,lane,x,hp,kind){
 const u={team,lane,x,hp,isRoster:kind==='minion',isBoss:kind==='boss',isBarrier:kind==='barrier',isCommander:kind==='commander',_expired:kind==='expired',heroType:'af37_kilicli_asker',killedBy:team==='ally'?'enemy':'ally',_af264Killer:{team:team==='ally'?'enemy':'ally'}};
 const events=[];const s={units:[u],fallenUnits:[],gameMode:mode==='guild'?'boss':mode,afpGuildRun:()=>mode==='guild',af285Death:()=>events.push('deathHook'),af264CombatEvent:k=>events.push(k),af320Resolve:()=>({kind:'test'}),window:{},af310ArcherVisualState:new Map(),af304LaneDY:n=>n,af320BodyPx:()=>50,af34034MeleeFlankOffset:()=>0,afp286FallenInfo:()=>null,AFX:{death:()=>events.push('deathFx')},matchStats:{kills:0,alliesLost:0},af274Beep:()=>{},af222Ok:()=>false,elapsed:10,lastHeroFallNotice:10,showNotice:()=>{}};
 vm.createContext(s);vm.runInContext(grave+'\n'+code,s);
 return JSON.parse(JSON.stringify({remaining:s.units.length,graves:s.fallenUnits.filter(f=>f.grave).length,fallen:s.fallenUnits.length,events,stats:s.matchStats}));
}
let n=0,changed=0;for(const mode of ['arena','echo','guild'])for(const team of ['ally','enemy'])for(const lane of [0,1,2])for(const x of [.98,.99,1])for(const hp of [0,1,100])for(const kind of ['minion','boss','barrier','commander','expired']){
 const a=run(cleanup,mode,team,lane,x,hp,kind),b=run(cleanup.replace(old,fix),mode,team,lane,x,hp,kind);n++;
 const affected=mode!=='arena'&&team==='ally'&&x>=.99&&hp===0&&kind==='minion';
 if(affected){assert.equal(a.remaining,0);assert.equal(a.events.length,0);assert.equal(b.remaining,0);assert(b.events.includes('death'));assert.equal(b.graves,kind==='minion'?1:0);changed++;}
 else assert.deepEqual(a,b);
}
console.log(JSON.stringify({cases:n,changed,unchanged:n-changed,scope:'actual cleanup block and grave predicate; stubbed dependencies; controlled boundary states, not natural matches'}));
if(process.argv[3]){const candidate=src.replace(old,fix);assert.equal(candidate.replace(fix,old),src);fs.writeFileSync(process.argv[3],candidate,{flag:'wx'});console.log('candidate SHA256 '+sha(Buffer.from(candidate)));}
