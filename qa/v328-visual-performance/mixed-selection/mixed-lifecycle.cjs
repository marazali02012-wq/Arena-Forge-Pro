const fs=require('node:fs'),a=require('node:assert/strict'),crypto=require('node:crypto');

const raw=fs.readFileSync(process.argv[2]),sha=x=>crypto.createHash('sha256').update(x).digest('hex');
a.equal(sha(raw),'aec19030ea041b4445eff65043f61fcb78749d9642c470e564efdfa42fca19cd');
function clip(p,q){const i=raw.indexOf(p),j=raw.indexOf(q,i+Buffer.byteLength(p));a(i>=0&&j>i);return raw.subarray(i,j).toString();}
const term=clip('  af330MarkEnd(v,customText);','  let af203Settlement=null;');
const init=clip("function startGame(mode='arena'){",'  // v3.34.40 guided training');
const exit=clip('function af274ExitBattle(){',"$('again').addEventListener('click'");
const confirm=clip("$('af274ExitYes').addEventListener('click'",'\n');
const pause=clip('function af274Pause(showOverlay=true){','function af274Resume(){');
const tower=clip('function startTowerFromHub(){','\n');
const mark=clip('function af330MarkEnd(v,text){','\n');
const vis=clip("document.addEventListener('visibilitychange',()=>{if(document.hidden&&playing&&!battlePaused)",'// v2.76: keyboard controls');
const resume=clip('function af274Resume(){','\n');
const markClear=clip("  selectedBattleSlot=-1;selectedBattleType='';selectedBattleCardId=null;laneChosen=false;",'  eventFlash=0;');
const selection=require('./mixed-selection-edit.json');
const manual=require('./manual-pause-edit.json');
const body=vis+resume+'\n'+clip('var afBattleRosterRebuildPending=false;', 'function afBattleGhostXs(')+clip('function afBattleResolveGhostPlacement(d)', 'function afBattleDrawGhost()')+mark+`
const matchStats={};let af330Match={phase:'active'},af317ModeCoverAt=0,af317ModeCoverStrip=null;
const af35TutorialHide=()=>{},af263ForfeitRef=null,af35MatchKind='tower',profile={towerFloor:1},updateProfileUI=()=>{},switchHubTab=x=>routes.push(x),drawBackground=()=>{},hubToast=()=>{};const routes=[];let terminalReceipt=null;
function endGame(v,customText,options){if(!playing)return false;
`+term+`
trace.push('terminal-clear');
`+markClear+`
terminalReceipt={v,options};return true;}
`+init+`
battlePaused=false; selectedBattleCardId=null;selectedBattleSlot=-1;selectedBattleType='';
battleHandSlots=['other','valid'];energy=5;playing=true;af330Match={phase:'active'};}
`+pause+exit+confirm+'\n'+tower+`
`;
const create=(W,H,scale,snippet)=>new Function('W','H','scale',`
let elapsed=1,playing=true,battlePaused=false,battleHandSlots=['other','valid'],afBattleDragState=null,
 selectedBattleCardId='other',selectedBattleSlot=0,selectedBattleType='archer',selectedLane=2,laneChosen=true,tutorialStep=3,tutorialActive=false;
const battleCardMap={other:{id:'other',type:'archer'},valid:{id:'valid',type:'warrior'}};const trace=[];let gameMode='tower',last=0,lastPresentedFrame=0,pauseBeforeHide=false;const af274Settings={},performance={now:()=>15},panels=Object.fromEntries(['exitBattle','af274ExitYes','af274ExitNo','af274Exit','end','hud','menu','game','pickHint','af274Pause','af274Settings'].map(id=>[id,{hidden:id!=='menu',style:{},classList:{add(){},remove(){}},addEventListener:(k,f)=>(buttons[id+':'+k]??=[]).push(f)}])),saveProfile=()=>{saves++;trace.push('save:'+!!afBattleDragState);return true};let valid=true,render=0,saves=0,energy=5,play=[],notices=[],pending=[],events={},docs={},buttons={};
const rect={left:33,top:14,width:W*scale,height:H*scale};
const o=(x,y)=>({clientX:rect.left+x*scale,clientY:rect.top+y*scale});
const window={addEventListener:(k,f)=>(events[k]??=[]).push(f)},
 document={hidden:false,addEventListener:(k,f)=>(docs[k]??=[]).push(f),querySelector:()=>({getBoundingClientRect:()=>({top:rect.top+250*scale})})},
 $=k=>panels[k]||null,setTimeout=f=>pending.push(f),
 renderBattleRoster=()=>{render++;trace.push('redraw:'+!!afBattleDragState);},updateBattleRosterLive=()=>trace.push('update:'+playing+':'+selectedBattleCardId),updateHUD=()=>{},
 af274Audio=()=>{},af274Beep=()=>{},af274Vibrate=()=>{},af274TutorialAdvance=()=>{},
 af310FieldTop=()=>83,af310DragonOnField=()=>true,laneY=i=>[114,154,195][i],laneX=x=>x*W,
 af350DragBehindEnemyXs=()=>null,af214Squad=()=>null,afBattleGhostXs=(_t,_l,x)=>[x],
 af330ValidateAllyPlay=()=>({ok:valid,code:valid?'ok':'energy'}),
 showNotice=x=>notices.push(x),
 chooseLane=(...args)=>{play.push(args);energy--;selectedBattleCardId=null;selectedBattleSlot=-1;selectedBattleType=null;return true;};
 panels.game.getBoundingClientRect=()=>rect;
 let cls=new Set(),capture=null;
 const button={classList:{add:c=>cls.add(c),remove:c=>cls.delete(c)},setPointerCapture:i=>capture=i,
 hasPointerCapture:i=>capture===i,releasePointerCapture:()=>capture=null};
 const card={id:'valid',type:'afn_sicrayan_kocbasi'};
 function event(x,y,p=8,type='touch'){return {...o(x,y),pointerId:p,pointerType:type,button:0,isPrimary:true,cancelable:true,preventDefault(){}};}
`+snippet+`
function dispatch(target,name,event){for(const f of target[name]||[])f(event);}
return {put:(x,y,type)=>afBattleDragStart(event(x,y,8,type),button,card),
 ev:(name,x,y,p)=>dispatch(events,name,event(x,y,p)),
 touch:(x,y)=>dispatch(events,'touchend',{touches:[],changedTouches:[o(x,y)]}),
 hidden(flag){document.hidden=flag;dispatch(docs,'visibilitychange');},pause(){af274Pause(true);},resume(){af274Resume();},terminal(){endGame(false,'portal');},ask(){dispatch(buttons,'exitBattle:click');},confirm(){if(panels.af274Exit.hidden)throw Error('hidden confirmation');dispatch(buttons,'af274ExitYes:click');},menuStart(){startTowerFromHub();},phase(){return af330Match.phase;},pagehide(){dispatch(events,'pagehide');},
 paused(){battlePaused=true;},invalid(){valid=false;},refresh(){afBattleRosterRebuildPending=true;},
 flush(){while(pending.length)pending.shift()();},state(){return {trace:[...trace],id:selectedBattleCardId,slot:selectedBattleSlot,saves,render,playing,battlePaused,prompt:!panels.af274Exit.hidden,routes:[...routes],terminalReceipt,reason:window.__afBattleDragLastAbort,play:[...play],energy,notices,render,saves,aborts:window.__afBattleDragAborts||0,drag:!!afBattleDragState,moved:afBattleDragState?.moved,preview:afBattleDragState?.preview,cls:[...cls],capture,selectedBattleCardId};}};
`)(W,H,scale);

