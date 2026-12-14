'use strict';
const fs=require('node:fs'),vm=require('node:vm'),a=require('node:assert/strict'),sha=b=>require('node:crypto').createHash('sha256').update(b).digest('hex');
const pins=['4ca74fced840c49d96077627ee0d41ec8e40224af8396222debe464548305337','69df2649c6056eab1e7aadd7f5a8b43ad370a57b5bfaaf516c90761c0b1da6b3','35ebb6a9a465aabe3f062fb00fbceb32c11d3098cb1a628bd27c5ec83798403b'];
const [old,trial,ref]=process.argv.slice(2).map((p,i)=>{const raw=fs.readFileSync(p);a.equal(sha(raw),pins[i]);return raw.toString()});
const ID='afn_bulut_dalgici';
function cut(s,x,y,tail=0){const i=s.indexOf(x),j=s.indexOf(y,i+x.length);a(i>=0&&j>i,x);return s.slice(i,j+tail)}
const proj=cut(ref,'function viewFor(i)','\n }',3);a.equal(proj,cut(old,'function viewFor(i)','\n }',3));a.equal(proj,cut(trial,'function viewFor(i)','\n }',3));
// Exact duel/referee.cjs conversion rules, scoped to viewFor. Four seat projection is unchanged.
const duel=proj.replace('if(i<=2){','if(i===1){').replace(/     const b=v.colossus;[\s\S]*?\[b.score.enemy,b.score.ally\];/,'');
a(!duel.includes('const b=v.colossus'));
function get(s){const c=(x,y,n=0)=>cut(s,x,y,n),fn=n=>c('function '+n+'(','\n}',2),line=n=>c('function '+n+'(','\n');
 const decl=c('const afM06LandCast=new WeakMap();','// Only new 49 minions.');
 const atlas=c('function afBulkDrawAtlas(','\n function preload(');
 const send='function send(){'+c('createOnlineSnapshot:function(){','    const shellShots=').slice('createOnlineSnapshot:function(){'.length)+'\n return list; }';
 const receive='function receive(snapshot,sequence){'+c('applyOnlineSnapshot:function(snapshot,sequence){','    /* Remove prediction immediately').slice('applyOnlineSnapshot:function(snapshot,sequence){'.length)+'\n units=mirrored;ctx.lastAppliedSnapshot=seq;return true;}';
 const real=[fn('af285Def'),line('af285Dir'),c('function af285Phase(','function af285Death('),fn('af285ValidTarget'),fn('af285Advance'),fn('af285CastDash'),fn('af285Dmg'),fn('af285Effect'),c('function af285Begin(u','function af285ResetBattleEffects('),c('function af285Step(','/* ---- gövde pozu'),c('AF285_DEFS.afn_bulut_dalgici={','\n};',3)].join('\n');
 return new vm.Script([decl,atlas,send,receive,real,'({send,receive,draw:afBulkDrawAtlas,step:af285Step})'].join('\n'));
}
const scripts=[get(old),get(trial)];
function env(script,w){const context={active:true,authority:false,matchId:'QA',lastAppliedSnapshot:0},noop=()=>{};const E={units:[],elapsed:1,AF264:{poison:'poison'},window:{__AFPOnlineContext:context},af330Uid:u=>u.uid,afBulkAtlases:{[ID]:{m:6,cell:136,normal:[9,15],phases:[[24,6],[30,11],[41,7]]}},afBulkAtlasGet:()=>({naturalWidth:1088,naturalHeight:816}),ready:()=>true,afV318AtlasBounds:{[ID]:{base:0,height:100,bounds:Array.from({length:48},()=>[0,0,100,100])}},laneX:x=>w*x,AF285_DEFS:{},AF285_IDLE:0,AF285_WIND:1,AF285_CAST:2,AF285_REC:3,AF285_LATER:[],af285Fx:[],af285Scan:0,playing:true,gameMode:'arena',af285Sim:()=>true,af285PoolStep:noop,af285PullStep:noop,af285ClockStep:noop,af264Type:u=>u.heroType,af264Targetable:u=>u.hp>0&&!u._afp177CaptiveBy,af264Hidden:u=>!!u.hidden,af264Buried:u=>!!u.buried,afp179IsBuried:()=>false,af291Observe:(u,f)=>f(),af285Stat:noop,af291Effect:noop,af291EffectSource:null,af285Emit:noop,af222Ok:()=>false,requiredUnitGap:()=>.035,console:{warn(...args){throw Error(args.join(' '))}},af327DealDamage:(v,d)=>{if(v.immune)return 0;const n=Math.min(d,v.absorb||0);v.absorb=(v.absorb||0)-n;const done=Math.min(v.hp,d-n);v.hp-=done;return done;}};const api=script.runInNewContext(E);return {api,E,context};}
const plain=x=>JSON.parse(JSON.stringify(x));const strip=x=>{const y=plain(x);for(const u of y)delete u.afM06LandSeq;return y};
function project(source,snapshot,seat){const seats=[null,...Array.from({length:4},()=>({gold:8,energyCap:10,hand:[1],cards:{1:{id:1}}}))];return plain(vm.runInNewContext(source+'\nviewFor(seat)',{seats,snapshot,seat,structuredClone}).snapshot)}
let cases=0,correct=0,negative=0,legacy=0;const rec=[41,42,43,44,45,46,47],none=Array(7).fill(null);
for(const w of [740,800])for(const lane of [0,1,2])for(const team of ['ally','enemy'])for(const [mode,projection,seats] of [['duel',duel,[1,2]],['four',proj,[1,2,3,4]]])for(const seat of seats)for(const state of ['hit','partial','shield','immune','dead','hidden','removed','cancel','range','legacy']){
 const run=(script,i)=>{const H=env(script,w),F=env(script,w);H.context.authority=true;const dir=team==='ally'?1:-1;const u={uid:1,heroType:ID,team,lane,x:.5-dir*.12,hp:100,maxHp:100,atk:20,speed:.1*dir,facingDir:dir,isRoster:true,_af285R:0,_af285S:0,_af285N:0};const v={uid:2,heroType:'other',team:team==='ally'?'enemy':'ally',lane,x:.5,hp:100,maxHp:100,absorb:state==='shield'?100:state==='partial'?5:0};H.E.units=[u,v];
  const tick=t=>{H.E.elapsed=t;H.api.step(.1)};tick(1);a.equal(u._af285S,1);tick(1.33);a.equal(u._af285S,2);
  if(state==='shield')v.absorb=100;if(state==='immune')v.immune=true;if(state==='dead')v.hp=0;if(state==='hidden')v.hidden=true;if(state==='removed')H.E.units=[u];if(state==='range')v.x=.5+dir*.4;
  if(state==='cancel'){u.hp=0;tick(1.92);a.equal(u._af285S,0);return {mechanics:[u.hp,v.hp,u.x,u._af285S],frames:none,units:strip(H.api.send())};}
  tick(1.92);a.equal(u._af285S,3);a.equal(u._af285N,1);const t0=u._af285A;
  const units=plain(H.api.send());if(state==='legacy')for(const x of units)delete x.afM06LandSeq;
  const snapshot={matchId:'QA',snapshotSeq:1,elapsed:t0+.03,units,colossus:{x:.5,control:0,owner:null,score:{ally:0,enemy:0}},allyPortalHp:100,enemyPortalHp:90};const wire=project(projection,snapshot,seat);a.equal(F.api.receive(wire,1),true);const r=F.E.units.find(x=>x.uid===u.uid);a(r);
  const left=mode==='duel'?seat===1:seat<=2;a.equal(r.team,left?team:team==='ally'?'enemy':'ally');a(Math.abs(r.x-(left?u.x:1-u.x))<1e-10);
  const frames=Array.from({length:7},(_,k)=>F.api.draw(r,t0+(k+.5)*.30/7,-1,0,false)?.frame??null);
  // Missing receipt in the next ordinary snapshot must clear the visual claim.
  tick(t0+.31);const after=project(projection,{...snapshot,units:plain(H.api.send()),snapshotSeq:2,elapsed:t0+.31},seat);a.equal(F.api.receive(after,2),true);const r2=F.E.units.find(x=>x.uid===u.uid);a.equal(r2._af285S,0);
  return {mechanics:[u.hp,v.hp,u.x,u._af285S],frames,units:strip(units)};
 };
 const x=run(scripts[0],0),y=run(scripts[1],1);a.deepEqual(x.mechanics,y.mechanics);a.deepEqual(x.units,y.units);a.deepEqual(x.frames,none);if(['hit','partial'].includes(state)){a.deepEqual(y.frames,rec);correct++}else{a.deepEqual(y.frames,none);negative++;if(state==='legacy')legacy++}cases++;
}
console.log(JSON.stringify({cases,correct,negative,legacy,scope:'pinned source lifecycle, mock damage, actual pinned 4-seat projection and duel transformation, JSON and receiver selector; no network socket, deployed server, native or device'}));
