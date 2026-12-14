import re,sys,hashlib,json
from pathlib import Path
raw=Path(sys.argv[1]).read_bytes();assert hashlib.sha256(raw).hexdigest()=='c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743'
s=raw.decode()
blocks=[re.search(r'^function afA'+i+r'Draw\([^\n]+\n.*?^}',s,re.M|re.S)[0] for i in ('13','14')]
fl=re.search(r'^const afFL3E=.*\nfunction afFL3[^\n]+',s,re.M)[0]
old=' const d=(u.x-st.x)*facing,moving=st.lane===u.lane&&d>.00001&&d<.13;'
new=''' const d=(u.x-st.x)*facing,advance=st.lane===u.lane&&d>.00001&&d<.13;
 const repeat=d===0&&st.lane===u.lane&&st.drawFacing===facing&&st.drawTime===elapsed;
 const screenStep=(x-st.fl3X)*facing;
 const moving=advance||(repeat&&st.drawMoving&&(u.stunUntil||0)<=elapsed);
 if(!repeat){
   st.drawMoving=advance&&screenStep>0&&screenStep<px*.5;
   st.drawTime=elapsed;st.drawFacing=facing;
 }'''
cs=[]
for i,b in zip(('13','14'),blocks):
 assert b.count(old)==1 and b.count('if(!afFL3')==1
 c=b.replace(old,new).replace(f" if(!afFL3(st,'a{i}',x,px,facing,moving)&&moving)",f" if(!repeat&&!afFL3(st,'a{i}',x,px,facing,advance)&&advance)")
 assert s.count(b)==1
 s=s.replace(b,c);cs.append(c)
candidate=s.encode()
for b,c in zip(blocks,cs): assert s.count(c)==1;s=s.replace(c,b)
assert s.encode()==raw
if len(sys.argv)>2:
    with open(sys.argv[2],"xb") as out: out.write(candidate)
print(hashlib.sha256(candidate).hexdigest())
Path('walk-fixture.json').write_text(json.dumps({'original':blocks,'candidate':cs,'fl3':fl},indent=2))
