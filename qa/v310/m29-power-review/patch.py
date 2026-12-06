from pathlib import Path
import hashlib,sys
p,q=map(Path,sys.argv[1:]);raw=p.read_bytes()
H=Path(__file__).parent
assert hashlib.sha256(raw).hexdigest()=='a84fc1e24cc5694c8b9714a6e46bef99a03bfe09ad64d41bb7f8612b7969f256'
S=raw.decode()
bounds={'29':('function afM29Draw(f,p){','const afM30Kind='),'28':('function afM28Ground(){','const afM29Kind='),'27':('function afM27Draw(f,p){','const afM28Kind=')}
L,R=bounds['29'];a=S.index(L);b=S.index(R,a)
pre,s,tail=S[:a],S[a:b],S[b:]
orig=s;ed=[]
def e(x,y):
 global s
 assert s.count(x)==1,(s.count(x),x[:120])
 s=s.replace(x,y,1);ed.append((x,y))

e('  const branches=[',(H/'root.js').read_text()+'  const branches=[')
e('px*(dz*.28-y+.045)','px*(dz*.28-y*1.28+.045)')
e('rr=r*(.6+.4*f)','rr=r*(.66+.49*f)')
e("const bark=['#4d3323','#765236','#aa804a','#e1b76a','#9d7647'];","const bark=['#493926','#776238','#b0a455','#e6d780','#91aa44'];")
e("   for(let j=0;j<5;j++){\n    const x=(j-2)*.092","   for(let j=0;j<7;j++){\n    const x=(j-3)*.081")
e("poly('#8aa052',[a,b,q]);poly('#b6c674',[b,c,q]);poly('#526d39',[a,v,q,c]);","poly('#8eb04b',[a,b,q]);poly('#d0df68',[b,c,q]);poly('#536e32',[a,v,q,c]);")

res=s
for x,y in reversed(ed):
 assert s.count(y)==1,(s.count(y),y[:90])
 s=s.replace(y,x,1)
assert s==orig and (pre+s+tail).encode()==raw
q.write_text(pre+res+tail)
print(hashlib.sha256(q.read_bytes()).hexdigest())
