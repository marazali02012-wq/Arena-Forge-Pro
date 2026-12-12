'use strict';
// Exact RC1.2 source-only probe: not a browser, tick loop, or visual acceptance.
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict'),crypto=require('node:crypto');
const src=fs.readFileSync(process.argv[2],'utf8');
const hash=crypto.createHash('sha256').update(src).digest('hex');
assert.equal(hash,'40c5bc0017bde06d0f73fe704282cc500dd4f326236685a88f81dd2e55e6888e');
function between(a,b){const i=src.indexOf(a),j=src.indexOf(b,i+a.length);assert(i>=0&&j>i,a);return src.slice(i,j);}
function fn(n){const a='function '+n+'(';const i=src.indexOf(a);assert(i>=0,n);const first=src.slice(i,src.indexOf('\n',i));return first.endsWith('}')?first:src.slice(i,src.indexOf('\n}',i)+2);}
const names=['af290Unit','af290BasicReady','af290CancelBasic','unitAttackRange','af34033IsCloseCombat','af34052StrikeRange','afHeroicSpecialClearance','afHeroicOrdinaryMelee','af310MeleeClearance','requiredUnitGap','moveUnitWithSpacing','af264Type','af264Hidden','af264Buried','af264Rooted','afp179IsBuried','af264Targetable','af285Hittable','af285ValidTarget','af34055CanCrowdPortal','af34055PortalAttackers','af305Line'];
// All fixtures are catalog cards, so legacy art, gun, and squad lookups are not exercised.
// Squad count is immaterial to the movement/range functions here. Portal/guild and hidden state use real functions.
const ctx=vm.createContext({console,window:{},W:740,H:360,gameMode:'arena',elapsed:1,units:[],af214MemberCount:()=>1,afpGuildRun:()=>false,AF264:{assassin:'af37_golge_suikastci',earth:'afn_toprak_yarici'},AF305_PORTAL_LINE:[.1207,.0925,.0646]});
vm.runInContext(between('const AF290_ROLES=','function af290Unit(')+names.map(fn).join('\n')+'\n globalThis.cards=AF290_CARDS;',ctx);
const cards=Object.values(ctx.cards),melee=cards.filter(c=>c.delivery==='melee'&&!c.id.includes('alize'));
let count=0;const groups={};const failures=[];
function check(group,ok,details){count++;groups[group]??={pass:0,fail:0};groups[group][ok?'pass':'fail']++;if(!ok&&failures.length<50)failures.push({group,...details});}
function unit(c,team,lane,x,extra={}){return {heroType:c.id,isHero:true,team,lane,x,hp:c.maxHp,attackPeriod:c.period,cd:0,...extra};}
for(const W of [740,800])for(const lane of [0,1,2])for(const team of ['ally','enemy']){
 ctx.W=W;const d=team==='ally'?1:-1,opp=team==='ally'?'enemy':'ally';
 for(const a of melee)for(const b of melee){
  const u=unit(a,team,lane,.5-d*.12),v=unit(b,opp,lane,.5+d*.12);ctx.units=[u,v];ctx.gameMode='arena';
  const clearance=ctx.af310MeleeClearance(u,v),range=ctx.unitAttackRange(u);
  // Several bounded movement steps; stationary enemy, no attack or tick executed.
  for(let i=0;i<50;i++)ctx.moveUnitWithSpacing(u,d*.008);
  const dist=d*(v.x-u.x);check('ordinary melee approach',dist>=clearance-1e-9&&dist<=range+1e-9&&dist>0,{W,lane,team,a:a.id,b:b.id,dist,range,clearance});
 }
 for(const a of cards){
  ctx.gameMode='arena';let u=unit(a,team,lane,.4),v=unit(a,team,lane,.4+d*.13);ctx.units=[u,v];
  const gap=ctx.requiredUnitGap(u,v,lane);for(let i=0;i<50;i++)ctx.moveUnitWithSpacing(u,d*.005);
  const dist=d*(v.x-u.x);check('friendly spacing without bypass',dist>=gap-1e-9,{W,lane,team,a:a.id,dist,gap});
  u=unit(a,team,lane,.5);v=unit(a,opp,lane,.5+d*.01);ctx.units=[u,v];
  for(const [name,mutate,expected] of [['live',()=>{},true],['dead',()=>v.hp=0,false],['other lane',()=>v.lane=(lane+1)%3,false],['same team',()=>v.team=team,false],['removed',()=>ctx.units=[u],false],['buried',()=>v._afp179Buried=true,false],['hidden',()=>v._af285AirUntil=2,false],['captive',()=>v._afp177CaptiveBy={},false],['out of reach',()=>v.x=.5+d*.25,false]]){
   v=unit(a,opp,lane,.5+d*.01);ctx.units=[u,v];mutate();check('special target guard',ctx.af285ValidTarget(u,v,.10)===expected,{W,lane,team,a:a.id,name});
  }
  ctx.elapsed=1;u=unit(a,team,lane,.5);v=unit(a,opp,lane,.5+d*.01);const v2=unit(a,opp,lane,.5+d*.02);ctx.units=[u,v,v2];
  const ready1=ctx.af290BasicReady(u,v);u.cd=0;const switched=ctx.af290BasicReady(u,v2);u.cd=0;const ready2=ctx.af290BasicReady(u,v2);
  check('basic attack windup target switch',ready1===false&&switched===false&&ready2===true,{W,lane,team,a:a.id,ready1,switched,ready2});
 }
}
const report={hash,catalogCards:cards.length,ordinaryMeleeCards:melee.length,widths:[740,800],height:360,count,groups,failures,scope:'isolated source functions; stationary target, controlled fixtures, no browser, animation, full battle, network or FPS'};console.log(JSON.stringify(report,null,2));if(Object.values(groups).some(g=>g.fail))process.exitCode=1;
