const fs=require('node:fs'),a=require('node:assert/strict'),crypto=require('node:crypto');

const raw=fs.readFileSync(process.argv[2]),sha=x=>crypto.createHash('sha256').update(x).digest('hex');
a.equal(sha(raw),'54ba781a9f15525d13366a3974449355369cfa19a7d33c75525ac1ce0d1410e8');
const edits=[...require('./hud-manifest.json').changes.map(x=>[x.old,x.new]),require('./drag-edit.json')].map(([p,q])=>{const old=Buffer.from(p),out=Buffer.from(q),i=raw.indexOf(old);a(i>=0&&i===raw.lastIndexOf(old));return {i,j:i+old.length,old,out};}).sort((a,b)=>a.i-b.i);
let off=0;const h=crypto.createHash('sha256');
for(const e of edits){a(e.i>=off);h.update(raw.subarray(off,e.i)).update(e.out);off=e.j;}
h.update(raw.subarray(off));const candidate=h.digest('hex');a.equal(candidate,'aec19030ea041b4445eff65043f61fcb78749d9642c470e564efdfa42fca19cd');
function clip(p,q,variant=false){const i=raw.indexOf(p),j=raw.indexOf(q,i+Buffer.byteLength(p));a(i>=0&&j>i);let at=i,seq=[];for(const e of edits.filter(e=>e.i>=i&&e.j<=j)){seq.push(raw.subarray(at,e.i),variant?e.out:e.old);at=e.j;}seq.push(raw.subarray(at,j));return Buffer.concat(seq).toString();}
for(const [p,q] of [['function saveProfile(){afp182','/* v3.60.181: Premium track'],['function afpCanManualProfileWrite(){','let battlePaused=false,'],['function af362RankedPenalty(){','function af363AfterSealCheck(){'],['function af327Arm(slot){','function af327Cast(slot,lane,wx,side){'],['function af327Cast(slot,lane,wx,side){','\n}'],['window.AFPOnlineBattleInternal={','startDisguisedArena:function(){']])a.equal(clip(p,q),clip(p,q,true));
const life=clip('function af274Pause(showOverlay=true){','function af274Resume(){')+clip('function af274Resume(){','\n');
const vis=clip("document.addEventListener('visibilitychange',()=>{if(document.hidden&&playing&&!battlePaused)",'// v2.76: keyboard controls');
function body(variant){return clip('var afBattleRosterRebuildPending=false;', 'function afBattleGhostXs(',variant)+clip('function afBattleResolveGhostPlacement(d)', 'function afBattleDrawGhost()',variant)+life;}
const create=(W,H,scale,snippet,vis)=>new Function('W','H','scale',`
let elapsed=1,playing=true,battlePaused=false,battleHandSlots=['valid'],afBattleDragState=null,
 selectedBattleCardId='old',selectedBattleSlot=2,selectedBattleType='prior',selectedLane=2,laneChosen=true,tutorialStep=3,tutorialActive=false;
let gameMode='duel',last=0,lastPresentedFrame=0,pauseBeforeHide=false;const af274Settings={},performance={now:()=>15},panels={af274Pause:{hidden:true},af274Settings:{hidden:true}},saveProfile=()=>true;let valid=true,render=0,energy=5,play=[],notices=[],pending=[],events={},docs={};
const rect={left:33,top:14,width:W*scale,height:H*scale};
const o=(x,y)=>({clientX:rect.left+x*scale,clientY:rect.top+y*scale});
const window={addEventListener:(k,f)=>(events[k]??=[]).push(f)},
 document={hidden:false,addEventListener:(k,f)=>(docs[k]??=[]).push(f),querySelector:()=>({getBoundingClientRect:()=>({top:rect.top+250*scale})})},
 $=k=>k==='game'?{getBoundingClientRect:()=>rect}:panels[k]||null,setTimeout=f=>pending.push(f),
 renderBattleRoster=()=>render++,updateBattleRosterLive=()=>{},updateHUD=()=>{},
 af274Audio=()=>{},af274Beep=()=>{},af274Vibrate=()=>{},af274TutorialAdvance=()=>{},
 af310FieldTop=()=>83,af310DragonOnField=()=>true,laneY=i=>[114,154,195][i],laneX=x=>x*W,
 af350DragBehindEnemyXs=()=>null,af214Squad=()=>null,afBattleGhostXs=(_t,_l,x)=>[x],
 af330ValidateAllyPlay=()=>({ok:valid,code:valid?'ok':'energy'}),
 showNotice=x=>notices.push(x),
 chooseLane=(...args)=>{play.push(args);energy--;selectedBattleCardId=null;selectedBattleSlot=-1;selectedBattleType=null;return true;};
 let cls=new Set(),capture=null;
 const button={classList:{add:c=>cls.add(c),remove:c=>cls.delete(c)},setPointerCapture:i=>capture=i,
 hasPointerCapture:i=>capture===i,releasePointerCapture:()=>capture=null};
 const card={id:'valid',type:'afn_sicrayan_kocbasi'};
 function event(x,y,p=8,type='touch'){return {...o(x,y),pointerId:p,pointerType:type,button:0,isPrimary:true,cancelable:true,preventDefault(){}};}
`+snippet+vis+`
function dispatch(target,name,event){for(const f of target[name]||[])f(event);}
return {put:(x,y,type)=>afBattleDragStart(event(x,y,8,type),button,card),
 ev:(name,x,y,p)=>dispatch(events,name,event(x,y,p)),
 touch:(x,y)=>dispatch(events,'touchend',{touches:[],changedTouches:[o(x,y)]}),
 hidden(flag){document.hidden=flag;dispatch(docs,'visibilitychange');},pause(){af274Pause(true);},resume(){af274Resume();},pagehide(){dispatch(events,'pagehide');},
 paused(){battlePaused=true;},invalid(){valid=false;},refresh(){afBattleRosterRebuildPending=true;},
 flush(){while(pending.length)pending.shift()();},state(){return {play,energy,notices,render,drag:!!afBattleDragState,moved:afBattleDragState?.moved,preview:afBattleDragState?.preview,cls:[...cls],capture,selectedBattleCardId};}};
`)(W,H,scale);

