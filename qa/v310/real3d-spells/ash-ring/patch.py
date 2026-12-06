from pathlib import Path
import sys
src,dst=map(Path,sys.argv[1:3]);reverse='--reverse' in sys.argv[3:]
mesh=Path(__file__).with_name('ash3d.js').read_text().strip()
insert='// Only Canvas primitives actually hidden by a successful mesh get a rollback callback.'
shade='  gl_FragColor=vec4(base,clamp(a*uOpacity,0.0,1.0));'
pos='af360DrawDeploymentBoundaries();af332DrawZones();'
oldzone="else if(o.k==='zone'){side.zones.push({lane,x:ev.x,r:o.r||sp.r||.12,until:elapsed+o.dur,dps:o.dps*dm,kind:o.kind||'burn',slow:!!o.slow,vuln:o.vuln||0,acc:0,tick:0,color:sp.c,t0:elapsed,cc,opt});}"
dash="  ctx.globalAlpha=.75*a;ctx.strokeStyle=z.color;ctx.lineWidth=2;ctx.setLineDash([6,5]);ctx.lineDashOffset=-elapsed*20;ctx.beginPath();ctx.ellipse(X,Y,rr,rr*.34,0,0,Math.PI*2);ctx.stroke();ctx.restore();}}"
pairs=[
(insert,mesh+'\n\n'+insert),
(shade,'''  if(vKind>11.0&&vKind<11.42){
   float stone=.18+max(0.0,dot(n,normalize(vec3(-.30,.46,.84))))*.82;
   base=mix(vec3(.10,.052,.055),vec3(.55,.23,.15),stone*.72+vKind*.014);
   a=.91;
  }else if(vKind>=11.42&&vKind<11.80){
   base=mix(vec3(.96,.17,.031),vec3(1.0,.63,.15),clamp((vKind-11.4)*3.0+key*.24,0.0,1.0));a=.84;
  }else if(vKind>=12.0){
   float hot=clamp((vKind-12.0)*1.14,0.0,1.0);
   base=mix(vec3(.71,.067,.019),vec3(1.0,.66,.18),hot*.91+rim*.08);
   base=mix(base,vec3(1.0,.91,.58),pow(hot,4.0)*.71);
   a=.46+hot*.48+rim*.06;
  }
'''+shade),
(pos,'af360DrawDeploymentBoundaries();afV310RealSpellsBegin();af332DrawZones();'),
('function af327DrawFx(){\n afV310RealSpellsBegin();','function af327DrawFx(){'),
('afV310RealEmberDraws=0;}\nfunction afV310RealWindDraw','afV310RealEmberDraws=0;afV310AshCount=0;}\nfunction afV310RealWindDraw'),
(oldzone,oldzone.replace("side.zones.push({","const zone={").replace("opt});}","opt};side.zones.push(zone);if(sp.id==='ru_wall')afV310AshZones.add(zone);}")),
(dash,'''  ctx.restore();
  function boundary(){ctx.save();ctx.globalAlpha=.75*a;ctx.strokeStyle=z.color;ctx.lineWidth=2;ctx.setLineDash([6,5]);ctx.lineDashOffset=-elapsed*20;ctx.beginPath();ctx.ellipse(X,Y,rr,rr*.34,0,0,Math.PI*2);ctx.stroke();ctx.restore();}
  if(afV310AshDraw(z,X,Y,rr,elapsed))afV310RealHold(boundary);else boundary();}}
'''.rstrip())
]
data=src.read_bytes()
if reverse:pairs=[(b,a) for a,b in pairs[::-1]]
for a,b in pairs:
 a,b=a.encode(),b.encode()
 if data.count(a)!=1:raise ValueError(a[:160])
 data=data.replace(a,b,1)
dst.write_bytes(data)
