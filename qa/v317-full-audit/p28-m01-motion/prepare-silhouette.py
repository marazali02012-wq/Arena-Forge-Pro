"""Generate an isolated QA capture runner; patched game stays in memory only."""
from pathlib import Path
import argparse
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('original_capture',type=Path);p.add_argument('output_runner',type=Path);a=p.parse_args()
s=a.original_capture.read_text()
edits=[
 ("const id='af37_kilicli_asker';let actors=[],hits=[],baseErrors=0;",
 """const id='af37_kilicli_asker';let actors=[],hits=[],baseErrors=0;
 window.__qaSilhouetteDrawRows=[];
 window.__qaSilhouetteDepth=(mode,order)=>{
   window.__qaSilhouetteDrawRows=order.map((u,rank)=>({u,rank,mode,x:u.x,lane:u.lane,team:u.team,id:u.heroType,side:u._afSkeletonCloneSide,group:u._af290Group}));
 };
 const silhouette=()=>window.__qaSilhouetteDrawRows.map(({u,...rank})=>{
   const st=u._af321, v=u._vis;
   if(u.heroType!==id||!st?.K||!st?.V||!v)return {...rank,actor:actors.indexOf(u),rig:false};
   const {K,M,V}=st, {rig:R}=K, B=AF321.BONES;
   const at=(bone,x,y)=>{const q=AF321.apply(M,bone*6,x,y);return [V[0]*q[0]+V[4],V[3]*q[1]+V[5]];};
   const h=R.shd.h==='R'?1:0, rect=R.shd, [cx,cy]=rect.c;
   return {...rank,actor:actors.indexOf(u),rig:true,handledBy:st.__qaSilhouettePath??'unknown',head:at(B.HEAD,...R.hd),headRadius:R.hr*Math.abs(V[0]),
     chest:at(B.CHEST,(R.nk[0]+R.pv[0])/2,(R.nk[1]+R.pv[1])/2),
     shieldHand:at(B.FA[h],...R[h?'hR':'hL']),shieldSocket:at(B.WP[h],...R[h?'hR':'hL']),
     shieldQuad:[[cx-rect.rx,cy-rect.ry],[cx+rect.rx,cy-rect.ry],[cx+rect.rx,cy+rect.ry],[cx-rect.rx,cy+rect.ry]].map(q=>at(B.WP[h],...q)),
     swordTip:AF321.tipPoint(K,M,V),tau:st.tau};
 });
 """),
 ("errors:(window.__arenaForgeTickErrors||0)-baseErrors", "errors:(window.__arenaForgeTickErrors||0)-baseErrors,silhouette:silhouette()"),
 ("const pageHtml=(targets?", "let pageHtml=(targets?"),
 ("for(const symbol of ['af214SquadPlacement'", """const edits=[
  [" af320BodyOrder.forEach(u=>{if(u.lane!==af316Lane)", " window.__qaSilhouetteDepth?.(af321Mode,af320BodyOrder);af320BodyOrder.forEach(u=>{if(u.lane!==af316Lane)"],
  ["  const afGhostAlpha=u._afBattleGhost?", "  st.__qaSilhouettePath='rig-other'; const afGhostAlpha=u._afBattleGhost?"],
  ["AF321.skin2D(ctx,K,M,V,afGhostAlpha,flash,outline,u,[st.P.cx,st.P.cy])){}", "AF321.skin2D(ctx,K,M,V,afGhostAlpha,flash,outline,u,[st.P.cx,st.P.cy])){st.__qaSilhouettePath='skin2D';}"]
];
for(const [old,changed] of edits){assert.equal(pageHtml.split(old).length,2,'Silhouette trace marker: '+old);pageHtml=pageHtml.replace(old,changed);}
for(const symbol of ['af214SquadPlacement'"""),
 ("trace.push(state);await page.screenshot({path:path.join(dir,String(i)", "trace.push(state);if([48,49,59,60,81,82,83,89,90,97].includes(i))await page.screenshot({path:path.join(dir,String(i)"),
]
for before,after in edits:
 assert s.count(before)==1,before
 s=s.replace(before,after,1)
with a.output_runner.open('x') as f:f.write(s)
