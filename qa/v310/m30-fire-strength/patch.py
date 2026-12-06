from pathlib import Path
import hashlib,sys
p,q=map(Path,sys.argv[1:]);raw=p.read_bytes();s=raw.decode();ed=[]
assert hashlib.sha256(raw).hexdigest()=='1a65a88217bd2460e07d42574000869f90cd686ee4bcb28a372ae6da0af4d4d4'
begin=s.index('function afM30Draw(f,p)');end=s.index('let afM01ArcBudget=0;',begin)
head,s,tail=s[:begin],s[begin:end],s[end:]
old=s
def e(a,b):
 global s
 assert s.count(a)==1,(s.count(a),a[:170]);s=s.replace(a,b,1);ed.append((a,b))
def i(a,b):e(a,b+a)
e("const q=clamp(p/.63),lead=q*(2-q),fade=clamp(p*10)*(1-clamp((p-.57)/.41));","const q=clamp(p/.60),lead=q*(2-q),fade=clamp(p*12)*(1-clamp((p-.70)/.29));")
e("lag=Math.max(0,lead-.56)","lag=Math.max(0,lead-.97)")
e("fr=Math.min(15,3+Math.floor(p*12))","fr=Math.min(15,4+Math.floor(p*12))")
e("g.addColorStop(.62,'rgba(228,79,29,.3)');g.addColorStop(1,'rgba(255,172,65,.50)');","g.addColorStop(.62,'rgba(228,79,29,.52)');g.addColorStop(1,'rgba(255,172,65,.71)');")
e("const k=i/10,z=Math.sin(Math.PI*k),rise=(.62+.38*z)*U*(.31+.06*Math.sin(Math.PI*q));","const k=i/10,z=Math.sin(Math.PI*k),rise=(.76+.24*z)*U*(.94+.20*Math.sin(Math.PI*q));")
e("ctx.globalAlpha=fade*(.88+.12*z);","ctx.globalAlpha=fade*1;")
e("ctx.fillStyle='#ffb654';\n  for(let j=0;j<5;j++){",'''ctx.fillStyle='#ffba54';
  for(let j=0;j<9;j++){''')
e("dx=span*(.30+j*.13-t*.16),h=U*(.06+t*.29),r=.55+(j%3)*.30;","dx=span*(.23+j*.082-t*.15),h=U*(.10+t*.55),r=.62+(j%3)*.36;")
z=s
for a,b in reversed(ed):z=z.replace(b,a,1)
assert z==old and (head+z+tail).encode()==raw
q.write_text(head+s+tail);print(hashlib.sha256(q.read_bytes()).hexdigest())