const rows=[];
for(const W of [740,800])for(const scale of [1,.75])for(const mode of ['manual-overlay','confirm-modal','visibility','pagehide','terminal']){
 const run=enabled=>{
  // Isolate the selection patch against unchanged manual-overlay correction in both arms.
  let src=body.replace(manual.old,manual.new);a.notEqual(src,body);
  if(enabled)for(const e of selection.steps){a(src.includes(e.old));src=src.replace(e.old,e.new);}
  const env=create(W,360,scale,src);env.put(180,290);env.ev('pointermove',180,180);env.refresh();env.touch(180,180);
  if(mode==='manual-overlay'){env.pause();env.resume();}
  else if(mode==='visibility'){env.hidden(true);env.hidden(false);env.resume();}
  else if(mode==='pagehide'){env.pagehide();env.resume();}
  else {
   if(mode==='confirm-modal'){env.ask();a(env.state().prompt&&env.state().drag);env.confirm();}
   else env.terminal();
  }
  const ended=['confirm-modal','terminal'].includes(mode);
  const after=env.state();
  a(!after.drag&&!after.cls.length);a.equal(after.capture,null);a.equal(after.aborts,1);
  a.equal(after.id,ended?null:'other');a.equal(after.slot,ended?-1:0);
  a.equal(after.render,ended?0:1);a.equal(after.saves,{ 'manual-overlay':1,'confirm-modal':1,visibility:2,pagehide:1,terminal:0 }[mode]);
  const expected={
   'manual-overlay':['update:true:other','redraw:false','save:false'],
   'confirm-modal':['save:true','update:false:other','update:false:other','terminal-clear'],
   visibility:['save:true','save:true','update:true:other','redraw:false'],
   pagehide:['save:true','update:true:other','redraw:false'],
   terminal:['update:false:other','update:false:other','terminal-clear']
  };
  a.deepEqual(after.trace,expected[mode]);
  if(ended)env.menuStart();
  env.put(180,290);env.flush();a.equal(env.state().energy,5);a(env.state().drag);
  env.ev('pointermove',180,180);env.ev('pointerup',180,180);const fresh=env.state();
  a.equal(fresh.energy,4);a.equal(fresh.play.length,1);
  return {after,fresh};
 };
 const stock=run(false),candidate=run(true);a.deepEqual(stock,candidate);
 rows.push({W,scale,mode,trace:stock.after.trace,oldSpend:0,freshSpend:1});
}
console.log(JSON.stringify({base:sha(raw),selection:selection.candidate,manual:manual.candidate,rows,scope:'Handlers and registration order, stable hand/map through legitimate lifecycle. Manual correction applied in both arms; no full merged materialization.'},null,2));
