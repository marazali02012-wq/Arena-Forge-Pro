function replaceOne(s,from,to){
 const i=s.indexOf(from);
 if(i<0||s.indexOf(from,i+from.length)>=0)throw Error('missing or nonunique exact R4 marker');
 return s.slice(0,i)+to+s.slice(i+from.length);
}
function skin(s){
 s=replaceOne(s,'     e=n;e.hits=hits;e.tick=tick;e.scale=V[0];e.lane=key.lane;',`     e=n;e.hits=hits;e.tick=tick;e.scale=V[0];e.lane=key.lane;
     if(key.heroType==='af37_alev_silahcisi'&&K.name===key.heroType&&!key._afBattleGhost){
       const m=muzzlePoint(K,M,[1,0,0,1,0,0]);
       if(Number.isFinite(m[0])&&Number.isFinite(m[1]))e.m36Muzzle=m;
     }`);
 return replaceOne(s,' diag.cpuSkinDraws=(diag.cpuSkinDraws||0)+1;return true;',` if(st&&e.m36Muzzle&&key.heroType==='af37_alev_silahcisi'&&K.name===key.heroType&&!key._afBattleGhost){
   const [mx,my]=e.m36Muzzle;
   st.m36VisibleMuzzle=[V[4]+shift+V[0]*mx,V[5]+V[3]*my];
 }
 diag.cpuSkinDraws=(diag.cpuSkinDraws||0)+1;return true;`);
}
function publish(s){
 const before='  const afGhostAlpha=u._afBattleGhost?(u._afBattleGhostValid?.58:.34):1;\n  if(af321Mode';
 s=replaceOne(s,before,'  const afGhostAlpha=u._afBattleGhost?(u._afBattleGhostValid?.58:.34):1;\n  if(u.heroType===\'af37_alev_silahcisi\')st.m36VisibleMuzzle=null;\n  if(af321Mode');
 const vis='  u._vis={x,y,top,px,cls:R.cls,C,k2,blue};\n}\nfunction af323Reach';
 return replaceOne(s,vis,`  u._vis={x,y,top,px,cls:R.cls,C,k2,blue};
  if(u.heroType==='af37_alev_silahcisi'&&!u._afBattleGhost&&(u._af285S===AF285_WIND||u._af285S===AF285_CAST)&&st.m36VisibleMuzzle){
    const [mx,my]=st.m36VisibleMuzzle;
    if(Number.isFinite(mx)&&Number.isFinite(my)){u._vis.muzzleX=mx;u._vis.muzzleY=my;u._vis.m36CpuMuzzle=true;}
  }
}
function af323Reach`);
}
function frameReset(s){
 const marker='const af320Order=units.slice();/*CLAUDE-C3*/';
 return replaceOne(s,marker,
   'const af320Order=units.slice();\n'+
   " for(const u of af320Order)if(u?.heroType==='af37_alev_silahcisi'&&u._vis?.m36CpuMuzzle){delete u._vis.muzzleX;delete u._vis.muzzleY;delete u._vis.m36CpuMuzzle;}\n"+
   '/*CLAUDE-C3*/');
}
function patch(s){return frameReset(publish(skin(s)));}
module.exports={skin,publish,patch};
if(require.main===module){
 const fs=require('node:fs'),hash=require('node:crypto').createHash;
 const input=fs.readFileSync(process.argv[2]);if(hash('sha256').update(input).digest('hex')!=='c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743')throw Error('not exact R4');
 if(!process.argv[3]||process.argv[2]===process.argv[3])throw Error('must use independent output');
 fs.writeFileSync(process.argv[3],patch(input.toString()),{flag:'wx'});
}
