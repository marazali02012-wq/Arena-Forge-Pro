'use strict';
const fs=require('node:fs'),a=require('node:assert/strict'),crypto=require('node:crypto');
const [base,next]=process.argv.slice(2).map(x=>fs.readFileSync(x));const sha=x=>crypto.createHash('sha256').update(x).digest('hex');
a.equal(sha(base),'26f00f9ae2f724be2ab19b8df27ed3de324e8d6a48a4d035bf8459ad4561e9aa');a.equal(sha(next),'130900a03eaa7f76dcd156ab4bf9668f4919863d16447d62504f5ba2daae6532');
const S=[base,next].map(x=>x.toString());
const names=['afpGuildRun','af265DeployLimit','findHeroicDeploymentX','findEnemySpawnX','findAllySpawnX','af214LanePlacement','af350EmergencyAllyDeploymentX','af350EmergencyAllyFormationBase','afBattleGhostXs','af327FreePost','af334TryAreaPortalSplash','af265RamInRange','af305HoldLine','af268PortalAim','moveUnitWithSpacing'];
function extract(s,n){const i=s.indexOf('function '+n+'('),j=s.indexOf('\n}',i);a(i>=0&&j>i,n);return s.slice(i,j+2);}
const line=s=>s.match(/const AF305_PORTAL_LINE=\[[^;]+;/)[0]+s.match(/function af305Line\(u\)\{[^\n]+/)[0];
function fixture(s,updated){const helpers=updated?s.slice(s.indexOf('const AF328_PORTAL_MOUTH='),s.indexOf('function af305Line(')):'';const funcs=names.map(n=>extract(s,n)).join('\n');
return new Function(`let gameMode='arena',window={},units=[],allyTowerHP=[430,430,430],enemyHP=[430,430,430],W=800,H=360,UNIT_MOVE_PACING=1,matchStats={},hits=0;const laneY=()=>150,requiredUnitGap=()=>.025,afp179IsBuried=()=>false,af264Buried=()=>false,af264Hidden=()=>false,af264Rooted=()=>false,af290Unit=()=>null,af310MeleeClearance=()=>0,af34055CanCrowdPortal=()=>false,af350FormationProfile=t=>({defaultX:t==='tank'?.045:.22,maxX:t==='tank'?.15:.34}),af214Squad=()=>null,af350DragBehindEnemyXs=()=>null,af327Post=()=>.2,af327CmdType=()=> 'warrior',af310PortalAmount=x=>x,addCombatText=()=>{},burst=()=>{},af323IsShooter=()=>false,af327PortalFactor=()=>1,af327EnemyPortalFactor=()=>1;\n`+line(s)+'\n'+helpers+'\n'+funcs+`\nreturn {set:(m,us,ah,eh,b)=>{gameMode=m;units=us;allyTowerHP=ah;enemyHP=eh;window=b||{};matchStats={};},spawn:findHeroicDeploymentX,enemy:findEnemySpawnX,ally:findAllySpawnX,squad:af214LanePlacement,clone:afBattleGhostXs,post:af327FreePost,move:moveUnitWithSpacing,aim:af268PortalAim,hold:af305HoldLine,line:af305Line,clamp:typeof af328PortalClamp==='function'?af328PortalClamp:null,clampAll:typeof af328PortalClampUnits==='function'?af328PortalClampUnits:null,splash:af334TryAreaPortalSplash,health:()=>[allyTowerHP,enemyHP],mouth:typeof AF328_PORTAL_MOUTH==='undefined'?null:AF328_PORTAL_MOUTH};`)();}
const x=fixture(S[0],false),y=fixture(S[1],true);let tests=0,legacy=0;
const p=[.103,.075,.047],stop=[.1207,.0925,.0646],near=(v,w)=>a(Math.abs(v-w)<1e-8,`${v} != ${w}`),unit=(team,lane,x,more={})=>({team,lane,x,hp:100,speed:.06,heroType:'warrior',...more});
function configure(w,mode='arena',units=[],ah=[430,430,430],eh=[430,430,430],ctx={}){w.set(mode,units,ah,eh,ctx);}
for(const mode of ['arena','tower','story','sky','dark','secret','flag','boss'])for(const team of ['ally','enemy'])for(let l=0;l<3;l++){
 const own=v=>team==='ally'?v:1-v;const edge=own(1-stop[l]);
 configure(y,mode);
 for(const want of [-.2,0,.035,.08,.14,.3,.8,1.2,NaN])for(const type of ['tank','warrior']){const z=y.spawn(l,own(want),type,team);a(z!==null);a(own(z)>=p[l]-1e-8,`${mode} ${team} ${l} ${z}`);tests++;}
 for(const squad of [[[.028,0],[-.028,0]],[[.02,0],[0,0],[-.02,0]]]){const zs=y.squad('tank',l,own(.005),team,squad);a(zs.length===squad.length&&zs.every(v=>own(v)>=p[l]-1e-8));tests++;}
 const u=unit(team,l,own(.5));configure(y,mode,[u]);y.move(u,team==='ally'?2:-2);near(u.x,edge);a(y.aim(u,0,false));y.hold(u,.016);near(u.x,edge);tests++;
 for(const pos of [-1,0,.01,.05,.4,.9,.98,1,2]){const q=unit(team,l,own(pos));const c=y.clamp(q,q.x);a(own(c)>=p[l]-1e-8&&own(c)<=1-stop[l]+1e-8);tests++;}
 for(const kind of ['mage','orc']){const q=unit(team,l,edge,{heroType:kind});configure(y,mode,[q]);a(y.splash(q,100));a.equal(y.health()[team==='ally'?1:0][l],kind==='mage'?398:408);tests++;}
 // Same-side reinforcements enter in front of the portal on their lane.
 configure(y,mode);a(y.ally(l)>=p[l]-1e-8);a(y.enemy(l)<=1-p[l]+1e-8);tests++;
 // Destroyed opponent portal must permit progression past the attack stop.
 const ah=[430,430,430],eh=[430,430,430];(team==='ally'?eh:ah)[l]=0;const u2=unit(team,l,own(.5));configure(y,mode,[u2],ah,eh);y.move(u2,team==='ally'?2:-2);a(own(u2.x)>1-stop[l]);a(!y.aim(u2,0,false));tests++;
 // Koçbaşı early range and fixed authored positions.
 configure(y,mode);a(y.aim(unit(team,l,own(.80)),0,true));for(const tag of ['isBoss','_afp177CaptiveBy','_af205Boss','_afp263Boss']){const q=unit(team,l,own(.99),{[tag]:1});near(y.clamp(q,q.x),q.x);tests++;}
}
for(const [mode,ctx] of [['echo',{}],['boss',{__AFPGuildRaidBattleContext:{active:true}}],['boss',{__AFPColossusPvEContext:{active:true}}]])for(let l=0;l<3;l++)for(const team of ['ally','enemy']){configure(x,mode,[],undefined,undefined,ctx);configure(y,mode,[],undefined,undefined,ctx);for(const want of [0,.035,.08,.15,.3,.85,1])for(const type of ['tank','warrior']){a.equal(y.spawn(l,want,type,team),x.spawn(l,want,type,team));legacy++;}a.deepEqual(y.squad('tank',l,0,team,[[.028,0],[-.028,0]]),x.squad('tank',l,0,team,[[.028,0],[-.028,0]]));near(y.enemy(l),x.enemy(l));near(y.ally(l),x.ally(l));for(const pos of [0,.02,.5,.98,1])near(y.clamp(unit(team,l,pos),pos),pos);legacy+=8;}
// Crowded rear fallback: every member remains inside its own portal in both ordinary formations and emergency clone preview.
for(let l=0;l<3;l++)for(const team of ['ally','enemy']){const own=v=>team==='ally'?v:1-v;const occ=Array.from({length:45},(_,i)=>unit(team,l,own(.005+i*.012)));configure(y,'arena',occ);for(const squad of [[[.028,0],[-.028,0]],[[.02,0],[0,0],[-.02,0]]]){a(y.squad('tank',l,own(.005),team,squad).every(v=>own(v)>=p[l]-1e-8));tests++;}if(team==='ally'){a(y.spawn(l,.005,'tank',team)>=p[l]-1e-8);a(y.clone('skeleton_clone',l,.005).every(v=>v>=p[l]-1e-8));tests+=2;}}
// Direct dash displacement is clamped before next tick/draw, but destroyed gates and dead units are not moved.
for(let l=0;l<3;l++){const u=unit('ally',l,1.2),v=unit('enemy',l,-.2),dead=unit('ally',l,1.2,{hp:0});configure(y,'arena',[u,v,dead]);y.clampAll();near(u.x,1-stop[l]);near(v.x,stop[l]);near(dead.x,1.2);tests++;}
console.log(JSON.stringify({tests,legacy,scope:'extracted portal, movement, spawn and aim functions; synthetic occupancy and HP, mock unrelated dependencies; not full matches or screenshots'}));
