"""Reject accidentally changed older shaders or a different patch parent."""
import re
from pathlib import Path
a=Path("old.html").read_text();b=Path("new.html").read_text()
shader=lambda s:s[s.index(' uniform vec3 uObelisk;')-1800:s.index('gl_FragColor=vec4(base,clamp(a*uOpacity,0.0,1.0));')+62]
ac,bc=shader(a),shader(b)
assert len(ac)<30000 and len(bc)<30000
for k in ['aKind','vKind']:
 for n in [str(i) for i in range(2,50)]:
  pattern=r'if\('+k+r'<-'+n+r'\.[^)]*\)\{.*?\n  \}'
  before=re.findall(pattern,ac,re.S);after=re.findall(pattern,bc,re.S)
  if n=='45':
   after=[x.replace('&&'+k+'>-50.','') for x in after]
  assert before==after,(k,n)
assert a.count("afV310MightNote(f,o.dur)")==0 and b.count("afV310MightNote(f,o.dur)")==1
assert a.count("const ally") == b.count("const ally")
print("Prior shader intervals exact; new native hook one-only")
