const fs=require('node:fs'),a=require('node:assert/strict'),crypto=require('node:crypto');

const raw=fs.readFileSync(process.argv[2]),sha=x=>crypto.createHash('sha256').update(x).digest('hex');
a.equal(sha(raw),'aec19030ea041b4445eff65043f61fcb78749d9642c470e564efdfa42fca19cd');
function clip(p,q){const i=raw.indexOf(p),j=raw.indexOf(q,i+Buffer.byteLength(p));a(i>=0&&j>i);return raw.subarray(i,j).toString();}
const body=clip('var afBattleRosterRebuildPending=false;', 'function afBattleGhostXs(')+clip('function afBattleResolveGhostPlacement(d)', 'function afBattleDrawGhost()')
+clip('function af330ValidateAllyPlay(cmd){','/* ---- BattleState:')+clip('var AFP_LocalMatchAdapter=', '\n')+'\n'
+clip('function chooseLane(lane,','canvas.addEventListener')
+clip('function drawBattleCard(){','function renderBattleRoster(){')
+clip('function af274TutorialAdvance(step){','\n')+'\n'
+clip('function af36FillAllyHand(){','\n}')
+'\n}\n'
+clip('function af334SideOf(team){','\n')+'\n'
+clip('function af334CardCost(type,team){','\n')+'\n'
+clip('function af334UseNext(team,','function af334PortalDmg(')
+clip('function renderBattleRoster(){','  root.innerHTML=')+" rendered.push([...battleHandSlots]);}\n"
+clip("document.addEventListener('keydown',e=>{try{const tag=", "\n")+'\n'
+clip('function af276PollGamepad(ts){','\n')+'\n';
const click=clip("$('af274PauseBtn')?.addEventListener('click'",'\n');
const resumeClick=clip("$('af274Resume').addEventListener('click'",'\n');
const life=clip('function af274Pause(showOverlay=true){','function af274Resume(){')+clip('function af274Resume(){','\n');
const controls=life+'\n'+click+'\n'+resumeClick+'\n';
const recipe=require('./held-escape-edit.json');
a.equal(recipe.base,sha(raw));
const anchor=Buffer.from(recipe.old),i=raw.indexOf(anchor);
a(i>=0&&i===raw.lastIndexOf(anchor));
a.equal(crypto.createHash('sha256').update(raw.subarray(0,i)).update(recipe.new).update(raw.subarray(i+anchor.length)).digest('hex'),recipe.candidate);
a(body.includes(recipe.old));
const patched=body.replace(recipe.old,recipe.new);
a.equal(patched.replace(recipe.new,recipe.old),body);
const create=(W,H,scale,snippet)=>new Function('W','H','scale',`
let elapsed=1,playing=true,battlePaused=false,battleHandSlots=['other','valid'],afBattleDragState=null,
 selectedBattleCardId=null,selectedBattleSlot=-1,selectedBattleType='',selectedLane=2,laneChosen=true,tutorialStep=1,tutorialActive=false;
let gameMode='tower',last=0,lastPresentedFrame=0,pauseBeforeHide=false;const af274Settings={},performance={now:()=>15},panels={end:{classList:{add(){}}},hud:{classList:{remove(){}}},battleRoster:{},battlePickName:{},af274Pause:{hidden:true},af274Settings:{hidden:true},af274PauseBtn:buttonEl('pause'),af274Resume:buttonEl('resume'),af274OpenSettings:buttonEl('settings'),af274Quit:buttonEl('quit')},saveProfile=()=>{saves++;return true};let warnings=0,valid=true,rendered=[],saves=0,gold=5,play=[],notices=[],pending=[],events={},docs={},buttons={};
function buttonEl(id){return {tagName:'BUTTON',addEventListener:(k,f)=>(buttons[id+':'+k]??=[]).push(f)};}
const rect={left:33,top:14,width:W*scale,height:H*scale};
const o=(x,y)=>({clientX:rect.left+x*scale,clientY:rect.top+y*scale});
const window={addEventListener:(k,f)=>(events[k]??=[]).push(f)},
 document={hidden:false,addEventListener:(k,f)=>(docs[k]??=[]).push(f),querySelector:()=>({getBoundingClientRect:()=>({top:rect.top+250*scale})})},
 $=k=>k==='game'?{getBoundingClientRect:()=>rect}:panels[k]||null,setTimeout=f=>pending.push(f),
 updateBattleRosterLive=()=>{},updateHUD=()=>{},
 af274Audio=()=>{},af274Beep=()=>{},af274Vibrate=()=>{},af274TutorialShow=()=>{},
 af310FieldTop=()=>83,af310DragonOnField=()=>true,laneY=i=>[114,154,195][i],laneX=x=>x*W,
 af350DragBehindEnemyXs=()=>null,af214Squad=()=>null,afBattleGhostXs=(_t,_l,x)=>[x],
 showNotice=x=>notices.push(x),af274Toast=()=>warnings++;
let battleCardMap={other:{id:'other',type:'archer'},valid:{id:'valid',type:'warrior'},replacement:{id:'replacement',type:'ranger'},reserve:{id:'reserve',type:'ranger'}},battleDeckQueue=['replacement','reserve'],battleDiscardPile=[],af264AllyDraws=[];
const HERO_INFO={warrior:{name:'Warrior'},archer:{name:'Archer'},ranger:{name:'Ranger'}},cost={warrior:3,archer:2,ranger:2};
const energyCost=t=>cost[t], af327S={discount:0,armed:-1}, af327E={}, af214MemberCount=()=>1, MAX_UNITS=15, af331CombatUnitCount=()=>units.length;
const units=[],matchStats={deployed:0},af330Match={id:'fixture',seen:new Set(),log:[],seq:0};
const spawnSelectedHero=(type,lane)=>{units.push({heroType:type,lane,team:'ally',isRoster:true});return true;},af330Uid=u=>units.indexOf(u)+1,AFPReplay={cmd(){}};
const afV310BondSpend=()=>0,af333HandSize=()=>5,af330Rand=()=>0.5,MAX_BATTLE_ENERGY=12,AF333_TIMING={hand:{drawSec:1},energy:{capPerDraw:1}};
let af327LastActionMs=0,energyCap=5,battleDrawCount=0;
let af276LastPadPoll=0,af276LastPadButtons=[],af276PadLastLane=-1;
const pad={connected:true,buttons:Array.from({length:16},()=>({pressed:false})),axes:[0,0]},navigator={getGamepads:()=>[pad]};
let padTime=100;
 let cls=new Set(),capture=null;
 const button={classList:{add:c=>cls.add(c),remove:c=>cls.delete(c)},setPointerCapture:i=>capture=i,
 hasPointerCapture:i=>capture===i,releasePointerCapture:()=>capture=null};
 const card={id:'valid',type:'warrior'};
 function event(x,y,p=8,type='touch'){return {...o(x,y),pointerId:p,pointerType:type,button:0,isPrimary:true,cancelable:true,preventDefault(){}};}
`+snippet+`
function dispatch(target,name,event){for(const f of target[name]||[])f(event);}
return {put:(x,y,type)=>afBattleDragStart(event(x,y,8,type),button,card),
 ev:(name,x,y,p)=>dispatch(events,name,event(x,y,p)),
 touch:(x,y)=>dispatch(events,'touchend',{touches:[],changedTouches:[o(x,y)]}),
 key(key,target,repeat=false,activation=false){
  let prevented=false;const el=target?panels['af274'+{pause:'PauseBtn',resume:'Resume'}[target]]:null;
  dispatch(docs,'keydown',{key,target:el,repeat,preventDefault(){prevented=true;}});
  if(activation&&!prevented&&el)dispatch(buttons,target+':click');
  return prevented;
 },up(key){dispatch(docs,'keyup',{key});},online(kind){if(kind==='disguised')window.__AFPDisguisedMatchActive=true;else{window.__AFPUseModeNetworkV1=true;window.__AFPOnlineContext={active:true};}},click(id){dispatch(buttons,id+':click');},pad(i,axis=0){pad.buttons.forEach((b,j)=>b.pressed=j===i);pad.axes[0]=axis;af276PollGamepad(padTime);padTime+=100;},
 low(){gold=1;af327S.discount=1;},command(id){return AFP_LocalMatchAdapter.send({side:'ally',type:'playCard',cardId:id,lane:1,x:.2});},
 tune(discount){af327S.discount=discount;},fill(){elapsed+=1;af36FillAllyHand();},
 state(){return {warnings,battlePaused,saves,overlay:!panels.af274Pause.hidden,selectedBattleCardId,selectedBattleSlot,gold,notices:[...notices],hand:[...battleHandSlots],deployed:units.map(x=>x.heroType),rendered:[...rendered],tutorialStep,drag:!!afBattleDragState,pending:afBattleRosterRebuildPending,capture,cardEnergy:matchStats.cardEnergy||0};}};
`)(W,H,scale);

