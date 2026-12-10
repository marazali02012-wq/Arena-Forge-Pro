from pathlib import Path
from hashlib import sha256
import sys
a,b=map(Path,sys.argv[1:]); stock=a.read_bytes(); s=stock.decode()
assert sha256(stock).hexdigest()=='585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777'
ed=[]
def e(x,y):
 global s
 assert s.count(x)==1,(x,s.count(x))
 s=s.replace(x,y,1);ed.append((x,y))
e(" afM54Shots.set(u,{uid:u.uid,team:u.team,lane:u.lane,x0:u.x,x1:c.x,t0:elapsed,life});"," afM54Shots.set(u,{uid:u.uid,team:u.team,lane:u.lane,x0:u.x,x1:c.x,t0:elapsed,life,cast:c});")
e("  const f=afM54Shots.get(u);if(!f||u.hp<=0||u._afBattleGhost)continue;",
"""  const f=afM54Shots.get(u);
  if(!f||u.hp<=0||u._afBattleGhost||u.lane!==f.lane||u._af285S!==AF285_CAST||
     f.cast!==u._af285C||f.cast.done||!af285Free(u))continue;""")
e(" if(!u||!t||u.hp<=0||t.hp<=0||u.lane!==f.lane||t.lane!==f.lane||t._af285DragEnd!==k.end)return true;",
  " if(!u||!t||u.hp<=0||t.hp<=0||!af285Free(u)||u.lane!==f.lane||t.lane!==f.lane||t._af285DragEnd!==k.end)return true;")
undo=s
for x,y in reversed(ed):
 assert undo.count(y)==1
 undo=undo.replace(y,x,1)
assert undo.encode()==stock and a.resolve()!=b.resolve()
b.write_bytes(s.encode());print(sha256(b.read_bytes()).hexdigest())
