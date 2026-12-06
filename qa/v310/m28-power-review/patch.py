from pathlib import Path
import hashlib,sys
p,q=map(Path,sys.argv[1:]);raw=p.read_bytes()
H=Path(__file__).parent
assert hashlib.sha256(raw).hexdigest()=='f21f5d59588deebbac2a6d8d1895fa1bd83b478bb696131ce14ea02583c37584'
S=raw.decode()
bounds={'29':('function afM29Draw(f,p){','const afM30Kind='),'28':('function afM28Ground(){','const afM29Kind='),'27':('function afM27Draw(f,p){','const afM28Kind=')}
L,R=bounds['28'];a=S.index(L);b=S.index(R,a)
pre,s,tail=S[:a],S[a:b],S[b:]
orig=s;ed=[]
def e(x,y):
 global s
 assert s.count(x)==1,(s.count(x),x[:120])
 s=s.replace(x,y,1);ed.append((x,y))

e('ry=U*.155','ry=U*.245')
e("grd.addColorStop(0,energy>.3?'#ffcf75':'#ee8139');grd.addColorStop(.46,'#e65a2c');grd.addColorStop(1,'#602b23');","grd.addColorStop(0,energy>.3?'#fff0a7':'#ffac58');grd.addColorStop(.46,'#ff7528');grd.addColorStop(1,'#81352a');")
e('ctx.globalAlpha*=.75;', 'ctx.globalAlpha*=.70;')
e("   // Ground-facing narrow fissures",(H/'lava.js').read_text()+"   // Ground-facing narrow fissures")
e('const heat=(.30+.70*energy)*fade;', 'const heat=(.54+.46*energy)*fade;')
e('for(let j=0;j<5;j++){','for(let j=0;j<8;j++){')
e('h=.065+.078*(1-energy);','h=.084+.31*(1-energy);')

res=s
for x,y in reversed(ed):
 assert s.count(y)==1,(s.count(y),y[:90])
 s=s.replace(y,x,1)
assert s==orig and (pre+s+tail).encode()==raw
q.write_text(pre+res+tail)
print(hashlib.sha256(q.read_bytes()).hexdigest())
