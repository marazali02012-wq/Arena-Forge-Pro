const fs=require('node:fs'),a=require('node:assert/strict'),crypto=require('node:crypto');
const src=fs.readFileSync(process.argv[2],'utf8'),sha=s=>crypto.createHash('sha256').update(s).digest('hex');
if(!process.argv.includes('--candidate'))a.equal(sha(src),'aec19030ea041b4445eff65043f61fcb78749d9642c470e564efdfa42fca19cd');
function clip(p,q){const i=src.indexOf(p),j=src.indexOf(q,i+p.length);a(i>=0&&j>i);return src.slice(i,j);}
let dragCode=clip('var afBattleRosterRebuildPending=false;', 'function afBattleGhostXs(');
if(process.argv.includes('--candidate')){const p=require('./patch.cjs');a(dragCode.includes(p.old));dragCode=dragCode.replace(p.old,p.next);}
const snippet=dragCode+clip('function afBattleResolveGhostPlacement(d)', 'function afBattleDrawGhost()');
const create=new Function('W','H','scale',`
let elapsed=1,playing=true,battlePaused=false,battleHandSlots=['valid'],afBattleDragState=null,
 selectedBattleCardId='old',selectedBattleSlot=2,selectedBattleType='prior',selectedLane=2,laneChosen=true,tutorialStep=3,tutorialActive=false;
let valid=true,render=0,energy=5,play=[],notices=[],pending=[],events={},docs={};
const rect={left:33,top:14,width:W*scale,height:H*scale};
const o=(x,y)=>({clientX:rect.left+x*scale,clientY:rect.top+y*scale});
const window={addEventListener:(k,f)=>events[k]=f},
 document={hidden:false,addEventListener:(k,f)=>docs[k]=f,querySelector:()=>({getBoundingClientRect:()=>({top:rect.top+250*scale})})},
 $=k=>k==='game'?{getBoundingClientRect:()=>rect}:null,setTimeout=f=>pending.push(f),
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
`+snippet+`
return {put:(x,y,type)=>afBattleDragStart(event(x,y,8,type),button,card),
 ev:(name,x,y,p)=>events[name]?.(event(x,y,p)),
 touch:(x,y)=>events.touchend({touches:[],changedTouches:[o(x,y)]}),
 hidden(){document.hidden=true;docs.visibilitychange();},
 paused(){battlePaused=true;},invalid(){valid=false;},refresh(){afBattleRosterRebuildPending=true;},
 flush(){while(pending.length)pending.shift()();},state(){return {play,energy,notices,render,drag:!!afBattleDragState,moved:afBattleDragState?.moved,preview:afBattleDragState?.preview,cls:[...cls],capture,selectedBattleCardId};}};
`);
const rows=[];
for(const W of [740,800])for(const scale of [1,.75]){
 const target=180,start=290,x=180;
 for(const variant of ['normal','short','exact','release-only','touch-only','release-cancel','release-out','stale-preview-out','bounds-left','bounds-bottom','pointercancel','touchcancel','wrong-pointer','blur','hidden','paused','revalidate','duplicate']){
  const e=create(W,360,scale);e.refresh();
  if(['short','exact'].includes(variant))e.put(x,target);
  else e.put(x,start,variant==='release-only'?'mouse':'touch');
  const call=(n,X,Y,p)=>e.ev(n,X,Y,p);
  if(variant==='short'||variant==='exact'){
   const delta=(variant==='short'?6.75:7)/scale;
   call('pointermove',x+delta,target);
   a.equal(e.state().moved,variant==='exact');
   call('pointerup',x+delta,target);
  }else{
   if(!['release-only','touch-only','release-cancel','release-out'].includes(variant))call('pointermove',x,target);
   if(variant==='release-only')call('pointerup',x,target);
   else if(variant==='touch-only'){e.touch(x,target);e.flush();}
   else if(variant==='release-cancel')call('pointercancel',x,target);
   else if(variant==='release-out')call('pointerup',W+10,target);
   else if(variant==='stale-preview-out')call('pointerup',W+10,target);
   else if(variant==='bounds-left')call('pointerup',W*.075-.1,target);
   else if(variant==='bounds-bottom')call('pointerup',x,248);
   else if(variant==='pointercancel'||variant==='touchcancel'||variant==='blur')call(variant,x,target);
   else if(variant==='wrong-pointer'){call('pointerup',x,target,9);a(e.state().drag);call('pointercancel',x,target);}
   else if(variant==='hidden')e.hidden();
   else if(variant==='paused'){e.paused();call('pointerup',x,target);}
   else if(variant==='revalidate'){e.invalid();call('pointerup',x,target);}
   else if(variant==='duplicate'){e.touch(x,target);call('pointerup',x,target);e.flush();call('pointerup',x,target);}
   else call('pointerup',x,target);
  }
  const r=e.state();a.equal(r.drag,false);a.equal(r.cls.length,0);a.equal(r.render,1);
  const desired=+['normal','exact','duplicate','release-only','touch-only'].includes(variant);
  a.equal(r.energy,5-r.play.length);a.equal(r.selectedBattleCardId,r.play.length?null:'old');
  rows.push({W,scale,variant,desired,...r});
 }
}
console.log(JSON.stringify(rows,null,2));const missed=rows.filter(r=>r.play.length!==r.desired);a.equal(missed.length,0,missed.map(r=>r.variant).join(','));
