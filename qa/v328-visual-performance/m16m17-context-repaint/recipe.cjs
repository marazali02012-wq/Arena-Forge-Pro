const a=require('node:assert/strict'),fs=require('node:fs'), hash=x=>require('node:crypto').createHash('sha256').update(x).digest('hex');
const bases=['aec19030ea041b4445eff65043f61fcb78749d9642c470e564efdfa42fca19cd','54ba781a9f15525d13366a3974449355369cfa19a7d33c75525ac1ce0d1410e8','c36edf5c424f5d725bbbb9d0b0cd70abd5ac82e54243b3a0507c724a950ec890'];
const restore=`let battlefieldCacheCanvas=null,battlefieldCacheKey='',battlefieldBackgroundRenders=0;
// Restoring a 2D context resets its backing pixels and transform. Paused
// battles do not have a rendering tick to repair this frame automatically.
canvas.addEventListener('contextrestored',()=>{
  battlefieldCacheCanvas=null;battlefieldCacheKey='';
  ctx.setTransform(DPR,0,0,DPR,0,0);
  if(playing&&window.__AFPBattleSceneFrameReady)draw(0);
});`;
const pairs=[[restore,restore.replace("canvas.addEventListener('contextrestored',()=>{","let afA1314ContextRepaint=false;\ncanvas.addEventListener('contextrestored',()=>{").replace("if(playing&&window.__AFPBattleSceneFrameReady)draw(0);",`if(playing&&window.__AFPBattleSceneFrameReady){
    const prior=afA1314ContextRepaint;
    afA1314ContextRepaint=true;
    try{draw(0)}finally{afA1314ContextRepaint=prior}
  }`)]];
for(const k of [13,14]){
 const old=` const d=(u.x-st.x)*facing,moving=st.lane===u.lane&&d>.00001&&d<.13;
 if(!afFL3(st,'a${k}',x,px,facing,moving)&&moving)st.gait=(st.gait+d/.065)%1;`;
 const neu=` const d=(u.x-st.x)*facing,advance=st.lane===u.lane&&d>.00001&&d<.13;
 const canRepaint=afA1314ContextRepaint&&d===0&&st.lane===u.lane&&st.hp===u.hp&&(u.stunUntil||0)<=elapsed
   &&st.restoreWalkTime===elapsed&&st.restoreWalkX===x&&st.restoreWalkY===y&&st.restoreWalkPx===px&&st.restoreWalkFacing===facing;
 const moving=advance||canRepaint;
 if(!afFL3(st,'a${k}',x,px,facing,advance)&&advance)st.gait=(st.gait+d/.065)%1;`;
 // Cache only the rendered walk in the current view; any higher-priority draw invalidates it.
 const end=k===13?` else if(moving){key='walk';frame=4+Math.min(3,Math.floor(st.gait*4));}`: ` else if(moving){key='walk';frame=3+Math.min(3,Math.floor(st.gait*4));}`;
 const oldFull=old; pairs.push([oldFull,neu]);
 // Unique legacy key is included in the following atlas-specific box anchor.
 const box=`\n const box=afA${k}Bounds[frame]`;
 pairs.push([end+box,end+`\n if(key==='walk'){st.restoreWalkTime=elapsed;st.restoreWalkX=x;st.restoreWalkY=y;st.restoreWalkPx=px;st.restoreWalkFacing=facing;}
 else st.restoreWalkTime=null;`+box]);
}
function rewrite(s, reverse=false){
 const offsets=[];
 for(const pair of reverse?[...pairs].reverse():pairs){
  const [old,neu]=reverse?[...pair].reverse():pair;
  const i=s.indexOf(old);a(i>=0&&i===s.lastIndexOf(old),'anchor must be unique');
  offsets.push({offset:Buffer.byteLength(s.slice(0,i)),old:Buffer.byteLength(old),new:Buffer.byteLength(neu)});
  s=s.slice(0,i)+neu+s.slice(i+old.length);
 }
 return {s,offsets};
}
function gate(raw){const source=hash(raw);a(bases.includes(source),'unexpected full input SHA');const input=raw.toString('utf8');a(Buffer.from(input).equals(raw),'non-UTF8 source');const result=rewrite(input);a.equal(rewrite(result.s,true).s,input);return {...result,source,output:hash(result.s)};}
if(require.main===module){
 const {source,output,offsets}=gate(fs.readFileSync(process.argv[2]==='-'?0:process.argv[2]));
 console.log(JSON.stringify({source,output,offsets,inverse:source},null,2));
}
module.exports={gate,hash,bases,pairs};
