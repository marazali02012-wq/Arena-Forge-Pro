const fs=require('fs'),vm=require('vm'),a=require('node:assert/strict'),{patch}=require('./cached-patch.cjs');
const raw=fs.readFileSync(process.argv[2],'utf8'),rows=[];
for(const safe of [false,true]){
 const s=safe?patch(raw):raw;
 const cut=(x,y)=>{const p=s.indexOf(x),q=s.indexOf(y,p);a(p>=0&&q>p,x);return s.slice(p,q);};
 const head=cut('function draw(dt=1/60){const af321T0','drawBackground();')+'}';
 const ordering=cut('const af320Order=units.slice();','/*CLAUDE-C3*/');
 const body=cut(' af320BodyOrder.forEach(u=>','afBattleDrawGhost();');
 const early=cut('function drawHero(u){','  const R=af320Resolve(u)');
 const dispatch=cut('  const afGhostAlpha=u._afBattleGhost?', '  if(u._afHealAt&&u._afHealAt!==st.healSeen)');
 const vis=cut('  u._vis={x,y,top,px,cls:R.cls,C,k2,blue};\n','function af323Reach');
 const pub=vis.slice(0,vis.lastIndexOf('}'));
 const cue=cut('    if(!P||!def.vis)continue;','  for(const f of af285Fx)').split('\n').slice(0,4).join('\n');
 const trace=[],u={heroType:'af37_alev_silahcisi',hp:100,_af285S:2,team:'enemy',lane:1,_af321:{}};
 const c={performance:{now:()=>0},af3711ResizePending:false,resize:()=>{trace.push('resize');c.viewX=740},viewX:800,
 AF285_WIND:1,AF285_CAST:2,AF285_CUE:{flame:u=>trace.push(['cue',u._vis?.muzzleX??'fallback'])},
 units:[u],af316Lane:1,elapsed:5,gameMode:'arena',playing:true,window:{},af321Mode:'2d',ctx:{save(){},restore(){}},af264Hidden:()=>!!u.hidden,af264Buried:()=>false,
 K:{name:u.heroType},M:[],AF321:{hasGL:()=>c.hasGL,push(){trace.push('gl')},skin2D(ctx,K,M,V){trace.push(['skin',V[4]]);u._af321.m36VisibleMuzzle=[V[4],10];return true;},draw2D(){trace.push('emergency');}},
 AF59_ACTIVE_SET:new Set([u.heroType]),af334DrawBarrier:()=>trace.push('barrier'),af316FlushLaneDepth(){},afM01DrawBakedAttack:()=>false,afTank2DDrawBakedAttack:()=>false,afBatchDraw2D:()=>false,LOW_POWER_DEVICE:false};
 vm.createContext(c);
 vm.runInContext(head+'\nfunction pass(skip){ draw(); '+ordering+' const af320BodyOrder=skip?[]:af320Order; '+body+' for(const u of units){const P={s:2,p:.3},def={vis:{cast:"flame"}};'+cue+' } }\n'+early+
 ' const st=u._af321,flash=null,outline=null,x=400,y=180,top=110,px=80,R={cls:"hero"},C={},k2=1,blue=false,V=[1,0,0,1,viewX,180],env={}; st.P={};'+dispatch+pub+' }',c);
 for(const variant of ['captured','captureTimer','hidden','absent','skip','barrier','resize','gl','forced2d','loss2d','resize-gl']){
  u._vis={muzzleX:101,muzzleY:10,m36CpuMuzzle:true};trace.length=0;
  Object.assign(u,{_afp177CaptiveBy:null,_afp177CaptiveUntil:0,hidden:false,isBarrier:false});
  Object.assign(c,{units:[u],af321Mode:'2d',hasGL:false,af3711ResizePending:false,viewX:800});
  c.window.__AF321_FORCE_2D=false;
  if(variant==='captured')u._afp177CaptiveBy={};
  if(variant==='captureTimer')u._afp177CaptiveUntil=6;
  if(variant==='hidden')u.hidden=true;
  if(variant==='absent')c.units=[];
  if(variant==='barrier')u.isBarrier=true;
  if(['resize','resize-gl'].includes(variant))c.af3711ResizePending=true;
  if(['gl','forced2d','loss2d','resize-gl'].includes(variant)){c.af321Mode='gl';c.hasGL=variant!=='loss2d';}
  if(variant==='forced2d')c.window.__AF321_FORCE_2D=true;
  c.pass(variant==='skip');
  const fx=trace.find(t=>Array.isArray(t)&&t[0]==='cue')?.[1];
  if(variant==='absent')a.equal(fx,undefined);
  else if(['captured','captureTimer','hidden','gl','resize-gl'].includes(variant))a.equal(fx,'fallback');
  else if(['barrier','skip'].includes(variant))a.equal(fx,safe?'fallback':101);
  else a.equal(fx,safe?(variant==='resize'?740:800):'fallback');
  rows.push({safe,variant,trace:[...trace]});
 }
}
console.log(JSON.stringify(rows,null,2));
