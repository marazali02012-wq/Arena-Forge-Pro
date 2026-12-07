from pathlib import Path
p=Path('index.html'); s=p.read_text()
def once(a,b):
 global s
 assert s.count(a)==1,(s.count(a),a)
 s=s.replace(a,b)
# Damage remains intact. Reduce only victim presentation, preserve directional attacks.
once("emit(key,cx,cy,px*(key==='heavy_impact'?1.20:1),{minor:true,flip:u.x>target.x,alpha:.86});",
     "emit(key,cx,cy,px*(key==='heavy_impact'?.65:.56),{minor:true,flip:u.x>target.x,alpha:.42,duration:.15});")
once("const hT=env.t-st.hurtAt,hurt=hT<0?0:hT<.05?hT/.05:Math.max(0,1-(hT-.05)/.2);",
     "const hT=env.t-st.hurtAt,hurt=.36*(hT<0?0:hT<.032?hT/.032:Math.max(0,1-(hT-.032)/.116));")
assert s.count("Math.min(.42,(u.hitFlash||0)/.18*.42)")==2
s=s.replace("Math.min(.42,(u.hitFlash||0)/.18*.42)","Math.min(.16,(u.hitFlash||0)/.18*.16)")
once("Math.min(.55,(u.hitFlash||0)/.18*.55)","Math.min(.17,(u.hitFlash||0)/.18*.17)")
s=s.replace("Math.max(0,Math.min(1,(u.hitFlash||0)/.16))",".38*Math.max(0,Math.min(1,(u.hitFlash||0)/.16))")
once("else if((u._af263HurtUntil||0)>now){typ='hurt';until=u._af263HurtUntil;kind='hit';}","// Victim hit is already shown on the sprite and by AFX; don't stack a shield-like outline.")
# Keep authored atlas frames; their hit pose no longer takes over movement for .32 s.
s=s.replace("now - st.hurtAt < .32", "now - st.hurtAt < .15")
# Actual deaths only, not expired summons, previews, barriers or bosses/commanders.
once("if(fallenUnits.length<16&&!u.isBarrier){const afpColBoss=", """if(af311UsesGrave(u)){
      const count=fallenUnits.length;
      if(count>=40){const oldest=fallenUnits.findIndex(f=>f.grave);if(oldest>=0)fallenUnits.splice(oldest,1);}
      const ref=af320Resolve(u);
      fallenUnits.push({grave:true,team:u.team,lane:u.lane,x:u.x,_af310VisualDX:af310ArcherVisualState.get(u)?.dx||0,
        graveYOffset:af304LaneDY((u._afSkeletonCloneSide||0)*af320BodyPx(ref,u.lane)*.15+af34034MeleeFlankOffset(u,af320BodyPx(ref,u.lane))),
        life:1.65,max:1.65,heroType:u.heroType||null,graveId:u.heroType||u.enemyType||u.unitType||ref.kind,ref});
    }else if(fallenUnits.filter(f=>!f.grave).length<16&&!u.isBarrier&&!u._expired){const afpColBoss=""")
