'use strict';
const fs=require('fs'),vm=require('vm'),a=require('assert/strict'),sha=b=>require('crypto').createHash('sha256').update(b).digest('hex');
const raw=process.argv.slice(2).map(p=>fs.readFileSync(p));a.deepEqual(raw.map(sha),['cf1fcd0d0623078b26b55b88be6a8a02b296aad0debcd92d31f967070044f944','b6a2d0da5e45dc691386665844347761f42b55096ebb28569f2400eedf3e60ef']);
const cut=(s,x,y)=>{const i=s.indexOf(x),j=s.indexOf(y,i+x.length);a(i>=0&&j>i,x);return s.slice(i,j)};
function fn(s,n){const i=s.indexOf('function '+n+'('),j=s.indexOf('\n',i);a(i>=0,n);const l=s.slice(i,j);return l.split('{').length===l.split('}').length?l:cut(s,'function '+n+'(','\n}')+'\n}';}
const codes=raw.map(b=>{const s=b.toString();return [fn(s,'af327Shield'),fn(s,'af285BoneWall'),(s.includes('const afM27DomeReceipt=')?'const afM27DomeReceipt=new WeakMap();\n':''),cut(s,'AF285_DEFS.af37_kristal_golem={','\n};')+'\n};',cut(s,'AF285_CUE.dome=function(u){','\n};')+'\n};'].join('\n')});
const meta=JSON.parse(raw[0].toString().match(/var AF285_DOME_META=(\{[^}]+\})/)[1]);
const modes=['visible','captured','timer','depleted','expired','replaced','ownerless','other-dome'];
function run(code,w,l,d,mode){const u={uid:1,heroType:'af37_kristal_golem',team:d===1?'ally':'enemy',x:.5,lane:l,hp:100,maxHp:100},captor={uid:2,x:.5+d*.04,lane:l,hp:200,team:d===1?'enemy':'ally'},draws=[],events=[];
 const E={elapsed:1,units:[u,captor],AF285_DEFS:{},AF285_CUE:{},afV310ArmorReceipts:new WeakMap(),afM52Walls:new WeakMap(),afM21DomeCaptured:()=>false,AF285_DOME_META:meta,H:360,af285DomeImg:()=>({}),af285Pos:q=>({x:w*(.08+.84*q.x),y:110+65*q.lane,px:60,top:55}),af285Front:()=>[captor],af285AreaHit:(q,...v)=>{events.push(['area',...v]);return []},af285Effect:(q,...v)=>events.push(v),ctx:{globalAlpha:1,drawImage(_,...args){draws.push([this.globalAlpha,...args])}}};vm.createContext(E);vm.runInContext(code,E);const D=E.AF285_DEFS[u.heroType];a.equal(D.plan(u).t,u);D.impact(u);a.equal(u.absorb,24);a.equal(u.absorbUntil,4.5);E.elapsed=1.4;
 const paint=q=>{draws.length=0;E.ctx.globalAlpha=1;E.AF285_CUE.dome(q);return JSON.parse(JSON.stringify(draws))};const before=paint(u);a.equal(before.length,1);
 if(mode!=='visible')u._afp177CaptiveBy=captor;
 if(mode==='timer'){delete u._afp177CaptiveBy;u._afp177CaptiveUntil=2;}
 if(mode==='depleted')u.absorb=0;
 if(mode==='expired')E.elapsed=4.51;
 if(mode==='replaced')E.af327Shield(u,60,5);
 if(mode==='other-dome'){u._af285Dome=1.35;u._af285DomeM=36;u.absorb=36;}
 D.onTick(u);const q=mode==='ownerless'?{...u}:u;if(q!==u)E.units[0]=q;const held=paint(q),state=[q.absorb,q.absorbUntil,q._af285Dome,q._af285DomeB,q._af285CrystalUntil,q.hp];
 delete q._afp177CaptiveBy;delete q._afp177CaptiveUntil;E.elapsed+=.05;const released=paint(q);a.equal(released.length,1);
 if(['depleted','expired'].includes(mode)){E.elapsed=q._af285DomeB+.421;a.equal(paint(q).length,0);a.equal(q._af285Dome,0);}
 return {before,held,released,state,events};}
let cases=0,fixed=0;for(const w of [740,800])for(const l of [0,1,2])for(const d of [-1,1])for(const mode of modes){const [o,n]=codes.map(c=>run(c,w,l,d,mode));a.deepEqual({...o,held:null},{...n,held:null});if(['captured','timer','depleted','expired'].includes(mode)){a.equal(o.held.length,1);a.equal(n.held.length,0);fixed++;}else a.deepEqual(o,n);if(mode==='depleted')a.equal(n.events.filter(e=>e[0]==='area').length,1);if(mode==='expired')a.equal(n.events.filter(e=>e[0]==='area').length,0);cases++;}
console.log(JSON.stringify({cases,fixed,controls:cases-fixed,scope:'actual shell grant/onTick/dome lifecycle; scripted capture/damage state; mock Canvas and area receipt'}));
