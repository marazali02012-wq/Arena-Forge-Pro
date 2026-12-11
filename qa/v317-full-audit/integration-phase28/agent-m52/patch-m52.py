# M52 Kapı Ustası: Kapı Tamiri yalnızca gerçek güç/süre artışında kubbeyi yeniler.
# Ayrı aday, ortak sürüme alınmadı. 740/800 yerel kontrollü Canvas: 16 eşleşik
# senaryo / 32 koşu / 1568 adım; hatalı mavi kubbe çizimi 144 -> 0.
# Tersine uygulama, kaynak SHA-256 değerini birebir geri verir.
"""Isolated one-hunk M52 verification candidate. Output kept in memory by runner."""
from hashlib import sha256
BASE='79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73'
CANDIDATE='bfd0b7881e5c43b12229a2544acae8771ea4b6bceae5ed53895ee3c43e27fba1'
OLD=b"""function afM52Wall(t,n,d){
 const before=t.absorb||0,prior=t.absorbUntil||0;
 af285BoneWall(t,n,d);
 if(t.absorb>before||t.absorbUntil>prior){afM52Walls.set(t,{until:t.absorbUntil,at:elapsed,from:before,amount:t.absorb});return true;}
 return false;
}"""
NEW=OLD.replace(b'af285BoneWall(t,n,d);',b'af327Shield(t,n,d);').replace(b'prior){afM52Walls',b'prior){t._af285Dome=elapsed;t._af285DomeM=t.absorb;t._af285DomeC=2;t._af285DomeB=0;afM52Walls')
def apply(src,reverse=False):
 expected,target,old,new=(CANDIDATE,BASE,NEW,OLD) if reverse else (BASE,CANDIDATE,OLD,NEW)
 assert sha256(src).hexdigest()==expected and src.count(old)==1
 out=src.replace(old,new,1)
 assert sha256(out).hexdigest()==target and out.count(new)==1
 return out
