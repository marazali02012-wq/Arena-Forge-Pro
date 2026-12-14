const fs=require('node:fs'),vm=require('node:vm'),a=require('node:assert/strict'),crypto=require('node:crypto');
const raw=fs.readFileSync(process.argv[2]),h=x=>crypto.createHash('sha256').update(x).digest('hex'),s=raw.toString();a.equal(h(raw),'54ba781a9f15525d13366a3974449355369cfa19a7d33c75525ac1ce0d1410e8');
function cut(x,y,last=false){const i=last?s.lastIndexOf(x):s.indexOf(x),j=s.indexOf(y,i+x.length);a(i>=0&&j>i,x);return s.slice(i,j);}
const lane=cut('function laneY(l,x){','function poly(');
const field=cut('const AF310_ARENA_ROWS=','/* Shared visual-mode bridge');
const tap=cut("canvas.addEventListener('pointerdown',e=>{","// v3.24: the original card handler");
const late=cut('function af327HandleTap(x,y){','/* ---------------- HUD',true);
const cast=cut('function af332CastOriginX(team)','/* ---------------- etki çözümü',true);
const drop=s.match(/var af327LastActionMs=0; window.__afp263SpellDrop=[^\n]+/)[0];
const ghost=cut('function afBattleResolveGhostPlacement(d){','function afBattleDrawGhost(){');
const shift0='const panelTopLocal=panelRect?panelRect.top-rect.top:H*.62;';
const shift1='const panelTopLocal=panelRect?(panelRect.top-rect.top)*(H/Math.max(1,rect.height)):H*.62;';
const bound0='if(y>panelTop-4||y<af310FieldTop()||!af310DragonOnField(y))return false;';
const bound1='if(!Number.isFinite(x)||x<0||x>W||y>panelTop-4||y<af310FieldTop()||!af310DragonOnField(y))return false;';
a(tap.includes(shift0));a(late.includes(bound0));
const merged=fs.readFileSync(0,'utf8');a.equal(h(merged),'aec19030ea041b4445eff65043f61fcb78749d9642c470e564efdfa42fca19cd');
function actual(x,y,last=false){const i=last?merged.lastIndexOf(x):merged.indexOf(x),j=merged.indexOf(y,i+x.length);a(i>=0&&j>i,x);return merged.slice(i,j);}
const mtap=actual("canvas.addEventListener('pointerdown',e=>{","// v3.24: the original card handler"),mlate=actual('function af327HandleTap(x,y){','/* ---------------- HUD',true);
a.equal(mtap,tap.replace(shift0,shift1));a.equal(mlate,late.replace(bound0,bound1));

