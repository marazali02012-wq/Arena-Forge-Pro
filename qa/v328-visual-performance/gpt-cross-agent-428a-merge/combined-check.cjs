'use strict';
// Private local source only; no game HTML or art in this verifier.
const fs=require('node:fs'),crypto=require('node:crypto'),a=require('node:assert/strict'),vm=require('node:vm');
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const pins=['c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743','e7621be790204766217100420deb7af8d6e320f15819b111ba6180aaaf87f6e6','4f9539d01daa7c4677de4b3acbdd00076fd63fffda1a4effef8790027052d7f6','428a859faf92c3f42215a08f39f65d92d642e643381e201e518c2542981aa171'];
const [r4,prior,next,dot]=process.argv.slice(2).map((p,i)=>{const b=fs.readFileSync(p);a.equal(sha(b),pins[i]);return b.toString('utf8')});
const cut=(s,x,y)=>{const i=s.indexOf(x),j=s.indexOf(y,i+x.length);a(i>=0&&j>i,x);return s.slice(i,j)};
const blocks=[['const AF290_ROLES=','function af290BasicReady'],['const AF59_SELECTED_IDS=','const AF273_RARITY='],['var AF332_SPELLS={','var AF332_CLS_ICON='],['const HERO_SPELLS={','function secondarySpell()'],['function af310DamageHudFloor','function af311UsesGrave'],['function af310DenseCaptionSlot','function af310DrawShadowCaptions'],['function af311UsesGrave','function af316DepthOrdinary'],['function af317GraveClusters','function af360DrawDeploymentBoundaries'],['function afp286FallenInfo','const AFPRaidSpiderWalkAtlasDataV36052='],['function attack(u,target){','function af323ApplyHit(u,target,damage,ambush=false){'],['function af323UpdateShots(){','function af334CanRetainRangeTarget'],['function af267CanSim(){','function af267Friends'],['function af327DealDamage(tgt,amount,o){','function af264HealAmount'],[' const HERO_PALETTES=[',' function heroReward(stage)']];
for(const [x,y] of blocks){a.equal(cut(next,x,y),cut(r4,x,y),x);a.equal(cut(next,x,y),cut(prior,x,y),x);}
function selector(s){return new vm.Script(cut(s,'function af264Hidden(u)','function af264Rooted(u)')+'\n'+cut(s,'function afp179IsBuried(u)','function afp179Step(')+'\n'+cut(s,'const followFlask=','\n')+'\n!!followFlask;');}
const [before,after,ref]=[prior,next,dot].map(selector);let m46cases=0,m46fixed=0;
const faults=['normal','friendly','wrong-lane','dead','outside','removed','captive','captive-timer','buried179','buried264','tunnel-earth','airborne','stealth','expired-captivity','expired-tunnel','expired-stealth'];
for(const team of ['ally','enemy'])for(const lane of [0,1,2])for(const playing of [true,false])for(const fault of faults){
 const foe=team==='ally'?'enemy':'ally',elapsed=10,f={team,lane,x0:.5},victim={team:foe,lane,x:.505,hp:100,heroType:'ordinary'},units=[victim];
 switch(fault){case 'friendly':victim.team=team;break;case 'wrong-lane':victim.lane=(lane+1)%3;break;case 'dead':victim.hp=0;break;case 'outside':victim.x=.6;break;case 'removed':units.length=0;break;case 'captive':victim._afp177CaptiveBy={};break;case 'captive-timer':victim._afp177CaptiveUntil=11;break;case 'buried179':victim._afp179Buried=true;break;case 'buried264':victim._af285TunnelUntil=11;break;case 'tunnel-earth':victim.heroType='earth';victim._af264TunnelEnd=11;break;case 'airborne':victim._af285AirUntil=11;break;case 'stealth':victim.heroType='assassin';victim._af264Stealth=11;break;case 'expired-captivity':victim._afp177CaptiveUntil=10;break;case 'expired-tunnel':victim._af285TunnelUntil=10;break;case 'expired-stealth':victim.heroType='assassin';victim._af264Stealth=10;break;}
 const env={f,victim,units,elapsed,playing,AF264:{assassin:'assassin',earth:'earth'},af264Type:u=>u.heroType};
 const [o,n,d]=[before,after,ref].map(s=>s.runInNewContext({...env}));
 const basic=!['friendly','wrong-lane','dead','outside','removed'].includes(fault),concealed=['captive','captive-timer','buried179','buried264','tunnel-earth'].includes(fault)||(['airborne','stealth'].includes(fault)&&playing&&foe==='enemy');
 a.equal(o,basic);a.equal(n,basic&&!concealed);a.equal(n,d);m46fixed+=+(o!==n);m46cases++;
}
a.equal(m46cases,192);a.equal(m46fixed,66);
// Use real specialized draw/geometry and FL math, not a substitute animation.
function extract(s){const c=(x,y)=>cut(s,x,y);const line=x=>s.match(new RegExp(x+'(\\[\\[.*?\\]\\])'))[0]+';';const draw=c('function draw(u, ctx, now, x, y, px) {','\n\n function drawFallen');const af=c('function afA08Draw(u,ctx,','\n}')+'\n}';const fl=c('const afFL=','\n function draw(u, ctx, now, x, y, px)'),i=fl.indexOf('function afFLOffset(');const common=[c('const geometry=','\n const frames = 8;'),fl.slice(0,fl.indexOf('\n }',i)+3),'const '+line('afA08Boxes='),'const '+line('afA08Sockets='),af].join('\n');return new vm.Script(common+'\n'+draw);}
const scripts=[prior,next,dot].map(extract);
function run(script,w,d,lane,mode,extra,off){
 let paint=[];const noop=()=>{},ctx={globalAlpha:1,save:noop,restore:noop,translate:(...x)=>paint.push(x),scale:(...x)=>paint.push(x),drawImage:(_,...x)=>paint.push(x)};
 const u={heroType:'afn_zincir_kiran',x:.49,lane,hp:100,team:d===1?'ally':'enemy',facingDir:d},window={__AF285Pose:u=>u._af285S?{state:'attack',frame:4}:null};
 const c={window,frames:8,motion:new WeakMap(),has:()=>true,preload:noop,afA08Preload:noop,afA08Image:{},ready:()=>true,afBulkDrawAtlas:()=>null,afBulkExtraPose:()=>null,drawFrame(){throw Error('fallback')}};
 vm.createContext(c);script.runInContext(c);
 const snap=(t,x=0,px=48,ww=w)=>{paint=[];const out=c.draw(u,ctx,t,u.x*ww+d*x,100+lane*60,px);return {out:JSON.parse(JSON.stringify(out)),paint};};
 snap(1);u.x+=d*.005;snap(1.016);u.x+=d*.008;
 if(mode==='special'||mode==='walkToSpecial'){u._af285S=2;u._af285A=1.02;u._af285B=1.4;u._af285C={done:true};}
 if(mode==='normal')u._afA08ContactAt=1.025;
 if(mode==='hurt')u.hp-=10;
 if(mode==='wind'){u._af290WindAt=1.025;u._af290WindEnd=1.3;}
 if(mode==='idle')u.x-=d*.008;
 const first=snap(1.032);let same=null;
 if(extra==='same')same=snap(1.032);
 if(extra==='alt')snap(1.032,off,52,w===740?800:740);
 if(extra==='altThenSame'){snap(1.032,off,52,w===740?800:740);same=snap(1.032);}
 u.x+=d*.007;const after=snap(1.048);u.x+=d*.007;const later=snap(1.064);
 return {first,after,later,world:JSON.stringify(u),same};
}
let m59cases=0,m59fail=0,m59dotfail=0,m59priorfail=0;const samples=[];
const eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
for(const w of [740,800])for(const d of [-1,1])for(const l of [0,1,2])for(const mode of ['idle','walk','hurt','normal','wind','special','walkToSpecial'])for(const off of [-80,-10,0,10,80]){
 const base=scripts.map(s=>run(s,w,d,l,mode,'none',off));
 a.deepEqual(base[0],base[1],'no-projection prior parity');
 const failures=[false,false,false];
 for(const op of ['same','alt','altThenSame'])for(let i=0;i<scripts.length;i++){
  const r=run(scripts[i],w,d,l,mode,op,off);const same=r.same;delete r.same;const b={...base[i]};delete b.same;
  if(!eq(r,b)||(same!==null&&!eq(same,b.first)))failures[i]=true;
 }
 m59priorfail+=+failures[0];m59fail+=+failures[1];m59dotfail+=+failures[2];if(failures[1]&&samples.length<4)samples.push({w,d,l,mode,off});m59cases++;
}
a.equal(m59cases,420);a.equal(m59fail,m59priorfail,'no new shared M59 regression');a.equal(m59dotfail,0,'Dot reference fixture should pass');
console.log(JSON.stringify({pins,protectedBlocks:blocks.length,m46cases,m46fixed,m59cases,m59priorfail,m59fail,m59dotfail,samples,scope:'Exact private sources; protected bytes and isolated VM with mocked Canvas, not full match or C55 FPS'},null,2));
if(m59fail)process.exitCode=2;
