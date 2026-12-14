const fs=require('node:fs'),a=require('node:assert/strict'),crypto=require('node:crypto');
const base=fs.readFileSync(process.argv[2]),manifest=require(process.argv[3]);
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
a.equal(sha(base),'54ba781a9f15525d13366a3974449355369cfa19a7d33c75525ac1ce0d1410e8');
const rowsEdits=[...manifest.changes.map(({old,new:n})=>[old,n]), require(process.argv[4])].map(([x,y])=>[Buffer.from(x),Buffer.from(y)]).map(([o,n])=>{const i=base.indexOf(o);a(i>=0&&i===base.lastIndexOf(o));return {i,o,n};}).sort((x,y)=>x.i-y.i);
const hash=crypto.createHash('sha256');let at=0;
for(const {i,o,n} of rowsEdits){a(i>=at);hash.update(base.subarray(at,i)).update(n);at=i+o.length;}
hash.update(base.subarray(at));a.equal(hash.digest('hex'),'aec19030ea041b4445eff65043f61fcb78749d9642c470e564efdfa42fca19cd');
function clip(p,q){
 const i=base.indexOf(p),j=base.indexOf(q,i+p.length);a(i>=0&&j>i);
 let chunk=base.subarray(i,j).toString();
 for(const e of rowsEdits) if(e.i>=i&&e.i<j)chunk=chunk.replace(e.o.toString(),e.n.toString());
 return chunk;
}
const snippet=clip('var afBattleRosterRebuildPending=false;', 'function afBattleGhostXs(')+clip('function afBattleResolveGhostPlacement(d)', 'function afBattleDrawGhost()');
const create=new Function('W','H','scale',`
let elapsed=1,playing=true,battlePaused=false,battleHandSlots=['A','B','C'],afBattleDragState=null,
 selectedBattleCardId='old',selectedBattleSlot=2,selectedBattleType='prior',selectedLane=2,laneChosen=true,tutorialStep=3,tutorialActive=false;
let behind=null,valid=true,render=0,energy=5,play=[],notices=[],pending=[],events={},docs={};
const rect={left:33,top:14,width:W*scale,height:H*scale};
const o=(x,y)=>({clientX:rect.left+x*scale,clientY:rect.top+y*scale});
const window={addEventListener:(k,f)=>events[k]=f},
 document={hidden:false,addEventListener:(k,f)=>docs[k]=f,querySelector:()=>({getBoundingClientRect:()=>({top:rect.top+250*scale})})},
 $=k=>k==='game'?{getBoundingClientRect:()=>rect}:null,setTimeout=f=>pending.push(f),
 renderBattleRoster=()=>render++,updateBattleRosterLive=()=>{},updateHUD=()=>{},
 af274Audio=()=>{},af274Beep=()=>{},af274Vibrate=()=>{},af274TutorialAdvance=()=>{},
 af310FieldTop=()=>83,af310DragonOnField=()=>true,laneY=i=>[114,154,195][i],laneX=x=>x*W,
 af350DragBehindEnemyXs=()=>behind,af214Squad=()=>null,afBattleGhostXs=(_t,_l,x,b)=>b?behind:[x],
 af330ValidateAllyPlay=()=>({ok:valid,code:valid?'ok':'energy'}),
 showNotice=x=>notices.push(x),
 chooseLane=(...args)=>{play.push({card:selectedBattleCardId,slot:selectedBattleSlot,args});energy--;selectedBattleCardId=null;selectedBattleSlot=-1;selectedBattleType=null;return true;};
 let cls=new Set(),capture=null;
 const button={classList:{add:c=>cls.add(c),remove:c=>cls.delete(c)},setPointerCapture:i=>capture=i,
 hasPointerCapture:i=>capture===i,releasePointerCapture:()=>capture=null};
 const card=id=>({id,type:'afn_sicrayan_kocbasi'});
 function event(x,y,p=8,type='touch'){return {...o(x,y),pointerId:p,pointerType:type,button:0,isPrimary:true,cancelable:true,preventDefault(){}};}
`+snippet+`
return {put:(x,y,id='C',type='touch')=>afBattleDragStart(event(x,y,8,type),button,card(id)),
 rear:x=>{behind=x;},stage(){const d=afBattleDragState;d.result=afBattleResolveGhostPlacement(d);d.ghostUnits=[{fake:true}];return d.result;},
 snap:()=>afBattleDragState,
 ev:(name,x,y,p)=>events[name]?.(event(x,y,p)),
 touch:(x,y,n=0)=>events.touchend({touches:Array(n).fill({}),changedTouches:[o(x,y)]}),
 hidden(){document.hidden=true;docs.visibilitychange();},
 paused(){battlePaused=true;},invalid(){valid=false;},refresh(){afBattleRosterRebuildPending=true;},
 flush(){while(pending.length)pending.shift()();},state(){return {play,energy,notices,render,drag:!!afBattleDragState,moved:afBattleDragState?.moved,preview:afBattleDragState?.preview,cls:[...cls],capture,selectedBattleCardId};}};
`);
const rows=[];
for(const W of [740,800])for(const scale of [1,.75])for(const variant of ['old-valid-rear-disappears','old-invalid-now-valid-rear','new-lane-overrides-preview','cancel-ignores-old-preview','old-timeout-new-card','touchend-other-finger-still-down','quick-pointer-overrides-scheduled-touch']){
 const e=create(W,360,scale),front=W*.30,back=W*.70,y=154;
 e.put(front,290,'C');
 const p=(n,x,y)=>e.ev(n,x,y,8);
 let ghost,want;
 if(variant==='old-valid-rear-disappears'){
   e.rear([.66,.69]);p('pointermove',back,y);ghost=e.stage();a(ghost.valid);
   e.rear(null);p('pointerup',back,y);want=null;
 }else if(variant==='old-invalid-now-valid-rear'){
   p('pointermove',back,y);ghost=e.stage();a(!ghost.valid);
   e.rear([.61,.63]);p('pointerup',back,195);want={card:'C',slot:2,lane:2,mode:'drag-behind',xs:[.61,.63]};
 }else if(variant==='new-lane-overrides-preview'){
   p('pointermove',front,114);ghost=e.stage();a.equal(ghost.lane,0);
   p('pointerup',front,195);want={card:'C',slot:2,lane:2,mode:'drag',xs:null};
 }else if(variant==='cancel-ignores-old-preview'){
   p('pointermove',front,y);ghost=e.stage();a(ghost.valid);const old=e.snap();
   p('pointercancel',front,195);a.equal(old.result,null);a.equal(old.ghostUnits.length,0);want=null;
 }else if(variant==='old-timeout-new-card'){
   p('pointermove',front,y);ghost=e.stage();e.touch(front,y);p('pointercancel',front,y);
   e.put(front,291,'B');e.flush();a(e.state().drag);a.equal(e.state().play.length,0);
   p('pointerup',front,195);want={card:'B',slot:1,lane:2,mode:'drag',xs:null};
 }else if(variant==='touchend-other-finger-still-down'){
   p('pointermove',front,y);ghost=e.stage();e.touch(front,y,1);e.flush();a(e.state().drag);
   p('pointerup',front,114);want={card:'C',slot:2,lane:0,mode:'drag',xs:null};
 }else{
   e.touch(front,114);p('pointerup',front,195);e.flush();want={card:'C',slot:2,lane:2,mode:'drag',xs:null};
 }
 const r=e.state();a.equal(r.drag,false);a.equal(r.cls.length,0);
 a.equal(r.play.length,want?1:0);a.equal(r.energy,want?4:5);a.equal(r.selectedBattleCardId,want?null:'old');
 if(want){const w=r.play[0];a.deepEqual({card:w.card,slot:w.slot,lane:w.args[0],mode:w.args[1],xs:w.args[3]},want);}
 rows.push({W,scale,variant,played:r.play,energy:r.energy,priorPreview:ghost?{ok:ghost.valid,lane:ghost.lane}:null});
}
console.log(JSON.stringify(rows,null,2));