const rows=[];
for(const W of [740,800])for(const scale of [1,.75])for(const mode of ['visibility-timer','pagehide-timer','explicit-pause']){
 const compare=variant=>{
   const e=create(W,360,scale,body(variant),vis);
   e.put(180,290);e.ev('pointermove',180,180);a(e.state().drag);a.equal(e.state().capture,8);e.refresh();
   if(mode==='explicit-pause'){
     e.pause();e.resume();const resumed=e.state();
     e.ev('pointerup',180,180);const released=e.state();
     a(resumed.drag);a.equal(resumed.capture,8);a.equal(released.play.length,1);a.equal(released.energy,4);
     return {resumed,released};
   }
   e.touch(180,180);
   if(mode==='visibility-timer'){e.hidden(true);e.hidden(false);}else e.pagehide();
   e.resume();const resumed=e.state();a(!resumed.drag);a.equal(resumed.capture,null);a.equal(resumed.cls.length,0);a.equal(resumed.render,1);
   e.put(180,290);e.flush();const fresh=e.state();a(fresh.drag);a.equal(fresh.play.length,0);
   e.ev('pointermove',180,180);e.ev('pointerup',180,180);const released=e.state();
   a.equal(released.play.length,1);a.equal(released.energy,4);a(!released.drag);a.equal(released.capture,null);
   return {resumed,fresh,released};
 };
 const stock=compare(false),guard=compare(true);a.deepEqual(stock,guard);
 rows.push({W,scale,mode,guard});
}
console.log(JSON.stringify({base:sha(raw),candidate,rows,scope:'exact handler+pause/resume + event stub, production inputs/output functions checked identical (not WebView)'},null,2));
