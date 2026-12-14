'use strict';
// Source-level differential; mock drawing backend, actual R4 draw/depth functions.
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const {patch,ANCHOR}=require('./remove-unused-depth-scan.cjs');
const raw=fs.readFileSync(process.argv[2]),a=raw.toString('utf8'),b=patch(raw).toString('utf8');
function one(name){
 const prefix='function '+name+'(',i=a.indexOf(prefix);assert(i>=0&&a.indexOf(prefix,i+1)<0,name);
 const line=a.slice(i,a.indexOf('\n',i));if(line.endsWith('}'))return line;
 return a.slice(i,a.indexOf('\n}',i)+2);
}
function draw(s){const i=s.indexOf('function draw(dt=1/60){const af321T0=performance.now();');return s.slice(i,s.indexOf('/* v3.78.11: render-only safety net.',i));}
const defs=['af316DepthOrdinary','af316DepthCuts','af264Type','af264Hidden','af264Buried','afp179IsBuried','af320Resolve','af320Class','afHeroArtSource','af290Unit','af267ArtBulk','af320SceneScale','af320PxFor','af320BodyPx','laneX','laneY'].map(one).join('\n');
const stubs=['drawBackground','drawAFPortalAnim','afp295DrawLive','af360DrawDeploymentBoundaries','afV310RealSpellsBegin','af332DrawZones','drawAmbientEffects','afp295DrawGroundShadows','drawFallenUnits','af316FlushLaneDepth','af334DrawBarrier','drawHero','afBattleDrawGhost','af320PrepareHudOffsets','af321Flush','afBattleDrawGhostDirectArt','afBattleDrawGhostMarker','af321DrawTrails','af321DrawProjectiles','afV310SoulLayers','afV310ChainLayer','af327DrawFx','af222DrawProcs','af332DrawFxExtra','af285Draw','af328DrawTeamMarks','af316DrawGraves','afG18DrawDeploymentLabels','af320DrawHud','af310DrawShadowCaptions','afp296Preload','afp296Audit','drawShots','drawCombatTexts','drawParticles','af321PerfSample','resize'];
function run(code,count,mode,scene,width){
 const units=Array.from({length:count},(_,i)=>({uid:i,heroType:i%2?'new':'rig',team:i%2?'enemy':'ally',lane:Math.floor(i/2)%3,x:i%2?.85:.15,hp:100,isRoster:true}));
 if(scene==='mixed'){for(let i=0;i<count;i+=7)units[i]._afp177CaptiveBy=1;for(let i=3;i<count;i+=11)units[i].isBarrier=true;for(let i=6;i<count;i+=13)units[i].hp=0;}
 if(scene==='boss')Object.assign(units[count-1],{isBoss:true,enemyType:'boss',team:'enemy'});
 if(scene==='near')units.forEach(u=>u.x=.5);
 const trace=[];const fn=(name)=>(...args)=>{trace.push([name,...args.map(x=>Array.isArray(x)?x.map(u=>u.uid):x&&typeof x==='object'?x.uid??null:x)]);};
 const ctx={units,W:width,H:360,elapsed:1,gameMode:scene==='boss'?'boss':'tower',playing:true,LOW_POWER_DEVICE:false,af321Mode:mode,af3711ResizePending:false,af321Band:[0,0],af382DecorFrame:0,eventFlash:0,profile:{arena:'forest'},afV320HealthRects:[],afV320CaptionRects:[],AF321:{begin:fn('AF321.begin')},AFX:{draw:fn('AFX.draw')},window:{AFNewMinions:{has:t=>t==='new'}},performance:{now:()=>1},af304LaneDY:x=>x,af34034MeleeFlankOffset:()=>0,AF264:{assassin:'assassin',earth:'earth'},AF320_CLASSES:{hero:{h:110},soldier:{h:80},boss:{h:140}},AF320_LANE_SCALE:[1,1,1],AF292_BODY_HEIGHT:.154,AF290_CARDS:{rig:{renderScale:1.6},new:{renderScale:.7}},AF320_BULK:{},AF320_ALLY_SOLDIER_SPRITE:'rig',AF320_ENEMY_SPRITE:{},AF3401_TEMP_ART_REMOVED:new Set(),AF_HERO_ART_FALLBACK:{},HERO_PORTRAITS:{rig:'x',new:'x'},af310DragonLayout:null,AF_LANE_CENTERS:[.315,.5,.685]};
 for(const name of stubs)ctx[name]=fn(name);
 vm.createContext(ctx);
 vm.runInContext(defs+`\nlet scans=0,resolves=0;const oldDepth=af316DepthCuts,oldResolve=af320Resolve;af316DepthCuts=function(...a){scans++;return oldDepth(...a);};af320Resolve=function(...a){resolves++;return oldResolve(...a);};\n`+draw(code)+'\ndraw();globalThis.metrics={scans,resolves};',ctx);
 return {trace,units,metrics:ctx.metrics};
}
let cases=0;const summary=[];
for(const width of [740,800])for(const count of [10,20,30,50])for(const mode of ['gl','2d'])for(const scene of ['far','near','mixed','boss']){
 const x=run(a,count,mode,scene,width),y=run(b,count,mode,scene,width);
 assert.deepEqual(x.trace,y.trace);assert.deepEqual(x.units,y.units);assert.equal(x.metrics.scans,1);assert.equal(y.metrics.scans,0);assert.equal(y.metrics.resolves,0);
 if(mode==='gl'&&scene==='far'&&width===800)summary.push({count,removedResolveCalls:x.metrics.resolves});
 cases++;
}
assert.throws(()=>patch(Buffer.from('bad')));assert.throws(()=>patch(Buffer.from(b)));
console.log(JSON.stringify({cases,invalidInputRejected:2,summary,scope:'exact source draw and depth helpers with mock renderer; no pixel/FPS test'}));
