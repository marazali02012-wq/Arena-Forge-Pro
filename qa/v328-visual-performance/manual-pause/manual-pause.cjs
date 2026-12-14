const fs=require('node:fs'),a=require('node:assert/strict'),crypto=require('node:crypto');

const raw=fs.readFileSync(process.argv[2]),sha=x=>crypto.createHash('sha256').update(x).digest('hex');
a.equal(sha(raw),'aec19030ea041b4445eff65043f61fcb78749d9642c470e564efdfa42fca19cd');
const recipe=require('./manual-pause-edit.json');
a.equal(sha(raw),recipe.base);
const old=Buffer.from(recipe.old),replacement=Buffer.from(recipe.new),at=raw.indexOf(old);
a(at>=0&&at===raw.lastIndexOf(old));
const end=at+old.length;
const candidate=crypto.createHash('sha256').update(raw.subarray(0,at)).update(replacement).update(raw.subarray(end)).digest('hex');
a.equal(candidate,recipe.candidate);
function clip(p,q){const i=raw.indexOf(p),j=raw.indexOf(q,i+Buffer.byteLength(p));a(i>=0&&j>i);return raw.subarray(i,j).toString();}
const click=clip("$('af274PauseBtn')?.addEventListener('click'",'\n');
const life=clip('function af274Pause(showOverlay=true){','function af274Resume(){')+clip('function af274Resume(){','\n');
const vis=clip("document.addEventListener('visibilitychange',()=>{if(document.hidden&&playing&&!battlePaused)",'// v2.76: keyboard controls');
function body(variant){return clip('var afBattleRosterRebuildPending=false;', 'function afBattleGhostXs(')+clip('function afBattleResolveGhostPlacement(d)', 'function afBattleDrawGhost()')+(variant?life.replace(recipe.old,recipe.new):life);}
const create=(W,H,scale,snippet,vis)=>new Function('W','H','scale',`
let elapsed=1,playing=true,battlePaused=false,battleHandSlots=['valid'],afBattleDragState=null,
 selectedBattleCardId='old',selectedBattleSlot=2,selectedBattleType='prior',selectedLane=2,laneChosen=true,tutorialStep=3,tutorialActive=false;
let gameMode='duel',last=0,lastPresentedFrame=0,pauseBeforeHide=false;const af274Settings={},performance={now:()=>15},panels={af274Pause:{hidden:true},af274Settings:{hidden:true},af274PauseBtn:{addEventListener:(k,f)=>(buttons[k]??=[]).push(f)}},saveProfile=()=>{saves++;return true};let valid=true,render=0,saves=0,energy=5,play=[],notices=[],pending=[],events={},docs={},buttons={};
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
`+snippet+vis+click+`
function dispatch(target,name,event){for(const f of target[name]||[])f(event);}
return {put:(x,y,type)=>afBattleDragStart(event(x,y,8,type),button,card),
 ev:(name,x,y,p)=>dispatch(events,name,event(x,y,p)),
 touch:(x,y)=>dispatch(events,'touchend',{touches:[],changedTouches:[o(x,y)]}),
 hidden(flag){document.hidden=flag;dispatch(docs,'visibilitychange');},pause(){dispatch(buttons,'click');},resume(){af274Resume();},online(){window.__AFPUseModeNetworkV1=true;window.__AFPOnlineContext={active:true};},pagehide(){dispatch(events,'pagehide');},
 paused(){battlePaused=true;},invalid(){valid=false;},refresh(){afBattleRosterRebuildPending=true;},
 flush(){while(pending.length)pending.shift()();},state(){return {play:[...play],energy,notices,render,saves,aborts:window.__afBattleDragAborts||0,drag:!!afBattleDragState,moved:afBattleDragState?.moved,preview:afBattleDragState?.preview,cls:[...cls],capture,selectedBattleCardId};}};
`)(W,H,scale);

const rows=[];
for(const W of [740,800])for(const scale of [1,.75])for(const mode of ['manual-pointer','manual-timer','visibility','pagehide','online-denial']){
 const compare=variant=>{
   const e=create(W,360,scale,body(variant),vis);
   e.put(180,290);e.ev('pointermove',180,180);a(e.state().drag);a.equal(e.state().capture,8);e.refresh();
   if(mode!=='manual-pointer'&&mode!=='online-denial') e.touch(180,180);
   if(mode==='visibility'){e.hidden(true);e.hidden(false);e.resume();}
   else if(mode==='pagehide'){e.pagehide();e.resume();}
   else if(mode==='online-denial'){e.online();e.pause();}
   else {e.pause();e.pause();}
   const resumed=e.state();
   if(mode!=='manual-timer') e.ev('pointerup',180,180);
   if(mode==='manual-timer'&&variant)e.put(180,290); // old queued callback sees new same-ID drag
   e.flush();const afterOld=e.state();
   const expectedOld = mode==='online-denial'||(mode.startsWith('manual')&&!variant);
   a.equal(afterOld.play.length,expectedOld?1:0);
   a.equal(afterOld.energy,expectedOld?4:5);
   a.equal(resumed.saves,mode==='visibility'?2:mode==='pagehide'?1:mode==='online-denial'?0:1);
   a.equal(resumed.aborts,expectedOld?0:1);
   if(!expectedOld){a(!resumed.drag);a.equal(resumed.capture,null);a.equal(resumed.cls.length,0);a.equal(resumed.render,1);}
   if(!afterOld.drag)e.put(180,290);
   e.ev('pointermove',180,180);e.ev('pointerup',180,180);const afterNew=e.state();
   a.equal(afterNew.play.length,expectedOld?2:1);a.equal(afterNew.energy,expectedOld?3:4);
   a.equal(afterNew.render,1);a.equal(afterNew.capture,null);a.equal(afterNew.saves,resumed.saves);
   return {resumed,afterOld,afterNew};
 };
 const stock=compare(false),guard=compare(true);if(!mode.startsWith('manual'))a.deepEqual(stock,guard);
 rows.push({W,scale,mode,stockOld:stock.afterOld.play.length,guardOld:guard.afterOld.play.length,stockNew:stock.afterNew.play.length-stock.afterOld.play.length,guardNew:guard.afterNew.play.length-guard.afterOld.play.length,guardAbort:guard.resumed.aborts,saves:guard.afterNew.saves,draws:guard.afterNew.render});
}
console.log(JSON.stringify({base:recipe.base,candidate,offset:at,rows,scope:'Exact source handlers; synthetic DOM and input ordering; no Android or native interaction acceptance.'},null,2));
