'use strict';
const fs=require('node:fs'),vm=require('node:vm'),crypto=require('node:crypto'),a=require('node:assert/strict');
const raw=fs.readFileSync(process.argv[2]),base='c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743';
const sha=x=>crypto.createHash('sha256').update(x).digest('hex');a([base,'e8c05bb3cccc5d1956fa6e18be05becd88b4d4cbf2194e176fab191fdeb726ff'].includes(sha(raw)));
const s=raw.toString();
const pull=(open,close='\n}')=>{const i=s.indexOf(open),j=s.indexOf(close,i+open.length);a(i>=0&&j>i);return s.slice(i,j+close.length);};
const prep=pull('function af320PrepareHudOffsets('),draw=pull('function af320DrawHud(');
const floor=pull('window.__afp263HudFloor=function','};');
function experiment(drawCode,w,blue,r,shape){
 const out=[];let clock=0;
 const ctx={save(){},restore(){},fillRect(x,y,w,h){out.push([x,y,w,h]);}};
 const floorRanges=shape==='none'?[]:r===1?[[0,300,100]]:[[w-300,w,100]];
 const box=(x,b)=>{let q=(r===1?x:w-x);return {_vis:{x:q,y:b,top:40,C:{hpW:40,hpH:6,gap:1},k2:1,blue:blue,cls:'hero'},hp:100,maxHp:100,isCommander:true,isHero:true};};
 const c={window:{},hudFloors:floorRanges,W:w,H:360,playing:true,elapsed:0,LOW_POWER_DEVICE:false,noticeClock:0,af317ModeCaptionCover(){},afp297ShowHealth:()=>true,af382BarGrad:()=>null,af317QuietMinion:()=>false,af310ShadowCaptions:[],af310ShadowBadges:[],afV320HealthRects:[],af303HudState:new WeakMap(),af303HudLastT:0,af303HudSeq:0,af382HudDense:false,af320HudOffsets:new WeakMap(),af378HudNoText:new WeakSet(),af382HudHidden:new WeakSet(),af303HudX:new WeakMap(),af303HudBarY:new WeakMap(),performance:{now:()=>clock},ctx};
 vm.createContext(c);vm.runInContext(floor+'\n'+prep+'\n'+drawCode,c);
 const u=box(shape==='inside'?320:350,111),v=box(350,147);
 clock=16;c.af320PrepareHudOffsets([u,v]);
 if(shape==='cross'||shape==='none')u._vis.x=r===1?329:w-329;
 clock=32;c.af320PrepareHudOffsets([u,v]);c.af320DrawHud(u);c.af320DrawHud(v);
 return {a:out[0],b:out[2],planned:c.af303HudBarY.get(u)+4,placedX:c.af303HudX.get(u),rawX:u._vis.x};
}
function test(drawCode){
 let n=0, fail=[];
 for(const w of [740,800])for(const blue of [true,false])for(const r of [1,-1])for(const shape of ['cross','inside','none']){
  const x=experiment(drawCode,w,blue,r,shape);
  try{a(x.a&&x.b,JSON.stringify({w,blue,r,shape,x}));
  a(Math.abs(x.a[1]-x.planned)<1e-6,JSON.stringify({w,blue,r,shape,x}));
  a(!(x.a[0]<x.b[0]+x.b[2]&&x.b[0]<x.a[0]+x.a[2]&&x.a[1]<x.b[1]+x.b[3]&&x.b[1]<x.a[1]+x.a[3]),JSON.stringify(x));
  if(shape==='inside')a(x.a[1]>=100,'real floor is preserved');
  if(shape==='cross')a(x.a[1]<100,'only painted coordinate falls outside floor region');
   n++;
  }catch(e){fail.push({w,blue,r,shape,geometry:x,error:e.message});}
 }
 return {passed:n,failed:fail.length,firstFailure:fail[0]??null};
}
const result=test(draw);console.log(JSON.stringify({...result,scope:'exact HUD code, controllable Canvas geometry; synthetic'}));process.exitCode=result.failed?1:0;