const bindStart=s.indexOf("(function(){const css=document.createElement('style');css.id='afp263SpellDragCss';");
const bindEnd=s.indexOf(' /* AL: Lonca',bindStart);a(bindStart>=0&&bindEnd>bindStart);
const bind=s.slice(bindStart,bindEnd);
const clicks=cut("$('skill').addEventListener('click',","/* ===== v3.27.0 KOMUTAN");
const arm=cut('function af327Arm(slot){','function af327Cast(');
const result=[];
for(const W of [740,800])for(const scale of [.85,1,1.25])for(const device of ['touch','mouse'])for(const fixed of [false,true]){
 const H=360,rect={left:device==='touch'?18:-12,top:device==='touch'?7:19,width:W*scale,height:H*scale},panel=rect.top+250*scale;
 const del=new Map(),items=new Map(),timers=[];
 function make(){return {style:{},dataset:{},addEventListener(n,f){this.fn=f},classList:{set:new Set,contains(n){return this.set.has(n)},add(n){this.set.add(n)},remove(n){this.set.delete(n)}},querySelector(){return null},getBoundingClientRect(){return {height:45,width:60}},remove(){items.delete(this.id)}};}
 const buttons=[make(),make()];buttons[0].id='skill';buttons[1].id='skill2';
 const C={W,H,playing:true,battlePaused:false,window:{},elapsed:1,performance:{now:()=>100},console,setTimeout:f=>timers.push(f),
  af327S:{team:'ally',armed:-1,hero:'dummy',type:'dummy',abil:[0,1].map(j=>({cd:0,sp:{id:'fixture-'+j,n:'dummy',aim:'point',cd:5,delay:.3,c:'x'}})),casts:0,castsBySlot:[0,0],events:[]}, matchStats:{spells:0},af334Eff:s=>s,af327SpellMul:()=>1,af332Mods:()=>({cd:1}),afV310EagleStart(){},afV310HornLaunch(){},af327Fx(){},af332CastBanner(){},showNotice(){},updateHUD(){},selectedBattleSlot:0,
  af350DragBehindEnemyXs:()=>null,afBattleGhostXs:(t,l,x)=>[x],af214Squad:()=>null,af330ValidateAllyPlay:()=>({ok:true}),
  canvas:{getBoundingClientRect:()=>rect,addEventListener:(n,fn)=>{if(n==='pointerdown')C.cardTap=fn;}},
  document:{querySelector:()=>({getBoundingClientRect:()=>({top:panel})}),getElementById:id=>items.get(id),createElement:make,head:{appendChild(){}},body:{appendChild(x){items.set(x.id,x);}},addEventListener(n,fn,o){if(!del.has(n))del.set(n,[]);del.get(n).push(fn);}}};
 C.af327CastWhy=slot=>C.af327S.abil[slot].cd?'wait':'';
 C.$=x=>x==='skill'?buttons[0]:x==='skill2'?buttons[1]:C.canvas;
 let card=[];C.chooseLane=(lane,source,x)=>{card.push(lane);return true;};
 C.AFP_LocalMatchAdapter={send:q=>({ok:C.af327Cast(q.slot,q.lane,q.x,C.af327S)})};
 vm.createContext(C);
 vm.runInContext(field+lane+arm+cast+drop+'\n'+(fixed?mlate:late)+(fixed?mtap:tap)+ghost+clicks+bind+'\naf310DragonLayout=af310DragonGeometry(H,255,"aftower0");',C);
 const x=rect.left+rect.width*.4,y=rect.top+vm.runInContext('laneY(2,W*.4)',C)*scale,yBad=rect.top+4*scale;
 function dispatch(n,b,X,Y,id=1){let stopped=false;const ev={type:n,button:0,pointerType:device,pointerId:id,clientX:X,clientY:Y,target:{closest:()=>b},preventDefault(){},stopImmediatePropagation(){stopped=true;}};
  for(const cb of del.get(n)||[]){cb(ev);if(stopped)break;}if(n==='click'&&!stopped&&b)b.fn();return stopped;}
 function reset(){while(timers.length)timers.shift()();C.af327S.events=[];C.af327S.armed=-1;C.af327S.abil.forEach(q=>q.cd=0);C.af327S.castsBySlot=[0,0];}
 function drag(slot,X,Y,cancel=false){
  const b=buttons[slot],x0=rect.left+rect.width*(slot?.82:.70),y0=panel+8;dispatch('pointerdown',b,x0,y0);dispatch('pointermove',b,X,Y,2); dispatch('pointermove',b,X,Y);
  dispatch(cancel?'pointercancel':'pointerup',b,X,Y);dispatch('pointerup',b,X,Y);
  const swallowed=dispatch('click',b,X,Y);a.equal(swallowed,true);
  const out=C.af327S.events.map(e=>[e.slot,e.lane,e.x]);a(out.length<=1);return out;
 }
 const checks={};
 for(let slot=0;slot<2;slot++){
  reset();const b=buttons[slot];
  dispatch('pointerdown',b,x,y);dispatch('pointerup',b,x,y);a.equal(dispatch('click',b,x,y),false);
  a.equal(C.af327S.armed,slot);a.equal(C.af327S.events.length,0);
  C.cardTap({button:0,clientX:x,clientY:y});a.equal(C.af327S.events.length,1);a.equal(C.af327S.events[0].slot,slot);a.equal(C.af327S.armed,-1);
  C.cardTap({button:0,clientX:x,clientY:y});a.equal(C.af327S.events.length,1);
  reset();const proper=drag(slot,x,y);a.equal(proper.length,1);a.equal(proper[0][0],slot);a.equal(proper[0][1],2);
  reset();const cancel=drag(slot,x,y,true);a.equal(cancel.length,0);
  reset();const outside=drag(slot,rect.left-1,y);a.equal(outside.length,fixed?0:1);
  reset();const offLane=drag(slot,x,yBad);a.equal(offLane.length,0);
  reset();buttons[slot].classList.add('is-cd');const bx=rect.left+rect.width*.72;dispatch('pointerdown',b,bx,panel+8);dispatch('pointermove',b,x,y);dispatch('pointerup',b,x,y);buttons[slot].classList.remove('is-cd');a.equal(C.af327S.events.length,0);
  checks[slot]={proper,cancel,outside,offLane};
 }
 reset();card=[];C.cardTap({button:0,clientX:x,clientY:y});
 const G=C.afBattleResolveGhostPlacement({cardId:1,type:'unit',clientX:x,clientY:y});a(G.fieldValid&&G.lane===2);
 a.equal(card.length,fixed||scale>=1?1:0);
 result.push({W,scale,device,fixed,width:rect.width,left:rect.left,checks,card:card.length,ghost:G.lane});
}
console.log(JSON.stringify({base:h(raw),cases:result}));
