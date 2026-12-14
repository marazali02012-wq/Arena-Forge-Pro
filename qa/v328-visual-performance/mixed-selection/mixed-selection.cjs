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
const recipe=require('./mixed-selection-edit.json');
a.equal(recipe.base,sha(raw));
const edits=recipe.steps.map(({old,new:n})=>{old=Buffer.from(old);const i=raw.indexOf(old);a(i>=0&&i===raw.lastIndexOf(old));return {i,j:i+old.length,new:Buffer.from(n)};}).sort((a,b)=>a.i-b.i);
let offset=0;const h=crypto.createHash('sha256');
for(const e of edits){a(e.i>=offset);h.update(raw.subarray(offset,e.i)).update(e.new);offset=e.j;}
h.update(raw.subarray(offset));a.equal(h.digest('hex'),recipe.candidate);
const fixedBody=recipe.steps.reduce((s,e)=>{a(s.includes(e.old));return s.replace(e.old,e.new);},body);
a.equal([...recipe.steps].reverse().reduce((s,e)=>s.replace(e.new,e.old),fixedBody),body);
const create=(W,H,scale,snippet)=>new Function('W','H','scale',`
let elapsed=1,playing=true,battlePaused=false,battleHandSlots=['other','valid'],afBattleDragState=null,
 selectedBattleCardId=null,selectedBattleSlot=-1,selectedBattleType='',selectedLane=2,laneChosen=true,tutorialStep=1,tutorialActive=false;
let gameMode='duel',last=0,lastPresentedFrame=0,pauseBeforeHide=false;const af274Settings={},performance={now:()=>15},panels={end:{classList:{add(){}}},hud:{classList:{remove(){}}},battleRoster:{},battlePickName:{},af274Pause:{hidden:true},af274Settings:{hidden:true},af274PauseBtn:{addEventListener:(k,f)=>(buttons[k]??=[]).push(f)}},saveProfile=()=>{saves++;return true};let valid=true,rendered=[],saves=0,gold=5,play=[],notices=[],pending=[],events={},docs={},buttons={};
const rect={left:33,top:14,width:W*scale,height:H*scale};
const o=(x,y)=>({clientX:rect.left+x*scale,clientY:rect.top+y*scale});
const window={addEventListener:(k,f)=>(events[k]??=[]).push(f)},
 document={hidden:false,addEventListener:(k,f)=>(docs[k]??=[]).push(f),querySelector:()=>({getBoundingClientRect:()=>({top:rect.top+250*scale})})},
 $=k=>k==='game'?{getBoundingClientRect:()=>rect}:panels[k]||null,setTimeout=f=>pending.push(f),
 updateBattleRosterLive=()=>{},updateHUD=()=>{},
 af274Audio=()=>{},af274Beep=()=>{},af274Vibrate=()=>{},af274TutorialShow=()=>{},
 af310FieldTop=()=>83,af310DragonOnField=()=>true,laneY=i=>[114,154,195][i],laneX=x=>x*W,
 af350DragBehindEnemyXs=()=>null,af214Squad=()=>null,afBattleGhostXs=(_t,_l,x)=>[x],
 showNotice=x=>notices.push(x);
let battleCardMap={other:{id:'other',type:'archer'},valid:{id:'valid',type:'warrior'},replacement:{id:'replacement',type:'ranger'},reserve:{id:'reserve',type:'ranger'}},battleDeckQueue=['replacement','reserve'],battleDiscardPile=[],af264AllyDraws=[];
const HERO_INFO={warrior:{name:'Warrior'},archer:{name:'Archer'},ranger:{name:'Ranger'}},cost={warrior:3,archer:2,ranger:2};
const energyCost=t=>cost[t], af327S={discount:0,armed:-1}, af327E={}, af214MemberCount=()=>1, MAX_UNITS=15, af331CombatUnitCount=()=>units.length;
const units=[],matchStats={deployed:0},af330Match={id:'fixture',seen:new Set(),log:[],seq:0};
const spawnSelectedHero=(type,lane)=>{if(rejectSpawn)return false;units.push({heroType:type,lane,team:'ally',isRoster:true});return true;},af330Uid=u=>units.indexOf(u)+1,AFPReplay={cmd(){}};
const afV310BondSpend=()=>0,af333HandSize=()=>5,af330Rand=()=>0.5,MAX_BATTLE_ENERGY=12,AF333_TIMING={hand:{drawSec:1},energy:{capPerDraw:1}};
let af327LastActionMs=0,energyCap=5,battleDrawCount=0;
let af276LastPadPoll=0,af276LastPadButtons=[],af276PadLastLane=-1;
const pad={connected:true,buttons:Array.from({length:16},()=>({pressed:false})),axes:[0,0]},navigator={getGamepads:()=>[pad]};
let padTime=100;
 let rejectSpawn=false;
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
 key(key,target){dispatch(docs,'keydown',{key,target,preventDefault(){}});},pad(i,axis=0){pad.buttons.forEach((b,j)=>b.pressed=j===i);pad.axes[0]=axis;af276PollGamepad(padTime);padTime+=100;},
 fund(){gold=7;},reject(){rejectSpawn=true;},low(){gold=1;af327S.discount=1;},command(id){return AFP_LocalMatchAdapter.send({side:'ally',type:'playCard',cardId:id,lane:1,x:.2});},
 tune(discount){af327S.discount=discount;},fill(){elapsed+=1;af36FillAllyHand();},
 state(){return {selectedBattleCardId,selectedBattleSlot,gold,notices:[...notices],hand:[...battleHandSlots],deployed:units.map(x=>x.heroType),rendered:[...rendered],tutorialStep,drag:!!afBattleDragState,pending:afBattleRosterRebuildPending,capture,cardEnergy:matchStats.cardEnergy||0};}};
`)(W,H,scale);

