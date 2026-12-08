import hashlib,sys
from pathlib import Path
src,dst=map(Path,sys.argv[1:])
a=src.read_bytes()
assert hashlib.sha256(a).hexdigest()=='fcc98a7e5134d8525cf8a0696497c68dc5b2eb91b48cc797ed9a2328b39c708a'
b=a
def replace(old,new):
 global b
 old=old.encode(); new=new.encode(); assert b.count(old)==1,old[:120]
 b=b.replace(old,new,1)
# Keep the third dimension a draw-only concern; use the actual formation line rather than the torso.
code="""function af316DepthOrdinary(u){
  return !!(u&&u.isRoster&&u.hp>0&&!u.isBoss&&!u.isCommander&&!u.isBarrier&&!u._af205Boss
    &&!u._afBattleGhost&&!u._afp177CaptiveBy&&!(u._afp177CaptiveUntil>elapsed)
    &&!af264Hidden(u)&&!af264Buried(u)&&!afp179IsBuried(u));
}
function af316DepthCuts(order){
  if(af321Mode!=='gl'||order.length<2||!window.AFNewMinions)return 0;
  let cuts=0;
  for(const g of order){
    if(!af316DepthOrdinary(g)||window.AFNewMinions.has(g.heroType)||g.lane>=2)continue;
    const gr=af320Resolve(g), gp=af320BodyPx(gr,g.lane);
    if(gp<H*.19)continue;
    const gx=laneX(g.x), gy=laneY(g.lane,gx), ln=g.lane+1;
    for(const u of order){
      if(u.lane!==ln||!af316DepthOrdinary(u)||!window.AFNewMinions.has(u.heroType))continue;
      const x=laneX(u.x),y=laneY(ln,x),px=af320BodyPx(af320Resolve(u),ln);
      if(px>=gp*.96||Math.abs(x-gx)>(gp+px)*.27||y-px>=gy+gp*.12)continue;
      cuts|=1<<ln;break;
    }
  }
  return cuts;
}
// WebGL bodies are composited as a group. Flush only the affected rear lane before canvas-front art;
// a stable full-height pending band avoids changing WebGL canvas height twice each crowded frame.
function af316FlushLaneDepth(){
  if(!AF321.queueLength())return;
  af321Band[0]=0;af321Band[1]=H;af321Flush();
  AF321.begin();af321Band[0]=0;af321Band[1]=H;
}

"""
replace("function af316DrawGraves(){",code+"function af316DrawGraves(){")
replace("const af320Order=units.slice().sort((a,b)=>((a.lane|0)-(b.lane|0))||(a.x-b.x));af320Order.forEach(u=>{",
"""const af320Order=units.slice().sort((a,b)=>((a.lane|0)-(b.lane|0))||(a.x-b.x));const af316Cuts=af316DepthCuts(af320Order);let af316Lane=-1;af320Order.forEach(u=>{if(u.lane!==af316Lane){af316Lane=u.lane;if(af316Cuts&(1<<af316Lane))af316FlushLaneDepth();}""")
dst.write_bytes(b)
print(hashlib.sha256(b).hexdigest())

