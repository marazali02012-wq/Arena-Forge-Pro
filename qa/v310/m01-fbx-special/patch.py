from pathlib import Path
import hashlib,sys
p,q=map(Path,sys.argv[1:]);raw=p.read_bytes();s=raw.decode();edits=[]
assert hashlib.sha256(raw).hexdigest()=='eed54fbbc66b8bd3abcf32c62478697d09088550574b7f7d24911d9f8ca362fd'
def edit(x,y):
 global s
 assert s.count(x)==1,x
 s=s.replace(x,y,1);edits.append((x,y))
edit('function afM01ThreeDraw(event){',Path(__file__).with_name('arc.js').read_text()+'\nfunction afM01ThreeDraw(event){')
edit('  ctx.translate(x,y);if(vfx.dir<0)ctx.scale(-1,1);\n  ctx.globalAlpha*=1-.9*p*p;', '''  ctx.translate(x,y);if(vfx.dir<0)ctx.scale(-1,1);
  if(afM01ArcBudget>0&&af328FxScale()>=.38){
    afM01ArcBudget--;
    return af310M01Arc3D(vfx.row,size,p);
  }
  ctx.globalAlpha*=1-.9*p*p;''')
edit('function af285Draw(){\n  af310AbilityPillRects=null;', 'let afM01ArcBudget=0;\nfunction af285Draw(){\n  afM01ArcBudget=4;\n  af310AbilityPillRects=null;')
t=s
for x,y in reversed(edits):t=t.replace(y,x,1)
assert t.encode()==raw
with q.open('xb') as f:f.write(s.encode())
print(hashlib.sha256(s.encode()).hexdigest())
