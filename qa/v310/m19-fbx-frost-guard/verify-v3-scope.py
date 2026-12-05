from pathlib import Path
import sys
a,b=(Path(k).read_bytes() for k in sys.argv[1:])
q=b"    if(u&&u._af285Dome>0&&af285DomeImg(u._af285DomeC|0))return;"
v=b"    if(u&&(!(u.hp>0&&u.absorb>0&&u.absorbUntil>elapsed)||\n      (u._af285Dome>0&&af285DomeImg(u._af285DomeC|0))))return;"
assert a.count(q)==1 and b.count(v)==1 and a.replace(q,v,1)==b
print('V3 only gates the expired or broken duplicate sheet.')
