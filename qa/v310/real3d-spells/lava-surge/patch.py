from pathlib import Path
import sys
a,b=map(Path,sys.argv[1:3]);data=a.read_bytes()
mesh=Path(__file__).with_name('surge3d.js').read_text().strip()
mark='// Only Canvas primitives actually hidden by a successful mesh get a rollback callback.'
shade='  gl_FragColor=vec4(base,clamp(a*uOpacity,0.0,1.0));'
meter="  const realMeteor=f.ev?.sp?.id==='ru_lava'&&afV310RealMeteor(f,now,now<f.ev.t1);"
legacy="""else if(k==='wave'||k==='quake'||k==='push'||k==='shock'||k==='smoke'){const me=!ev.side||ev.side.team==='ally',x0=k==='push'?(me?0:1):ev.sx,x1=k==='push'?(me?.25:.75):(me?.9:.1),[lx,ly]=af327Pt(ev.lane,x0+tp*(x1-x0));ctx.save();ctx.globalAlpha=.55;const g=ctx.createLinearGradient(me?lx-px:lx+px,0,me?lx+px*.4:lx-px*.4,0);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,col);ctx.fillStyle=g;ctx.fillRect(lx-px,ly-px*.9,px*1.4,px*1.0);ctx.restore();}"""
projection='p.x*uScale.x+p.y*uScale.y*.25'
changes=[
(projection,'p.x*uScale.x+p.y*uScale.y*(aKind>=13.0?.10:.25)'),
(mark,mesh+"\n\n"+mark),
(shade,'''  if(vKind>=13.0&&vKind<14.0){
   float hot=clamp((vKind-13.06)*1.57,0.0,1.0);
   float band=.52+.48*sin(vLocal.x*42.0+vLocal.y*19.0+vLocal.z*13.0);
   base=mix(vec3(.39,.045,.012),vec3(1.0,.30,.034),hot*.86+key*.14);
   base=mix(base,vec3(1.0,.82,.36),pow(hot,2.0)*(.38+.62*band));
   a=.59+.30*hot+.10*rim;
  }else if(vKind>=14.0){
   float hot=clamp((vKind-14.05)*2.50,0.0,1.0);
   base=mix(vec3(.91,.16,.035),vec3(1.0,.89,.55),.18+hot*.64+key*.14);
   a=.54+.42*hot;
  }
'''+shade),
(meter,meter+"\n  const surge=f.ev?.sp?.id==='ru_wave'&&afV310SurgeDraw(f,now);"),
(legacy,legacy.replace("ctx.save();","const original=()=>{ctx.save();",1).replace("ctx.restore();}","ctx.restore();};if(surge)afV310RealHold(original);else original();}")),
]
if '--reverse' in sys.argv[3:]:changes=[(n,o) for o,n in changes[::-1]]
for x,y in changes:
 x,y=x.encode(),y.encode()
 if data.count(x)!=1:raise ValueError(x[:180])
 data=data.replace(x,y,1)
b.write_bytes(data)
