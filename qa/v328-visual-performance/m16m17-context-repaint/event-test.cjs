const fs=require('fs'),vm=require('vm'),assert=require('node:assert/strict'),hash=s=>require('crypto').createHash('sha256').update(s).digest('hex');
const base=fs.readFileSync(process.argv[2]==='-'?0:process.argv[2]), {gate}=require('./recipe.cjs');
const result=gate(base),candidate=process.argv[3]==='green',sum=result.source,s=candidate?result.s:base.toString();
const cut=(start,end)=>{const i=s.indexOf(start),j=s.indexOf(end,i+start.length);assert(i>=0&&j>i);return s.slice(i,j);};
const f=n=>cut('function '+n+'(', '\n}')+'\n}';
const fl=s.match(/const afFL3E=[^\n]+\nfunction afFL3\([^\n]+/)[0];
assert(s.includes('af320BodyOrder.forEach(u=>')&&s.includes('drawHero(u);}});afBattleDrawGhost()'));
const rows=[];
for(const [k,id] of [[13,'af37_iskelet_savasci'],[14,'af37_iskelet_kalkanli']])for(const face of [-1,1])for(const trigger of ['contextrestored','real-resize','unchanged-resize','restore-second','hurt','dead','stun','facing-change','offlane','special-or-normal','exception']){
 const events={},pixels=[], transforms=[],stage={clientWidth:740,clientHeight:360};
 let u;
 const c={stage,W:740,H:360,DPR:1,elapsed:1,playing:true,gameMode:'duel',AF321:{preferredDPR:()=>1,queueLength:()=>0},window:{__AFPBattleSceneFrameReady:true},canvas:{width:740,height:360,style:{},addEventListener(n,f){events[n]=f;}},ctx:{setTransform(...v){transforms.push(v);},save(){},restore(){},translate(){},scale(a){assert.equal(a,u.facingDir);},drawImage(_sprite,sx,sy,w){pixels.push(sy/w*4+sx/w);},globalAlpha:1},
 af324UpdateMovePacing(){},updateLaneMetrics(){},af264Hidden:()=>false,af264Buried:()=>false,af320Resolve:()=>({kind:'fixture',cls:'fixture'}),AF320_CLASSES:{fixture:{h:10}},af320BodyPx:()=>48,af285PoseDX:()=>0,af310ArcherVisualDX:()=>0,af304LaneDY:()=>0,af34034MeleeFlankOffset:()=>0,af285PoseDY:()=>0,afp177DrawHero:()=>false,afp179DrawHero:()=>false,af321Mode:'2d',af321Ready:()=>({meta:{base:100,b:{y:0}}}),af321Scale:()=>1,af285PoseOf:x=>x.special,AF285_WIND:1,AF285_CAST:2,af310DragonLayout:null,AF_LANE_CENTERS:[.315,.5,.685]};
 for(const n of [13,14]){c['afA'+n+'Sprite']={complete:true,naturalWidth:1024};c['afA'+n+'State']=new WeakMap();c['afA'+n+'Bounds']=Array(32).fill([0,30,256,230]);c.window['__A'+n+'Audit']=new WeakMap();}
 c.draw=dt=>{assert.equal(dt,0);c.drawHero(u);}; // isolated same body dispatch as real scene loop
 vm.createContext(c);vm.runInContext(fl+'\n'+f('resize')+'\n'+f('laneY')+'\n'+s.match(/^function laneX[^\n]+/m)[0]+'\n'+cut('let battlefieldCacheCanvas=null','/* v3.19 FULL VISUAL REBUILD')+f('afA13Draw')+f('afA14Draw')+'\n'+cut('function drawHero(u){','  if(u.heroType===\'af37_tas_devi\'')+'}',c);
 u={heroType:id,team:face===1?'ally':'enemy',facingDir:face,x:.45,lane:1,hp:100};c.drawHero(u);c.elapsed+=.016;u.x+=face*.012;c.drawHero(u);
 const audit=c.window['__A'+k+'Audit'],st=c['afA'+k+'State'].get(u), before=audit.get(u),gait=st.gait,x=u.x,t=c.elapsed;
 assert.equal(before.key,'walk');const initial=pixels.length;
 if(trigger==='real-resize'||trigger==='unchanged-resize'){
   if(trigger==='real-resize')stage.clientWidth=800;
   c.resize({type:'resize'});
 }else if(trigger==='exception'){
   const saved=c.draw;c.draw=()=>{throw Error('fixture')};
   assert.throws(()=>events.contextrestored(),/fixture/);
   c.draw=saved;c.drawHero(u); // regular same-time paint must not see leaked restore flag
 }else {
   if(trigger==='hurt') u.hp--;
   if(trigger==='dead') u.hp=0;
   if(trigger==='stun')u.stunUntil=t+.2;
   if(trigger==='facing-change') u.facingDir=-face;
   if(trigger==='offlane')u.lane=2;
   if(trigger==='special-or-normal'){if(k===14)u.special={s:2,p:.6};else u._afA13ContactAt=t;}
   events.contextrestored();
   if(trigger==='restore-second') {
     assert.equal(audit.get(u).key,candidate?'walk':'idle');
     events.contextrestored();
   }
 }
 const after=audit.get(u);
 assert.equal(u.x,x);assert.equal(c.elapsed,t);assert.equal(st.gait,gait);
 if(trigger==='unchanged-resize'||trigger==='dead'){assert.equal(initial,pixels.length);}
 else if(trigger==='hurt'){assert.equal(after.key,'hurt');}
 else if(trigger==='special-or-normal'){assert.equal(after.key,k===14?'guard':'normal');}
 else {
   assert.equal(pixels.length,initial+(trigger==='restore-second'?2:1));
   assert.equal(after.key,candidate&&['contextrestored','restore-second'].includes(trigger)?'walk':'idle');
   if(after.key==='walk')assert.equal(before.frame,after.frame);
 }
 if(['contextrestored','restore-second','real-resize','unchanged-resize','exception'].includes(trigger)){
   c.elapsed+=.016;u.x+=face*.010;c.drawHero(u);assert.equal(audit.get(u).key,'walk');
 }
 rows.push({k,face,trigger,before:before.frame,after:after.frame,newDraw:pixels.length-initial,gaitBefore:gait,next:audit.get(u).frame});
}
console.log(JSON.stringify({sha:sum,candidate,output:candidate?result.output:sum,rows,scope:"Exact resize/context-restored listeners and drawHero A13/A14 dispatch in VM, fixture canvas; no actual device delivery or raster."}));
