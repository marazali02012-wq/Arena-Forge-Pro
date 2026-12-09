from hashlib import sha256
from pathlib import Path
import sys
a=Path(sys.argv[1]).read_bytes()
assert sha256(a).hexdigest()=='824c48ecd167d017512ef5b58803db7b9d236a42f7ac1e5a08e5b4ca5d54dce5'
old=b" if(gameMode==='duel')return !af36Run.bossSpawned&&!!af263DuelBossDef();"
new=b""" if(gameMode==='duel'){
  if(af36Run.bossSpawned)return false;
  const d=af263DuelBossDef();
  // A large HTML can fire the startup prewarm before the collection art table exists.
  // Queue only this match's eligible Dark boss, after the opening frames.
  if(d&&elapsed>=2)afp286Ensure(d.key);
  return !!d;
 }"""
assert a.count(old)==1
b=a.replace(old,new)
assert b.count(new)==1 and b.replace(new,old)==a
Path(sys.argv[2]).write_bytes(b)
print(sha256(b).hexdigest())