const rows=[];
for(const W of [740,800])for(const scale of [1,.75]){
 const run=(mode,fixed)=>{
  const x=create(W,360,scale,(fixed?patched:body)+controls);
  const states=[];
  if(mode==='offline-escape'){
   for(const [repeat,expect] of [[false,true],[true,fixed],[true,true]]){a(x.key('Escape',null,repeat));a.equal(x.state().battlePaused,expect);states.push(expect);}
   x.up('Escape');
   a(x.key('Escape',null,false));a(!x.state().battlePaused);states.push(false);
  }else if(mode==='online-authoritative'||mode==='online-disguised'){
   x.online(mode==='online-authoritative'?'authoritative':'disguised');
   for(const repeat of [false,true,true]){a(x.key('Escape',null,repeat));a(!x.state().battlePaused);}
   a.equal(x.state().warnings,3);a.equal(x.state().saves,0);
  }else if(mode==='enter-focus'){
   a(!x.key('Enter','pause',false,true));a(x.state().battlePaused);a.equal(x.state().selectedBattleCardId,'other');
   a(!x.key('Enter','resume',false,true));a(!x.state().battlePaused);
  }else {
   x.pad(9);x.pad(9);x.pad(9);a(x.state().battlePaused);a.equal(x.state().saves,1);
  }
  return {states,state:x.state()};
 };
 for(const mode of ['offline-escape','online-authoritative','online-disguised','enter-focus','gamepad']){
  const stock=run(mode,false),candidate=run(mode,true);
  if(mode==='offline-escape'){a.equal(stock.state.saves,2);a.equal(candidate.state.saves,1);a.equal(candidate.state.warnings,0);}
  else a.deepEqual(stock,candidate);
  rows.push({W,scale,mode,stock,candidate});
 }
}
console.log(JSON.stringify({base:recipe.base,candidate:recipe.candidate,rows,scope:'Exact key and gamepad handlers, offline pause/resume and online denial. Key repeat field and keyup simulated; native keyboard cadence/focus not asserted.'},null,2));
