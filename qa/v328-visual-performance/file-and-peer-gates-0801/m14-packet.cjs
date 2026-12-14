const fs=require('fs'),vm=require('node:vm'),a=require('node:assert/strict'),crypto=require('node:crypto');
const h=x=>crypto.createHash('sha256').update(x).digest('hex');
const B=fs.readFileSync(process.argv[2]),s=B.toString(),f=JSON.parse(fs.readFileSync(process.argv[3])),id='af37_samuray';
a.equal(h(B),'97280b127ebb27eabb739bfafb1871ad4bafdd4a63594a372793f6e1a08d5ae8');a.equal(f.ownersSHA,'97280b127ebb27eabb739bfafb1871ad4bafdd4a63594a372793f6e1a08d5ae8');
const cut=(r,x,y)=>{const i=r.indexOf(x),j=r.indexOf(y,i+x.length);a(i>=0&&j>i,[x,y]);return r.slice(i,j);};
const render=cut(f.candidate,'AF285_VFX.lib=function(f,p){','\n};')+'\n};';
a.equal(render,cut(s,'AF285_VFX.lib=function(f,p){','\n};')+'\n};');
const def=cut(s,'AF285_DEFS.af37_samuray={','AF285_DEFS.af37_savas_muhendisi=');
a(def.includes('afM14CounterOwners.set(slash,att)'));
const packet=cut(s,'function af285Emit(k,u,o)','/* ---- yetenek akışı');
const lib=cut(s,'function af285LibEmit(u,name','const afM53PostImpactOwners');
const geom=cut(s,'function af285Pos(u)','function af285Unit(uid')+cut(s,'function af285FxFrame(','/* Genel kütüphane efekti');
const target=cut(s,'function af285ValidTarget(u,v,range)','function af285BoneWall(');
const draw=cut(f.base,'  for(const f of af285Fx){\n    const p=(elapsed-f.t0)/f.life;','  for(const render of afBulkFx4Draws)');
const cleanup=f.base.match(/\(function\(\)\{const n=function\(\)\{\};for\(const k of \["glow",[^\n]+\n/)[0];
const meta=JSON.parse(s.match(/AF285_FXLIB\.fx_ice_slash=\{meta:(\{[^}]+\})/)[1]);
const cases=[];
for(const team of ['ally','enemy'])for(const allyDecoy of [false,true]){
 const lane=allyDecoy?2:0,width=team==='ally'?740:800,sign=team==='ally'?1:-1,opp=sign===1?'enemy':'ally';
 const atk={team:opp,hp:100,lane,x:.52,_vis:{x:width*.52+sign*6,y:185,px:62}},u={heroType:id,team,hp:100,atk:25,lane,x:.48,_af285CounterUntil:12}, d={team:allyDecoy?team:opp,hp:100,lane,x:.52001,_vis:{x:width*.52001-sign*22,y:173,px:30}};
 let log=[],g,stack=[];const ctx={globalAlpha:1,save(){stack.push([g,this.globalAlpha]);},restore(){[g,this.globalAlpha]=stack.pop();},translate(x,y){g={x,y,flip:1}},scale(s){g.flip=s},drawImage(img,...args){log.push({...g,args});}};
 const W={AF285_DEFS:{},AF285_VFX:{},AF285_CUE:{},AF222_DRAW:{},window:{},AF285_LIBKEYS:['fx_ice_slash'],AF285_FXLIB:{fx_ice_slash:{meta}},af285FxImg:()=>({}),ctx,units:[d,u,atk],elapsed:10,af285Fx:[],af285FxSeq:0,LOW_POWER_DEVICE:false,
 afA09GlyphFX:new WeakMap,af310RamLabelOwners:new WeakMap,afM14CounterOwners:new WeakMap,afA02VineVictims:new WeakMap,afM53PostImpactOwners:new WeakMap,afM43HolyOwners:new WeakMap,afM46FlaskOwners:new WeakMap,afM22BreakOwners:new WeakMap,afM42ContactOwner:new WeakMap,afM51HealFxOwner:new WeakMap,
 laneX:x=>x*width,laneY:(l,x)=>125+l*65+x/100,af320PxFor:()=>48,af285Hittable:v=>v.hp>0,af285Free:()=>true,af323IsShooter:()=>false,unitAttackRange:()=>.085,af285CastDash(){},af285Dmg:(u,v,n)=>v.hp-=n,af310CloudBurst:()=>false};
 vm.createContext(W);vm.runInContext(packet+lib+geom+target+def+render+cleanup+'\nfunction observed(){'+draw+'}',W);
 a.equal(W.af285CounterDamage(atk,u,40,'hit'),10);a.equal(atk.hp,79.5);a.equal(d.hp,100);a.equal(W.af285CounterDamage(atk,u,40,'hit'),40);
 const original=W.af285Fx[0],body=t=>{log=[];W.elapsed=t;W.observed();return log;};
 const local=body(10.1);a.equal(local.length,1);a.equal(local[0].x,atk._vis.x);a.equal(local[0].y,187);
 const payload=JSON.parse(JSON.stringify(W.af285NetFx()));a.equal(payload.length,1);
 const mx=1-payload[0].x0,rx=mx*width;
 W.units=[{...d,x:mx+.00001,_vis:{x:rx+34,y:199,px:88}},{...atk,x:mx,_vis:{x:rx-17,y:175,px:61}}];
 W.af285ApplyNetFx(payload);a.notEqual(W.af285Fx[0],original);a(!W.afM14CounterOwners.has(W.af285Fx[0]));
 const remote=body(10.1);a.equal(remote.length,1);a.equal(remote[0].x,rx);a.equal(remote[0].y,127+lane*65+rx/100);
 a.deepEqual(remote[0].args.slice(0,4),local[0].args.slice(0,4));a.equal(remote[0].flip,-local[0].flip);a(Math.abs(remote[0].args[7]-48*1.1)<1e-8);
 a.equal(body(10.440001).length,0);
 cases.push({team,lane,width,local:local[0],remote:remote[0],packet:payload[0],wrongX:d._vis.x,secondDrawAt:10.1});
}
console.log(JSON.stringify({master:f.baseSHA,merged:f.ownersSHA,renderer:h(render),cases}));
