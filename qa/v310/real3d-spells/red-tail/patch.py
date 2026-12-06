from pathlib import Path
import hashlib,sys
base,out=map(Path,sys.argv[1:3]);s=base.read_bytes()
assert hashlib.sha256(s).hexdigest()=='eea36f6349148ee57b8d122b3a62c2a736fb5ec0f726ddd3d774faee0bd7004a'
def one(s,a,b):
 assert s.count(a)==1,a
 return s.replace(a,b)
key=b'function afV310RealSpellsBegin(){'
js=(Path(__file__).parent/'meteor3d.js').read_bytes()
if '--red' in sys.argv:js=one(js,b" if(!ev||ev.sp.id!=='ru_lava'",b" if(true||!ev||ev.sp.id!=='ru_lava'")
s=one(s,key,js+b'\n'+key)
s=one(s,b'  gl_FragColor=vec4(base,clamp(a*uOpacity,0.0,1.0));',b'''  if(vKind>8.0){
   float forge=max(0.0,dot(n,normalize(vec3(-.33,.56,.77))));
   vec3 basalt=mix(vec3(.135,.073,.048),vec3(.66,.33,.19),forge*.84+rim*.14);
   float grit=fract(sin(dot(floor(vLocal*53.),vec3(17.19,67.73,24.13)))*137.17);
   if(vKind<8.8)basalt*=.81+grit*.32;
   vec3 ember=mix(vec3(1.,.15,.016),vec3(1.,.91,.37),clamp((vKind-9.0)*.57+forge*.43,0.0,1.0));
   float hot=smoothstep(8.61,9.39,vKind);
   base=mix(basalt,ember,hot);
   float tail=smoothstep(9.55,9.98,vKind);
   a=mix(1.0,.41+smoothstep(9.94,10.22,vKind)*.30,tail);
  }
  gl_FragColor=vec4(base,clamp(a*uOpacity,0.0,1.0));''')
if '--disabled' in sys.argv:s=one(s,b"const gl=canvas.getContext('webgl',{",b"const gl=false&&canvas.getContext('webgl',{")
key=b"  const hammer=f.ev?.sp?.id==='va_bolt'&&afV310RealHammerRender(f,now,now<f.ev.t1);"
s=one(s,key,key+b"\n  const realMeteor=f.ev?.sp?.id==='ru_lava'&&afV310RealMeteor(f,now,now<f.ev.t1);")
s=one(s,b'   f._afxTravelDrawn=hammer||AFX.travel(f,tp);',b"   if(f.ev?.sp?.id==='ru_lava')f._realMeteorHere=realMeteor;\n   f._afxTravelDrawn=hammer||AFX.travel(f,tp)||realMeteor;")
key=b'     paint(ctx,s.img,s.fw,s.fh,frame,x+(blue?1:-1)*fall*.20'
s=one(s,key,b'     if(!f._realMeteorHere)paint(ctx,s.img,s.fw,s.fh,frame,x+(blue?1:-1)*fall*.20')
out.write_bytes(s)
