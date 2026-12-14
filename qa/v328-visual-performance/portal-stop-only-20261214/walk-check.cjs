'use strict';
const fs=require('node:fs'),a=require('node:assert/strict'),crypto=require('node:crypto');
const [base,next]=process.argv.slice(2).map(x=>fs.readFileSync(x));const sha=x=>crypto.createHash('sha256').update(x).digest('hex');
a.equal(sha(base),'26f00f9ae2f724be2ab19b8df27ed3de324e8d6a48a4d035bf8459ad4561e9aa');a.equal(sha(next),'d22398d88848ddca34ff351e188679134322ed36e7587253f8e93c70c74610c1');
const S=[base,next].map(x=>x.toString());
const names=['afpGuildRun','af265DeployLimit','findHeroicDeploymentX','findEnemySpawnX','findAllySpawnX','af214LanePlacement','af350EmergencyAllyDeploymentX','af350EmergencyAllyFormationBase','afBattleGhostXs','af327FreePost','af334TryAreaPortalSplash','af265RamInRange','af303PortalHoldAim','af305HoldLine','af268PortalAim','moveUnitWithSpacing'];
function extract(s,n){const i=s.indexOf('function '+n+'('),j=s.indexOf('\n}',i);a(i>=0&&j>i,n);return s.slice(i,j+2);}
const line=s=>s.match(/const AF305_PORTAL_LINE=\[[^;]+;/)[0]+s.match(/function af305Line\(u\)\{[^\n]+/)[0];
function fixture(s,updated){const helpers=updated?s.slice(s.indexOf('function af328StopEnabled('),s.indexOf('function af268PortalAim(')):'';const funcs=names.map(n=>extract(s,n)).join('\n');
return new Function(`let gameMode='arena',window={},units=[],allyTowerHP=[430,430,430],enemyHP=[430,430,430],W=800,H=360,UNIT_MOVE_PACING=1,matchStats={},hits=0;const laneY=()=>150,requiredUnitGap=()=>.025,afp179IsBuried=()=>false,af264Buried=()=>false,af264Hidden=()=>false,af264Rooted=()=>false,af290Unit=()=>null,af310MeleeClearance=()=>0,af34055CanCrowdPortal=()=>false,af350FormationProfile=t=>({defaultX:t==='tank'?.045:.22,maxX:t==='tank'?.15:.34}),af214Squad=()=>null,af350DragBehindEnemyXs=()=>null,af327Post=()=>.2,af327CmdType=()=> 'warrior',af310PortalAmount=x=>x,addCombatText=()=>{},burst=()=>{},af323IsShooter=()=>false,af327PortalFactor=()=>1,af327EnemyPortalFactor=()=>1;\n`+line(s)+'\n'+helpers+'\n'+funcs+`\nreturn {set:(m,us,ah,eh,b)=>{gameMode=m;units=us;allyTowerHP=ah;enemyHP=eh;window=b||{};matchStats={};},spawn:findHeroicDeploymentX,enemy:findEnemySpawnX,ally:findAllySpawnX,squad:af214LanePlacement,clone:afBattleGhostXs,post:af327FreePost,move:moveUnitWithSpacing,aim:af268PortalAim,lockAim:af303PortalHoldAim,hold:af305HoldLine,line:af305Line,clamp:typeof af328StopClamp==='function'?af328StopClamp:null,clampAll:typeof af328StopClampUnits==='function'?af328StopClampUnits:null,splash:af334TryAreaPortalSplash,health:()=>[allyTowerHP,enemyHP],mouth:typeof AF328_PORTAL_MOUTH==='undefined'?null:AF328_PORTAL_MOUTH};`)();}
const x=fixture(S[0],false),y=fixture(S[1],true);let tests=0,legacy=0;
const p=[.103,.075,.047],stop=[.1357,.1075,.0796],near=(v,w)=>a(Math.abs(v-w)<1e-8,`${v} != ${w}`),unit=(team,lane,x,more={})=>({team,lane,x,hp:100,speed:.06,heroType:'warrior',...more});
function configure(w,mode='arena',units=[],ah=[430,430,430],eh=[430,430,430],ctx={}){w.set(mode,units,ah,eh,ctx);}

const deploy=['af265DeployLimit','findHeroicDeploymentX','findEnemySpawnX','findAllySpawnX','af214LanePlacement','af350EmergencyAllyDeploymentX','af350EmergencyAllyFormationBase','afBattleGhostXs','af327FreePost'];for(const n of deploy)a.equal(extract(S[0],n),extract(S[1],n),n);let parity=0;
for(const mode of ['arena','tower','story','sky','dark','secret','flag','boss'])for(const team of ['ally','enemy'])for(let l=0;l<3;l++){
 const own=v=>team==='ally'?v:1-v, edge=own(1-stop[l]);configure(x,mode);configure(y,mode);
 for(const v of [0,.035,.08,.14,.3,.8,1])for(const type of ['tank','warrior']){a.equal(y.spawn(l,own(v),type,team),x.spawn(l,own(v),type,team));parity++;}
 near(y.ally(l),x.ally(l));near(y.enemy(l),x.enemy(l));a.deepEqual(y.squad('tank',l,own(.005),team,[[.028,0],[-.028,0]]),x.squad('tank',l,own(.005),team,[[.028,0],[-.028,0]]));parity+=3;
 const u=unit(team,l,own(.5));configure(y,mode,[u]);y.move(u,team==='ally'?2:-2);near(u.x,edge);a(y.aim(u,0,false));y.hold(u,.016);near(u.x,edge);tests++;
 for(const pos of [-1,0,.01,.05,.4,.9,.98,1,2]){const q=unit(team,l,own(pos));near(y.clamp(q,q.x),own(Math.min(pos,1-stop[l])));tests++;}
 for(const kind of ['mage','orc']){const q=unit(team,l,edge,{heroType:kind});configure(y,mode,[q]);a(y.splash(q,100));a.equal(y.health()[team==='ally'?1:0][l],kind==='mage'?398:408);tests++;}
 const ah=[430,430,430],eh=[430,430,430];(team==='ally'?eh:ah)[l]=0;const u2=unit(team,l,own(.5));configure(y,mode,[u2],ah,eh);y.move(u2,team==='ally'?2:-2);a(own(u2.x)>1-stop[l]);a(!y.aim(u2,0,false));tests++;
 configure(y,mode);a(y.aim(unit(team,l,own(.80)),0,true));for(const tag of ['isBoss','_afp177CaptiveBy','_af205Boss','_afp263Boss']){const q=unit(team,l,own(.99),{[tag]:1});near(y.clamp(q,q.x),q.x);tests++;}
}
for(const [mode,ctx] of [['echo',{}],['boss',{__AFPGuildRaidBattleContext:{active:true}}],['boss',{__AFPColossusPvEContext:{active:true}}]])for(let l=0;l<3;l++)for(const team of ['ally','enemy']){configure(x,mode,[],undefined,undefined,ctx);configure(y,mode,[],undefined,undefined,ctx);near(y.line(unit(team,l,.5)),x.line(unit(team,l,.5)));for(const pos of [0,.02,.5,.98,1])near(y.clamp(unit(team,l,pos),pos),pos);legacy+=6;}

// Incremental march and repeat attacks; no claim of full game simulation.
let sequences=0,steps=0,cleared=0;
for(const mode of ['arena','duel','tower','story','sky','dark','secret','flag','boss'])for(const team of ['ally','enemy'])for(let lane=0;lane<3;lane++)for(const speed of [.035,.06,.11,.18])for(const dt of [1/60,1/30,.1]){
 const dir=team==='ally'?1:-1,world=d=>team==='ally'?d:1-d;
 const ah=[430,430,430],eh=[430,430,430],hp=team==='ally'?eh:ah;
 const u=unit(team,lane,world(.25),{speed});configure(y,mode,[u],ah,eh);
 const edge=y.line(u),bound=dir*(edge-u.x);a(bound>0);a(!y.aim(u,0,false));
 let landed=false;
 for(let i=0;i<Math.ceil(1/(speed*dt))+2;i++){
   const prev=u.x;y.move(u,dir*speed*dt);steps++;
   a(dir*(u.x-prev)>=-1e-10);a(dir*(u.x-edge)<=1e-9);
   if(y.aim(u,0,false)){landed=true;break;}
 }
 a(landed);near(u.x,edge);a(y.lockAim(u,0,false));
 for(let i=0;i<60;i++){y.hold(u,dt);y.move(u,dir*speed*dt);near(u.x,edge);a(y.aim(u,0,false));steps++;}
 // Both resolutions map the identical logical stop to the correct mirrored foot anchor.
 for(const w of [740,800]){const project=x=>w*(.08+.84*x);const oldEdge=team==='ally'?1-[.1207,.0925,.0646][lane]:[.1207,.0925,.0646][lane];near(dir*(project(oldEdge)-project(edge)),w*.84*.015);near(project(edge)+project(1-edge),w);}
 hp[lane]=0;a(!y.aim(u,0,false));a(!y.lockAim(u,0,false));
 for(let i=0;i<10;i++){y.move(u,dir*speed*dt);steps++;}
 a(dir*(u.x-edge)>0);cleared++;sequences++;
}
console.log(JSON.stringify({tests,parity,legacy,sequences,steps,cleared,scope:'extracted actual functions, fixed-step incremental movement and hold; synthetic HP and mock dependencies; no full match or image'}));
