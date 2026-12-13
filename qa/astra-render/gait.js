// QA injection only. Measure rendered sole references against the current rig transform.
window.gait={
 init(types){
   units.length=0;
   for(const [i,type] of types.entries()) for(const d of [1,-1]){
     const s=af329Stats(type,1);
     units.push({team:d===1?'ally':'enemy',lane:i%3,x:.5-d*.31,hp:s.hp,maxHp:s.hp,
      speed:d*s.speed,mass:s.mass,power:s.power,atk:s.atk,cd:.2,attackPeriod:s.period,
      phase:0,heroType:type,level:1,isRoster:true,facingDir:d});
   }
   draw(0);
 },
 run(){
   const rows=[],imgs=[];
   const tracks=units.slice(),sheet=document.createElement('canvas');
   sheet.width=6*160;sheet.height=2*164;
   const g=sheet.getContext('2d');
   for(let step=0;step<40;step++){
     const before=AF321.diag.cpuSkinBakes||0;
     tick(last+33.333);cancelAnimationFrame(af316Raf);
     const baked=(AF321.diag.cpuSkinBakes||0)-before;
     rows.push({step,baked,units:tracks.map(u=>[u.heroType,u.team,u.x,u._af321?.p,u._qa])});
     if(step>=12&&step<18)for(const [i,u] of tracks.slice(0,2).entries()){
        const v=u._vis;
        if(v)g.drawImage(canvas,Math.round(v.x*DPR)-80,Math.round(v.y*DPR)-140,160,164,(step-12)*160,i*164,160,164);
     }
   }
   return {rows,png:sheet.toDataURL().split(',')[1]};
 },
 types:()=>PREP_HERO_TYPES.slice(),
 capture(types){
   const c=document.createElement('canvas');c.width=3*192;c.height=200;
   const g=c.getContext('2d');
   const rows=types.map((t,i)=>{
     const u=units.find(v=>v.heroType===t&&v.team==='ally'),v=u?._vis;
     if(!v)return [t,null];
     const x=Math.round(v.x*DPR)-96,y=Math.round(v.y*DPR)-168;
     g.drawImage(canvas,x,y,192,200,i*192,0,192,200);
     return [t,u._af321?'rig':AFNewMinions.has(t)?'atlas':'custom',v.px,u._qa?.err];
   });
   return {rows,png:c.toDataURL().split(',')[1]};
 }
};