const rows=[];
for(const W of [740,800])for(const scale of [1,.75])for(const device of ['keyboard','pad'])for(const mode of ['baseline-valid','same-consumed','keep-new','keep-shifted','failed-apply-new','false-zero']){
 const run=(fixed)=>{
  const e=create(W,360,scale,fixed?fixedBody:body);
  const select=()=>device==='keyboard'?e.key('Enter'):e.pad(0);
  const lane=()=>device==='keyboard'?e.key('1'):e.pad(14);
  if(mode==='same-consumed'||mode==='keep-shifted'){
    if(device==='keyboard'){e.fund();a(e.command('other').ok);}
    else {select();e.pad(-1);}
    select();if(device==='pad')e.pad(-1);
    a.equal(e.state().selectedBattleCardId,'valid');
  }
  e.put(180,290);e.ev('pointermove',180,180);
  if(mode==='same-consumed')lane();
  if(mode==='keep-shifted'&&device==='pad')a(e.command('other').ok);
  if(mode==='keep-new'||mode==='failed-apply-new')select();
  if(mode==='false-zero')e.low();
  if(mode==='failed-apply-new')e.reject();
  const atDrop=e.state();
  const event=mode==='keep-new'||mode==='keep-shifted'?'pointercancel':'pointerup';
  e.ev(event,180,180);
  const after=e.state();
  a(!after.drag);a.equal(after.capture,null);
  a.equal(after.deployed.length-atDrop.deployed.length,mode==='baseline-valid'?1:0);
  a.equal(atDrop.gold-after.gold,mode==='baseline-valid'?3:0);
  if(mode==='same-consumed'){
   a.equal(after.selectedBattleCardId,fixed?null:'valid');
   a(!after.hand.includes('valid'));
   if(device==='keyboard'){e.fill();select();a.equal(e.state().selectedBattleCardId,fixed?'replacement':'valid');}
  }
  if(mode==='keep-shifted'){a.equal(after.selectedBattleCardId,'valid');a.equal(after.selectedBattleSlot,device==='pad'&&!fixed?1:0);}
  if(mode==='keep-new'||mode==='failed-apply-new')a.equal(after.selectedBattleCardId,fixed?'other':null);
  if(mode==='false-zero'||mode==='baseline-valid')a.equal(after.selectedBattleCardId,null);
  return {after,atDrop};
 };
 const stock=run(false),candidate=run(true);
 if(mode==='false-zero'||mode==='baseline-valid')a.deepEqual(stock,candidate);
 rows.push({W,scale,device,mode,stock:{id:stock.after.selectedBattleCardId,slot:stock.after.selectedBattleSlot},candidate:{id:candidate.after.selectedBattleCardId,slot:candidate.after.selectedBattleSlot},spend:stock.atDrop.gold-stock.after.gold});
}
console.log(JSON.stringify({base:recipe.base,candidate:recipe.candidate,rows,scope:'Exact key/gamepad/drag/validation/command. DOM and spawn sink controlled; no native or full game claim.'},null,2));
