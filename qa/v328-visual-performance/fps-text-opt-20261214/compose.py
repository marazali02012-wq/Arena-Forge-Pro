from pathlib import Path
import hashlib, re, subprocess, sys, os
sha=lambda b:hashlib.sha256(b).hexdigest()
BASE='8102bc2b2ae76a218028b8ca0b4b07193c0f8f62eb0b6849bbd0536cec761c77'
OLD=b'''        if(!fits(x,y))continue;
        const score=Math.abs(x-base.x)+Math.abs(y-base.y)*1.55+(dir===inward?0:.3);
        if(score<bestScore){best={x,y};bestScore=score;}'''
NEW=b'''        const score=Math.abs(x-base.x)+Math.abs(y-base.y)*1.55+(dir===inward?0:.3);
        // V328: a candidate that cannot beat the current score cannot change placement.
        if(!(score<bestScore))continue;
        if(fits(x,y)){best={x,y};bestScore=score;}'''
def patch(raw):
 assert sha(raw)==BASE
 assert raw.count(OLD)==1 and raw.count(NEW)==0
 out=raw.replace(OLD,NEW,1)
 assert out.replace(NEW,OLD,1)==raw
 return out
if __name__=='__main__':
 raw=Path(sys.argv[1]).read_bytes();out=patch(raw)
 pattern=rb'<script\b[^>]*>(.*?)</script\s*>';a,b=[list(re.finditer(pattern,x,re.I|re.S)) for x in (raw,out)]
 assert len(a)==len(b)==116
 changes=[i for i,(x,y) in enumerate(zip(a,b)) if x[1]!=y[1]]
 assert changes==[33],changes
 subprocess.run(['node','--check'],input=b[33][1],check=True)
 with os.fdopen(os.open(sys.argv[2],os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600),'wb') as f:f.write(out)
 assert sha(Path(sys.argv[2]).read_bytes())==sha(out)
 print(sha(out),len(out),changes,'exact reverse')
