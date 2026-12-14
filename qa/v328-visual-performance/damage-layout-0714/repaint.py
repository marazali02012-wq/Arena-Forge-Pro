import json
from pathlib import Path
p=Path('walk-fixture.json')
j=json.loads(p.read_text())
j['repair']=[]
for t,n in zip(j['candidate'],['13','14']):
 t=t.replace(' const moving=advance||(repeat&&st.drawMoving&&(u.stunUntil||0)<=elapsed);',
 ''' const sameView=st.drawX===x&&st.drawPx===px;
 const moving=advance||(repeat&&sameView&&st.drawMoving&&(u.stunUntil||0)<=elapsed);''')
 t=t.replace(' if(!repeat){',' if(!repeat||!sameView){').replace('st.drawTime=elapsed;st.drawFacing=facing;','st.drawTime=elapsed;st.drawFacing=facing;st.drawX=x;st.drawPx=px;')
 t=t.replace('if(!repeat&&!afFL3','if(!afFL3')
 j['repair'].append(t)
Path('repaint-fixture.json').write_text(json.dumps(j))

# Optional proof output; must be created from the exact R4 and all edits reverse.
import hashlib,sys
if len(sys.argv)>1:
 assert len(sys.argv)==3
 bytesin=Path(sys.argv[1]).read_bytes()
 SHA=lambda b:hashlib.sha256(b).hexdigest()
 assert SHA(bytesin)=='c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743'
 out=bytesin
 for a,b in zip(j['original'],j['repair']):
     a,b=a.encode(),b.encode()
     assert out.count(a)==1 and b not in out
     out=out.replace(a,b,1)
 back=out
 for a,b in reversed(list(zip(j['original'],j['repair']))):
     assert back.count(b.encode())==1
     back=back.replace(b.encode(),a.encode(),1)
 assert back==bytesin and SHA(out)=='bcdfc2bc2dfcf31c8a7028f654aab6da0a753eff7c08dc7aba1675139edb15f3'
 with Path(sys.argv[2]).open('xb') as dest:dest.write(out)
 print(SHA(out))
