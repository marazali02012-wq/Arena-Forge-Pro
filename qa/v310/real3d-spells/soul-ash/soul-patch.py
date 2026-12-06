from pathlib import Path
import sys
src,out=map(Path,sys.argv[1:3])
data=src.read_bytes()
mesh=Path(__file__).with_name('soul3d.js').read_text().strip()
mark='// Only Canvas primitives actually hidden by a successful mesh get a rollback callback.'
v='  vNormal=normalize(vec3(aNormal.x*uDir,aNormal.y*c-aNormal.z*s,aNormal.y*s+aNormal.z*c));'
frag='  gl_FragColor=vec4(base,clamp(a*uOpacity,0.0,1.0));'
changes=[
(' uniform float uDir;\n varying mediump vec3 vNormal;',' uniform float uDir;\n uniform vec2 uSoul;\n varying mediump vec3 vNormal;'),
(' varying mediump float vKind;', ' varying mediump float vKind;\n varying mediump float vSoulLife;'),
(' varying float vKind;', ' varying float vKind;\n varying mediump float vSoulLife;'),
(v,v+'''
  float kind=aKind;
  vSoulLife=1.0;
  if(aKind>=15.0){
   float t=uSoul.x;
   float shard=floor((aKind-15.0)/2.0);
   kind=aKind-2.0*shard;
   float a=(kind<16.0?.72:1.18)*t+uSoul.y*.18;
   mat2 xy=mat2(cos(a),sin(a),-sin(a),cos(a));
   if(kind<16.0){
    float burst=sin(min(1.57,t*6.5))*exp(-t*1.6);
    p.xy=xy*p.xy*(1.0+.23*burst);
    p.z+=sin(t*3.0+uSoul.y)*.066+.08*burst;
   }else{
    float lift=fract(t*(.50+mod(shard,5.0)*.061)+uSoul.y*.077+shard*.381966);
    vSoulLife=smoothstep(0.,.16,lift)*(1.-smoothstep(.67,1.,lift));
    p.xy=xy*p.xy*(.76+.39*lift);
    p.z=p.z*.68+.69*lift;
   }
   vNormal=normalize(vec3(xy*vNormal.xy,vNormal.z));
  }'''),
('  vKind=aKind;vLocal=p;', '  vKind=kind;vLocal=p;'),
(frag,'''  if(vKind>=15.0){
   float furnace=max(0.0,dot(n,normalize(vec3(-.46,-.41,.78))));
   vec3 ash=mix(vec3(.10,.050,.17),vec3(.55,.32,.55),furnace*.84+spec*.16);
   float hot=smoothstep(15.39,15.96,vKind);
   vec3 ember=mix(vec3(.67,.15,.37),vec3(1.0,.68,.42),furnace*.41+hot*.59);
   base=mix(ash,ember,hot);
   float wings=smoothstep(.13,.44,abs(vLocal.x+vLocal.y*.08));
   float crest=smoothstep(.81,1.17,vLocal.z);
   a=(.70+.29*hot)*(.32+.68*max(wings,crest));
   if(vKind>=16.0){base=mix(vec3(.73,.22,.48),vec3(1.,.83,.57),smoothstep(16.18,16.77,vKind));a=(.67+rim*.25)*vSoulLife;}
  }
'''+frag),
("'Viewport','Center','Scale','Turn','Dir','Opacity'","'Viewport','Center','Scale','Turn','Dir','Opacity','Soul'"),
(mark,mesh+"\n\n"+mark),
('function afV310RealSpellsBegin(){','function afV310RealSpellsBegin(){afV310SoulPending.clear();afV310SoulCommitted=false;'),
(' try{if(!committed)for(const draw of afV310RealUnderlays)draw();}', ' afV310SoulCommitted=committed;\n try{if(!committed)for(const draw of afV310RealUnderlays)draw();}'),
('   const effect=u._af334SoulBurn;\n   const s=effect', '   if(afV310SoulCommitted&&afV310SoulPending.has(u))return;\n   const effect=u._af334SoulBurn;\n   const s=effect'),
('af327DrawFx();af222DrawProcs();','afV310SoulLayers();af327DrawFx();af222DrawProcs();'),
]
if '--reverse' in sys.argv[3:]:changes=[(y,x) for x,y in reversed(changes)]
for x,y in changes:
 x,y=x.encode(),y.encode()
 if data.count(x)!=1:raise ValueError(x[:180])
 data=data.replace(x,y)
out.write_bytes(data)