once("}try{AFX.death(u);}catch(_){}if(u.team==='enemy'","}if(!af311UsesGrave(u)&&!u._expired){try{AFX.death(u);}catch(_){}}if(u.team==='enemy'")
once("function drawFallenUnits(dt){", """function af311UsesGrave(u){
  return !u.isBarrier&&!u.isBoss&&!u.isCommander&&!u._expired&&u.enemyType!=='boss';
}
const af311GraveCache=new Map();
function af311GraveArt(id,team){
  const key=team+'|'+id;
  if(af311GraveCache.has(key))return af311GraveCache.get(key);
  let seed=2166136261;
  for(let i=0;i<id.length;i++)seed=Math.imul(seed^id.charCodeAt(i),16777619)>>>0;
  const c=document.createElement('canvas');c.width=64;c.height=60;
  const g=c.getContext('2d');const blue=team==='ally';
  const edge=blue?'#88bbb9':'#dba993', inset=blue?'#466179':'#745260';
  const path=(points,fill)=>{g.beginPath();points.forEach(([x,y],i)=>i?g.lineTo(x,y):g.moveTo(x,y));g.closePath();g.fillStyle=fill;g.fill();};
  g.fillStyle='rgba(12,13,16,.45)';g.beginPath();g.ellipse(32,52,27,5,0,0,6.283);g.fill();
  path([[12,44],[44,44],[54,48],[48,54],[12,54],[7,50]],'#35323f');
  path([[12,44],[44,44],[54,48],[19,49],[7,50]],'#84818d');
  const shoulder=14+(seed%5)*2,crest=5+((seed>>>4)%4)*2;
  path([[16,48],[16,shoulder+4],[29,crest],[40,crest+2],[49,shoulder+5],[49,47],[39,52]],'#353b50');
  const stone=g.createLinearGradient(16,6,42,52);
  stone.addColorStop(0,'#c5c2c1');stone.addColorStop(.4,'#8c8d9d');stone.addColorStop(1,'#54576a');
  path([[16,48],[16,shoulder+4],[29,crest],[39,crest+3],[42,shoulder+7],[42,49]],stone);
  path([[21,43],[21,25],[30,17],[37,23],[37,43],[28,46]],inset);
  g.strokeStyle=edge;g.lineWidth=2;g.beginPath();
  if(seed&1){g.moveTo(29,22);g.lineTo(35,30);g.lineTo(28,37);g.lineTo(23,29);g.closePath();}
  else{g.moveTo(24,32);g.lineTo(30,23);g.lineTo(34,35);}
  g.stroke();
  g.fillStyle=edge;
  for(let i=0;i<6;i++)if(seed&(1<<(i+9)))g.fillRect(23+(i%3)*4,38+Math.floor(i/3)*3,2,2);
  if(af311GraveCache.size>=160)af311GraveCache.delete(af311GraveCache.keys().next().value);
  af311GraveCache.set(key,c);
  return c;
}
function af311DrawGrave(f,x,y,a){
  const img=af311GraveArt(String(f.graveId||f.heroType||'unit'),f.team);
  const w=Math.max(23,Math.min(32,af320BodyPx(f.ref,f.lane)*.61)), h=w*60/64;
  ctx.save();ctx.globalAlpha=Math.min(1,a*4.8);
  ctx.drawImage(img,x-w*.5,y+(f.graveYOffset||0)-h*.87,w,h);ctx.restore();
}
function drawFallenUnits(dt){""")
once("    fallenUnits=fallenUnits.slice(-12);","    const keep=new Set(fallenUnits.filter(f=>!f.grave).slice(-12));\n    fallenUnits=fallenUnits.filter(f=>f.grave||keep.has(f));")
once("    if(f.bossRig&&afp286DrawFallen(f,t,x,y))continue;", "    if(f.grave){if(f.life>0)af311DrawGrave(f,x,y,a);continue;}\n    if(f.bossRig&&afp286DrawFallen(f,t,x,y))continue;")
# Reduce simultaneous cosmetic impacts, only on dense frames. Never evict a spell.
once("function start(p,s){","""function start(p,s){
   if(p.unitImpact&&units.length>=16){
     const impactLimit=LOW_POWER_DEVICE?3:6;let impacts=0;
     for(const e of active)if(e.unitImpact&&++impacts>=impactLimit)return;
   }""")
once("alpha:.42,duration:.15}","alpha:.42,duration:.15,unitImpact:true}")
# Show the already-painted staging field instead of hiding it for image decode.
once("#stage.afp-entry-wait #game{visibility:hidden!important;opacity:0!important;pointer-events:none!important;}",
     "#stage.afp-entry-wait #game{pointer-events:none!important;}")
once("afpCanvasForScene.style.visibility='visible';try{ctx.clearRect(0,0,W,H);}catch(_){}",
     "afpCanvasForScene.style.visibility='visible';")
once("if(gameMode==='echo')af203StartEngine();last=performance.now();",
     "if(gameMode==='echo')af203StartEngine();draw(0);last=performance.now();")
once("if(!hasArenaArtwork){\n    // Do not cache",
     "if(!hasArenaArtwork){\n    // Fallback is opaque and painted; the transition can safely uncover it.\n    if(playing){window.__AFPBattleSceneFrameReady=true;stage.classList.remove('afp-entry-wait');}\n    // Do not cache")
Path('fixed.html').write_text(s)
