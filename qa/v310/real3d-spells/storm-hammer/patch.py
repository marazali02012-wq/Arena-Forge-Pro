from pathlib import Path
import hashlib,sys
base,out=map(Path,sys.argv[1:3]);s=base.read_bytes()
assert hashlib.sha256(s).hexdigest()=='4617d4ffd5d14f298a624398e1fc80ded34cb46208cd88c59986b213035c8456'
def one(s,a,b):
 assert s.count(a)==1,a
 return s.replace(a,b)
key=b'function afV310RealSpellsBegin(){'
s=one(s,key,(Path(__file__).parent/'hammer3d.js').read_bytes()+b'\n'+key)
s=one(s,b'  gl_FragColor=vec4(base,clamp(a*uOpacity,0.0,1.0));',b'''  if(vKind>5.0){
   vec3 steel=mix(vec3(.09,.145,.21),vec3(.80,.89,.93),key*.83+spec*.17);
   vec3 gold=mix(vec3(.29,.15,.035),vec3(1.,.72,.29),key*.70+rim*.20);
   vec3 energy=mix(vec3(.17,.48,.92),vec3(.87,.97,1.),key*.42+vKind*.067+spec*.10);
   base=mix(steel,gold,clamp((vKind-5.78)*1.9,0.0,1.0));
   base=mix(base,energy,smoothstep(6.72,7.13,vKind));
   a=vKind>7.0?.87:1.0;
  }
  gl_FragColor=vec4(base,clamp(a*uOpacity,0.0,1.0));''')
if '--disabled' in sys.argv:s=one(s,b"const gl=canvas.getContext('webgl',{",b"const gl=false&&canvas.getContext('webgl',{")
key=b"  if(f.ev?.sp?.id==='va_storm')afV310RealWindDraw(f.ev,now);"
s=one(s,key,key+b"\n  const hammer=f.ev?.sp?.id==='va_bolt'&&afV310RealHammerRender(f,now,now<f.ev.t1);")
s=one(s,b'   f._afxTravelDrawn=AFX.travel(f,tp);',b'   f._afxTravelDrawn=hammer||AFX.travel(f,tp);')
a=s.rindex(b'function af327Resolve(ev){');p,q=s[:a],s[a:]
if '--red' not in sys.argv:q=one(q,b'total+=af327DealDamage(e,a,opt);',b"const paid=af327DealDamage(e,a,opt);total+=paid;if(sp.id==='va_bolt')afV310RealHammerRecord(ev,e,single,paid);")
out.write_bytes(p+q)
