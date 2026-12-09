from pathlib import Path
from hashlib import sha256
import sys
a=Path(sys.argv[1]).read_bytes()
assert sha256(a).hexdigest()=='31e9fc249211984cd65f575fc7142fd15bf7dd89a899341d8de63255fe215d1c'
edits=[(b"showText(x,y,text,color){return addCombatText(x,y,text,color);},",
        b"showText(x,y,text,color,target){if(target&&af317QuietMinion(target))return;return addCombatText(x,y,text,color);},")]
for label,dy,color in [('ZEHİR',26,'#b7e66c'),('AĞA TAKILDI',27,'#d7dce4'),('KRALİÇE ZEHİRİ',29,'#ff7582')]:
 old=f"host.showText(host.laneX(target.x),host.laneY(target.lane,host.laneX(target.x))-{dy},'{label}','{color}');".encode()
 edits.append((old,old[:-2]+b',target);'))
b=a
for old,new in edits:
 assert b.count(old)==1
 b=b.replace(old,new)
inv=b
for old,new in reversed(edits):
 assert inv.count(new)==1
 inv=inv.replace(new,old)
assert inv==a
Path(sys.argv[2]).write_bytes(b)
print(sha256(b).hexdigest())
