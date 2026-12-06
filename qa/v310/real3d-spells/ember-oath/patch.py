from pathlib import Path
import hashlib,sys
base,out=map(Path,sys.argv[1:3]);s=base.read_bytes()
assert hashlib.sha256(s).hexdigest()=='f741481d47b26e5f934dfd7303c664ea362a389965081d497209ae6d632160bd'
def one(s,a,b):
 assert s.count(a)==1,a
 return s.replace(a,b)
js=(Path(__file__).parent/'ember3d.js').read_bytes()
mark=b'function afV310RealSpellsBegin(){afV310RealSpellFrame=false;}'
s=one(s,mark,js+b'\n'+mark.replace(b'false;',b'false;afV310RealEmberDraws=0;'))
s=one(s,b'  gl_FragColor=vec4(base,clamp(a*uOpacity,0.0,1.0));',b'''  if(vKind>3.0){
   float hot=clamp((vKind-3.30)*.82,0.0,1.0);
   float seam=clamp((vKind-4.59)*3.5,0.0,1.0);
   vec3 shell=mix(vec3(.125,.051,.046),vec3(.58,.19,.072),key);
   vec3 flame=mix(vec3(.93,.245,.04),vec3(1.0,.71,.20),key*.66+rim*.34);
   base=mix(mix(shell,flame,hot),vec3(1.,.91,.59),seam*.90+spec*.10);
   a=.86+hot*.105;
  }
  gl_FragColor=vec4(base,clamp(a*uOpacity,0.0,1.0));''')
s=one(s,b" const buffer=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,buffer);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(data),gl.STATIC_DRAW);\n for(const [name,n,offset] of [['aPosition',3,0],['aNormal',3,12],['aKind',1,24]]){\n  const p=gl.getAttribLocation(program,name);if(p<0)return null;\n  gl.enableVertexAttribArray(p);gl.vertexAttribPointer(p,n,gl.FLOAT,false,28,offset);\n }",b""" const buffer=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,buffer);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(data),gl.STATIC_DRAW);
 const attributes=[['aPosition',3,0],['aNormal',3,12],['aKind',1,24]].map(([name,n,offset])=>[gl.getAttribLocation(program,name),n,offset]);
 if(attributes.some(x=>x[0]<0))return null;
 function bind(buf){gl.bindBuffer(gl.ARRAY_BUFFER,buf);for(const [p,n,offset] of attributes){gl.enableVertexAttribArray(p);gl.vertexAttribPointer(p,n,gl.FLOAT,false,28,offset);}}
 bind(buffer);""")
s=one(s,b'return {canvas,gl,u,vertices:data.length/7,',b'return {canvas,gl,u,windBuffer:buffer,bind,vertices:data.length/7,')
if '--disabled' in sys.argv:s=one(s,b"const gl=canvas.getContext('webgl',{",b"const gl=false&&canvas.getContext('webgl',{")
key=b"  if((u._af327BuffUntil||0)>now)af327Ring"
s=one(s,key,b"  if((u._af327BuffUntil||0)>now&&!afV310RealEmberDraw(u,v,now))af327Ring")
i=s.rindex(b'function af327Resolve(ev){');p,q=s[:i],s[i:]
mark=b'    f._af327BuffColor=sp.c;f._af327BuffUntil=elapsed+o.dur;}}'
if '--red' not in sys.argv:q=one(q,mark,b"    f._af327BuffColor=sp.c;f._af327BuffUntil=elapsed+o.dur;\n    if(sp.id==='ru_spirit')afV310RealEmberMark(f);else afV310RealEmberClear(f);}}")
q=one(q,b'f.growUntil=Math.max(f.growUntil||0,elapsed+o.dur);f._af327BuffColor',b'f.growUntil=Math.max(f.growUntil||0,elapsed+o.dur);afV310RealEmberClear(f);f._af327BuffColor')
out.write_bytes(p+q)
