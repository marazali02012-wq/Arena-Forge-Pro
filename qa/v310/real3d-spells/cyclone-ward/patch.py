import argparse,hashlib
from pathlib import Path
p=argparse.ArgumentParser()
p.add_argument('src',type=Path);p.add_argument('dst',type=Path);p.add_argument('--reverse',action='store_true')
a=p.parse_args()
src=a.src.read_bytes();old='6b38874dc72977878fbeb80d6cafcadb951d527f15785fe953a23c14f187bd5c';new='8da2e0615e95922a0a8ba48a191c16e3c46adccc14fef13fc820f222570ef7f2'
sha=lambda d:hashlib.sha256(d).hexdigest()
assert sha(src)==(new if a.reverse else old)
s=src.decode()
def edit(x,y):
 global s
 if a.reverse:x,y=y,x
 assert s.count(x)==1,(x[:140],s.count(x))
 s=s.replace(x,y,1)
mark='// Only Canvas primitives actually hidden'
edit(mark,Path(__file__).with_name('cyclone3d.js').read_text()+'\n'+mark)
edit('if(vKind<-6.0){','if(vKind<-6.0&&vKind>-9.5){')
edit(' uniform float uChainHue;', ' uniform float uChainHue;\n uniform vec2 uCycloneClip;')
edit("'Soul','Chain','ChainHue']", "'Soul','Chain','ChainHue','CycloneClip']")
x='  gl_FragColor=vec4(base,clamp(a*uOpacity,0.0,1.0));'
edit(x,"""  if(vKind<-9.5){
   float glow=smoothstep(10.32,10.94,-vKind),gold=smoothstep(11.04,11.51,-vKind);
   vec3 sky=mix(vec3(.12,.27,.75),vec3(.54,.86,1.),.49+.34*key+.17*rim);
   vec3 foam=mix(vec3(.46,.79,1.),vec3(.87,.985,1.),.35+.45*key+.20*spec);
   vec3 brass=mix(vec3(.60,.35,.10),vec3(1.,.94,.59),.64+.25*key+.11*rim);
   base=mix(mix(sky,foam,glow),brass,gold*.84);
   float edgeIn=smoothstep(uCycloneClip.x,uCycloneClip.x+3.0,gl_FragCoord.y);
   float edgeOut=1.0-smoothstep(uCycloneClip.y-3.0,uCycloneClip.y,gl_FragCoord.y);
   a=mix(.48+.22*key,.87+.13*spec,glow)*edgeIn*edgeOut;
  }
"""+x)
x="""  if(!AFX.portalShield(g.cx,g.cy,g.rx,g.ry,p,left)){
  ctx.save();ctx.globalAlpha=a;ctx.strokeStyle='#8fe3ff';ctx.lineWidth=2.5;ctx.shadowColor='#8fe3ff';ctx.shadowBlur=LOW_POWER_DEVICE?0:10;ctx.beginPath();ctx.ellipse(g.cx,g.cy,g.rx*1.55,g.ry*1.25,0,0,Math.PI*2);ctx.stroke();
  ctx.globalAlpha=a*.18;ctx.fillStyle='#8fe3ff';ctx.fill();ctx.restore();}
"""
edit(x,"""  const oldShield=()=>{if(!AFX.portalShield(g.cx,g.cy,g.rx,g.ry,p,left)){
  ctx.save();ctx.globalAlpha=a;ctx.strokeStyle='#8fe3ff';ctx.lineWidth=2.5;ctx.shadowColor='#8fe3ff';ctx.shadowBlur=LOW_POWER_DEVICE?0:10;ctx.beginPath();ctx.ellipse(g.cx,g.cy,g.rx*1.55,g.ry*1.25,0,0,Math.PI*2);ctx.stroke();
  ctx.globalAlpha=a*.18;ctx.fillStyle='#8fe3ff';ctx.fill();ctx.restore();}};
  if(afV310CycloneDraw(g,p,now,left,l))afV310RealHold(oldShield);else oldShield();
""")
b=s.encode()
if a.reverse or new!='PENDING':assert sha(b)==(old if a.reverse else new)
a.dst.write_bytes(b);print(sha(b))
