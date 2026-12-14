"""Create a narrow R4 damage-label layout work candidate; leaves labels intact."""
from hashlib import sha256
from pathlib import Path
import sys
BASE='c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743'
old=b'''        if(!fits(x,y))continue;
        const score=Math.abs(x-base.x)+Math.abs(y-base.y)*1.55+(dir===inward?0:.3);
        if(score<bestScore){best={x,y};bestScore=score;}'''
new=b'''        if(dx===0&&dir!==inward)continue;
        const found=best!==null;
        if(!found&&!fits(x,y))continue;
        const score=Math.abs(x-base.x)+Math.abs(y-base.y)*1.55+(dir===inward?0:.3);
        if(!(score<bestScore)||(found&&!fits(x,y)))continue;
        best={x,y};bestScore=score;'''
b=Path(sys.argv[1]).read_bytes()
assert sha256(b).hexdigest()==BASE
i=b.index(b'function af310UpperDamageSlot(');j=b.index(b'\n}',i)+2
f=b[i:j];assert f.count(old)==1
out=b[:i]+f.replace(old,new,1)+b[j:]
assert out.count(new)==1 and out.replace(new,old,1)==b
with Path(sys.argv[2]).open('xb') as o:o.write(out)
print(sha256(out).hexdigest())
