window.lab={
 canvas, ctx, engine:AF321, pause:af274Pause, resume:af274Resume, exit:af274ExitBattle,
 start(){
   window.__AFPTrainingBypass=true;
   startGame('arena');
   cancelAnimationFrame(af316Raf);
   battlePaused=false;
   units.length=0;
 },
 setup(types){
   units.length=0;
   for(const [i,type] of types.entries()){
     const s=af329Stats(type,1);
     for(const d of [1,-1]){
       units.push({team:d===1?'ally':'enemy',lane:i%3,x:.5-d*.11,hp:s.hp,maxHp:s.hp,
         speed:d*s.speed,mass:s.mass,power:s.power,atk:s.atk,cd:.2,attackPeriod:s.period,
         phase:0,heroType:type,level:1,isRoster:true});
     }
   }
   draw();
 },
 step(n){
   for(let i=0;i<n;i++){tick(last+50);cancelAnimationFrame(af316Raf)}
   return units.map(u=>[u.heroType,u.team,u._vis?.px,u._afHits||0,u._af321?'rig':AFNewMinions.has(u.heroType)?'atlas':'other',u.trace]);
 },
 mode(mode){af321Mode=mode;window.__AF321_FORCE_2D=mode==='2d';draw()},
 status(){return [playing,battlePaused,elapsed,canvas.width,getComputedStyle(canvas).visibility,
   getComputedStyle(canvas).opacity,af321Mode,AF321.diag.fallback2d,AFNewMinions.loaded(),
   AFNewMinions.failed(),window.__afDrawErrors||0,window.__afLastDrawError]},
 mixed(){
   units.length=0;
   spawn('ally',0);spawn('enemy',1);
   for(const u of units)u.x=.47;
   const a=units[0];units.push({...a,lane:1,x:.52,heroType:'afn_ayaz_kalkanlisi',isRoster:true});
   draw();
 },
 redraw(){draw(0);return units.map(u=>[u._vis?.px,u._af321?.trail?.length])}
};
window.lab.rigTest=(flash)=>{
  units.length=0;
  for(let lane=0;lane<3;lane++){
    const type=['af37_kilicli_asker','af37_orman_okcu','af37_agir_zirhli'][lane];
    units.push({team:'ally',lane,heroType:type,x:.5,phase:0,hp:100,maxHp:100,
      isRoster:true,attackPeriod:1,cd:.3,hitFlash:flash});
  }
  draw(0);
  return [AF321.diag.cpuSkinDraws,AF321.diag.cpuSkinBakes,AF321.diag.rendererKind,AF321.diag.drawCalls];
};
