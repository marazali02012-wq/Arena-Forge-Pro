'use strict';
const fs=require('fs'),vm=require('vm'),a=require('assert/strict'),sha=b=>require('crypto').createHash('sha256').update(b).digest('hex');
const raw=process.argv.slice(2).map(p=>fs.readFileSync(p));a.deepEqual(raw.map(sha),['b44c6ebe2c55a027b6bb153d0ab501fc3ec04a97810eb06ee26748fc79568c1e','4f4d1a7d9e0ddc23727419274d5de006d20a8d5cea571d2b98cc3a150688d353']);
const cut=(s,x,y)=>{const i=s.indexOf(x),j=s.indexOf(y,i+x.length);a(i>=0&&j>i,x);return s.slice(i,j)};
function fn(s,n){const i=s.indexOf('function '+n+'('),j=s.indexOf('\n',i);a(i>=0,n);const l=s.slice(i,j);return l.split('{').length===l.split('}').length?l:cut(s,'function '+n+'(','\n}')+'\n}';}
const ids=['af37_dovus_ustasi','af37_alev_muhafizi','af37_lav_golemi'];
const codes=raw.map(b=>{const s=b.toString(),map=s.match(/af37_lav_golemi:\s*\[\{s:24,[^\n]+/)[0].replace(/,$/,'');return [...'af285Dir af285Foes af285Front af285Hittable af285ValidTarget af285Pushable af285Bite afp177Release af285Busy af285PoseOf af285Ease af285At af285Pos af285Draw af285Emit af285LibEmit af285Effect af285PoolStep af285NetFx af285ApplyNetFx afM37ShotLive af285Knock af285Delay afp298Emit'.split(' ').map(n=>fn(s,n)), 'const afM28PoolByCast=new WeakMap();const afM37ShotOwner=new WeakMap();'+(s.includes('const afM28PoolSheet=')?'const afM28PoolSheet=new WeakMap();':''),...ids.map(n=>cut(s,'AF285_DEFS.'+n+'={','\n};')+'\n};'),'const AFP298_MAP={'+map+'};',cut(s,'AF285_CUE.ember_gather=function','\n};')+'\n};',cut(s,'AF285_VFX.lib=function','\n};')+'\n};',cut(s,'AF285_VFX.sheetfx = function','\n};')+'\n};'].join('\n')});
const no=()=>{},f=()=>false,clone=x=>JSON.parse(JSON.stringify(x));
function host(code,w,l,d,kind){const team=d===1?'ally':'enemy',u={uid:1,heroType:kind,team,lane:l,hp:100,maxHp:100,atk:20,x:.5},t={uid:2,team:d===1?'enemy':'ally',lane:l,hp:100,maxHp:100,atk:10,x:.5+d*.05,_afTgt:u},units=[u,t],frames=[],damage=[],burn=[],push=[],delay=[],draws=[];
 const ctx={save:no,restore:no,createRadialGradient:()=>({addColorStop:no}),beginPath:no,arc:no,ellipse:no,stroke:no,fill:no,translate:(...q)=>draws.push(q),scale:no,drawImage:(_,...q)=>draws.push(q),globalAlpha:1};
 const E={elapsed:1,units,AF285_DEFS:{},AF285_CUE:{},AF285_VFX:{},AF285_WIND:1,AF285_CAST:2,AF285_REC:3,AF285_POOLS:[],AF285_LIBKEYS:['fx_fire_shield'],af285Fx:[],af285FxSeq:0,LOW_POWER_DEVICE:false,playing:true,AF310_CLOUD:'cloud',AF310_EARTH:'earth',AFP298_META:{},afp298Img:()=>({naturalWidth:400,naturalHeight:400}),afM58Kind:'afn_gece_yirticisi',afM49Kind:'afn_firtina_baglayici',afM49RootGlyphs:new WeakMap(),afM53PostImpactOwners:new WeakMap(),afM42ContactOwner:new WeakMap(),afM46FlaskOwners:new WeakMap(),afM22BreakOwners:new WeakMap(),afM14CounterOwners:new WeakMap(),afM51HealFxOwner:new WeakMap(),afM43HolyOwners:new WeakMap(),afA02VineVictims:new WeakMap(),af310RamLabelOwners:new WeakMap(),afA09GlyphFX:new WeakMap(),af310DenseCaptionRects:[],af310DenseCaptionPins:new WeakSet(),af310RamCaptionRects:[],af310BoneCaptionRects:[],af310ShadowCaptions:[],af310ShadowBadges:[],afBulkFx4Draws:[],ctx,
 laneX:x=>w*(.08+.84*x),laneY:i=>110+65*i,af320PxFor:()=>48,af285Lite:()=>false,afBulkDrawProps:no,af310CloudBurst:f,af264Targetable:q=>q.hp>0&&!q._afp177CaptiveBy,af264Buried:f,af264Hidden:f,afp179IsBuried:f,af323IsShooter:q=>!!q.shooter,unitAttackRange:()=>.08,af330Uid:q=>q.uid,afM58Hit:no,afM58Hold:no,burst:no,af285Dmg:(s,q,n)=>{if(q.immuneUntil> E.elapsed)return 0;const v=Math.min(q.hp,n);q.hp-=v;damage.push([s.uid,q.uid,v]);return v},af285Burn:(s,q,n,d)=>burn.push([q.uid,n,d]),af327Push:(q,n,team)=>{q.x+=n*(team==='ally'?1:-1);push.push([q.uid,n])},af267DelayAttack:(q,n)=>delay.push([q.uid,n]),af285FxFrame:(...q)=>frames.push(q)};
 vm.createContext(E);vm.runInContext(code,E);E.AF285_VFX.lava_pool=no;E.AF285_VFX.control=no;const D=E.AF285_DEFS[kind];const paint=()=>{frames.length=0;draws.length=0;E.af285Draw();return clone(frames)};return {E,u,t,units,D,paint,damage,burn,push,delay,draws,frames};}
function pool(code,w,l,d,low,mode){
 const {E,u,t,units,D,damage,draws,paint}=host(code,w,l,d,ids[2]);E.LOW_POWER_DEVICE=low;
 const cap=low?20:40;
 if(mode==='full')for(let i=0;i<8;i++)E.AF285_POOLS.push({source:u,lane:l,x:.1,next:20,end:30});
 if(mode==='dead-target')t.hp=0;
 const c={t,x:t.x,lane:l};D.impact(u,c);E.afp298Emit(u,c,'impact');
 const sheet=E.af285Fx.find(q=>q.k==='sheetfx'),valid=!['full','dead-target'].includes(mode);a.equal(!!sheet,valid);
 let expected=null,expected2=null,at=[];if(valid){const p=E.AF285_POOLS[0];a.equal(sheet.x0,p.x);a.equal(sheet.lane,p.lane);E.elapsed=1.25;paint();a.equal(draws.length,2);expected=clone(draws);}
 if(mode==='two'){const c2={t,x:t.x,lane:l};D.impact(u,c2);E.afp298Emit(u,c2,'impact');a.equal(E.AF285_POOLS.length,2);paint();a.equal(draws.length,4);expected2=clone(draws);}
 if(['evicted','two','caster-dead','expired','reset','moved','peer'].includes(mode)){for(let i=0;i<cap;i++)E.af285Emit('control',u,{x0:i/100,life:5});a.equal(E.af285Fx.length,cap);a(!E.af285Fx.includes(sheet));}
 if(mode==='caster-dead'){u.hp=0;units.shift();}if(mode==='moved'){u.lane=(l+1)%3;t.x+=d*.15;}if(mode==='expired')E.elapsed=4;if(mode==='reset')E.AF285_POOLS.length=0;
 if(mode==='peer'){E.AF285_POOLS.length=0;const q={...sheet};E.af285Fx=[q];}
 const prior=clone(E.af285Fx),wire=clone(E.af285NetFx());paint();at=clone(draws);a.deepEqual(clone(E.af285Fx),prior);a.deepEqual(clone(E.af285NetFx()),wire);
 E.af285PoolStep();const state=clone({damage,hp:t.hp,queue:E.af285Fx,pools:E.AF285_POOLS.map(p=>[p.lane,p.x,p.next,p.end]),wire});return {at,expected,expected2,state};
}
let cases=0,fixed=0;for(const w of [740,800])for(const l of [0,1,2])for(const d of [-1,1])for(const low of [false,true])for(const mode of ['live','evicted','two','caster-dead','expired','reset','moved','peer','full','dead-target']){
 const [o,n]=codes.map(c=>pool(c,w,l,d,low,mode));a.deepEqual(o.state,n.state);a.deepEqual(o.expected,n.expected);
 if(['evicted','two','caster-dead','moved'].includes(mode)){a.equal(o.at.length,0);a.deepEqual(n.at,mode==='two'?n.expected2:n.expected);fixed++;}else a.deepEqual(o,n);
 cases++;
}console.log(JSON.stringify({cases,fixed,controls:cases-fixed,scope:'actual pool creation and tick, atlas emission and drawing, queue eviction and NetFx parity; scripted state and mock damage/Canvas'}));
