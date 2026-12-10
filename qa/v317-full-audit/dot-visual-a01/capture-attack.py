from pathlib import Path
import sys
p,out=map(Path,sys.argv[1:])
s=p.read_text()
old="let firstHit=false,firstHurt=false,special=false;"
new="let firstHit=false,firstHurt=false,special=false,firstHitTick=-100;"
assert s.count(old)==1;s=s.replace(old,new)
old="if(!firstHit&&u._afHits){firstHit=true;snap('hit',i);}"
new="if(!firstHit&&u._afHits){firstHit=true;firstHitTick=i;snap('hit',i);}\n     if(i===firstHitTick+2)snap('follow',i);\n     if(i===firstHitTick+5)snap('recovery',i);"
assert s.count(old)==1;s=s.replace(old,new)
out.write_text(s)
