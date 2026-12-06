from pathlib import Path
import hashlib,sys
p,q=map(Path,sys.argv[1:]);raw=p.read_bytes()
H=Path(__file__).parent
assert hashlib.sha256(raw).hexdigest()=='05698c8818886b3673a0661ececb2f01824e7d09b41d837fb30c15f591fe441e'
S=raw.decode()
bounds={'29':('function afM29Draw(f,p){','const afM30Kind='),'28':('function afM28Ground(){','const afM29Kind='),'27':('function afM27Draw(f,p){','const afM28Kind=')}
L,R=bounds['27'];a=S.index(L);b=S.index(R,a)
pre,s,tail=S[:a],S[a:b],S[b:]
orig=s;ed=[]
def e(x,y):
 global s
 assert s.count(x)==1,(s.count(x),x[:120])
 s=s.replace(x,y,1);ed.append((x,y))

e(' const faces=[];', (H/'crystal.js').read_text()+' const faces=[];')
e('for(let i=0;i<10;i++){','for(let i=0;i<13;i++){')
e('g=(i+.5)/10','g=(i+.5)/13')
e('w=(.070+.024*(i%4))','w=(.094+.026*(i%4))')
e('h=(.17+.048*(i%3))','h=(.22+.062*(i%3))')
e("poly('#32557f',[A,B,F,E]);poly('#8dc3d7',[E,F,D]);poly('#d6fbf4',[F,C,D]);poly('#6291c5',[B,C,F]);","poly('#284a77',[A,B,F,E]);poly('#9de1f2',[E,F,D]);poly('#e8fff9',[F,C,D]);poly('#69a4dc',[B,C,F]);")

res=s
for x,y in reversed(ed):
 assert s.count(y)==1,(s.count(y),y[:90])
 s=s.replace(y,x,1)
assert s==orig and (pre+s+tail).encode()==raw
q.write_text(pre+res+tail)
print(hashlib.sha256(q.read_bytes()).hexdigest())
