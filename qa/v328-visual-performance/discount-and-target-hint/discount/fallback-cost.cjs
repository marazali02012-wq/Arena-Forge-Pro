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
const recipe=require('./fallback-cost-edit.json');
a.equal(sha(raw),recipe.base);
const e=recipe.steps.map(({old,new:n})=>{const b=Buffer.from(old),i=raw.indexOf(b);a(i>=0&&i===raw.lastIndexOf(b));return {i,j:i+b.length,new:Buffer.from(n)};}).sort((a,b)=>a.i-b.i);
let at=0;const h=crypto.createHash('sha256');for(const x of e){a(x.i>=at);h.update(raw.subarray(at,x.i)).update(x.new);at=x.j;}h.update(raw.subarray(at));a.equal(h.digest('hex'),recipe.candidate);
const bond=clip(" te_bond:{n:'Kök Bereketi'"," te_roots:{n:'Kök Çekimi'");
a.match(bond,/cost:2,/);a.match(bond,/ops:\[\{k:'discount',a:2\}\]/);
const grants=clip('function afV310BondGrant(s,sp,','function afV310BondMesh(s){')
+clip('function af334Op(o,c){','/* v3.40.45 BUG-S3:').trim()+'\n';
const fixed=recipe.steps.reduce((s,x)=>{a(s.includes(x.old));return s.replace(x.old,x.new);},body);
a.equal([...recipe.steps].reverse().reduce((s,x)=>s.replace(x.new,x.old),fixed),body);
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
const energyCost=t=>cost[t], af327S={team:'ally',discount:0,armed:-1}, af327E={}, af214MemberCount=()=>1, MAX_UNITS=15, af331CombatUnitCount=()=>units.length;
const units=[],matchStats={deployed:0},af330Match={id:'fixture',seen:new Set(),log:[],seq:0};
const spawnSelectedHero=(type,lane)=>{units.push({heroType:type,lane,team:'ally',isRoster:true});return true;},af330Uid=u=>units.indexOf(u)+1,AFPReplay={cmd(){}};
const afV310BondOrigins=new WeakMap(),afV310BondReceipts=new WeakMap(),AF334_RHII_LEVEL_CAP=3,af334CapNextMinion=()=>true,af333HandSize=()=>5,af330Rand=()=>0.5,MAX_BATTLE_ENERGY=12,AF333_TIMING={hand:{drawSec:1},energy:{capPerDraw:1}};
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
 key(key,target){dispatch(docs,'keydown',{key,target,preventDefault(){}});},pad(i,axis=0){pad.buttons.forEach((b,j)=>b.pressed=j===i);pad.axes[0]=axis;af276PollGamepad(padTime);padTime+=100;},
 initialize(energy,bond){gold=energy;battleHandSlots=['valid','other'];
 if(bond)af334Op({k:'discount',a:2},{side:af327S,sp:{id:'te_bond'},me:true});
 },low(){gold=1;af327S.discount=1;},command(id){return AFP_LocalMatchAdapter.send({side:'ally',type:'playCard',cardId:id,lane:1,x:.2});},
 tune(discount){af327S.discount=discount;},fill(){elapsed+=1;af36FillAllyHand();},
 state(){return {discount:af327S.discount,selectedBattleCardId,selectedBattleSlot,gold,notices:[...notices],hand:[...battleHandSlots],deployed:units.map(x=>x.heroType),rendered:[...rendered],tutorialStep,drag:!!afBattleDragState,pending:afBattleRosterRebuildPending,capture,cardEnergy:matchStats.cardEnergy||0};}};
`)(W,H,scale);

const rows=[];
for(const W of [740,800])for(const scale of [1,.75])for(const device of ['keyboard','pad'])for(const mode of ['discount-only','discount-order','discount-zero','no-discount-empty','no-discount-order','no-discount-skip']){
 const run=variant=>{
  const x=create(W,360,scale,(variant?fixed:body)+grants);
  const total={'discount-only':1,'discount-order':2,'discount-zero':0,'no-discount-empty':1,'no-discount-order':3,'no-discount-skip':2}[mode];
  const discounted=mode.startsWith('discount');x.initialize(total,discounted);
  const before=x.state();a.equal(before.discount,discounted?2:0);
  if(device==='keyboard')x.key('Enter');else x.pad(0);
  const selected=x.state();a.equal(selected.gold,total);a.equal(selected.discount,before.discount);a.deepEqual(selected.hand,before.hand);
  const slot={'discount-only':variant?0:-1,'discount-order':variant?0:1,'discount-zero':-1,'no-discount-empty':-1,'no-discount-order':0,'no-discount-skip':1}[mode];
  a.equal(selected.selectedBattleSlot,slot);
  if(device==='keyboard')x.key('2');else x.pad(12);
  const final=x.state(),spent=slot<0?0:discounted?1:slot===0?3:2;
  a.equal(total-final.gold,spent);a.equal(final.cardEnergy,spent);
  a.deepEqual(final.deployed,slot<0?[]:[slot===0?'warrior':'archer']);
  a.equal(final.discount,slot<0?before.discount:0);
  return {slot,type:final.deployed[0]||null,spent};
 };
 const stock=run(false),candidate=run(true);
 if(!['discount-only','discount-order'].includes(mode))a.deepEqual(stock,candidate);
 rows.push({W,scale,device,mode,stock,candidate});
}
console.log(JSON.stringify({base:recipe.base,candidate:recipe.candidate,rows,scope:'Actual active Kök Bereketi operation invoked postcast; cost/selection/command/spend/discount consumption exact, base card cost, art/spawn and full spell timeline modeled.'},null,2));
