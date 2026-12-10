import sys
from pathlib import Path
p,o=map(Path,sys.argv[1:3]); s=p.read_bytes().decode()
def edit(a,b):
 global s
 assert s.count(a)==1, a
 s=s.replace(a,b)
edit("  const start=laneX(.035),enemyEdge=laneX(.52),col=colors[profile.role]||colors.balanced;","  const start=laneX(.035),enemyEdge=laneX(.52),col=colors[profile.role]||colors.balanced;\n  const labels=[];")
old="""    ctx.globalAlpha=.92;ctx.font='bold '+Math.max(9,Math.min(11,H*.015))+'px system-ui,sans-serif';ctx.textAlign='center';ctx.textBaseline='bottom';
    const label=lane===0?'ÜST':lane===1?'ORTA':'ALT';
    const lx=Math.min(end-23,start+46);
    ctx.fillStyle='rgba(8,12,20,.88)';ctx.fillRect(lx-22,cy-half+2,44,13);
    ctx.fillStyle=col;ctx.fillText(label,lx,cy-half+13);"""
edit(old,"""    const label=lane===0?'ÜST':lane===1?'ORTA':'ALT';
    labels.push([label,Math.min(end-23,start+46),cy-half]);""")
edit("  ctx.restore();\n}\nfunction draw(dt=1/60)","""  ctx.restore();
  return {labels,col};
}
function afG18DrawDeploymentLabels(guide){
  if(!guide)return;
  ctx.save();
  ctx.globalAlpha=.92;ctx.font='bold '+Math.max(9,Math.min(11,H*.015))+'px system-ui,sans-serif';ctx.textAlign='center';ctx.textBaseline='bottom';
  for(const [label,x,y] of guide.labels){
    ctx.fillStyle='rgba(8,12,20,.88)';ctx.fillRect(x-22,y+2,44,13);
    ctx.fillStyle=guide.col;ctx.fillText(label,x,y+13);
  }
  ctx.restore();
}
function draw(dt=1/60)""")
edit("af360DrawDeploymentBoundaries();afV310RealSpellsBegin();","const afG18Guide=af360DrawDeploymentBoundaries();afV310RealSpellsBegin();")
edit("af328DrawTeamMarks();af316DrawGraves();afV320HealthRects.length=0;","af328DrawTeamMarks();af316DrawGraves();afG18DrawDeploymentLabels(afG18Guide);afV320HealthRects.length=0;")
o.write_bytes(s.encode())
