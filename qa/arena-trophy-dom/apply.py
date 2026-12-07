"""Isolated Arena Forge performance candidate; requires the verified input."""
import hashlib
import sys
from pathlib import Path

source, output = map(Path, sys.argv[1:])
data = source.read_bytes()
expected = "eb8c33ed20e50ef01ac65431a21b3ae9b1036fdb16db80757f10719b1c5a1433"
assert hashlib.sha256(data).hexdigest() == expected, "Unexpected base"
before = b"""function setTrophyCounters(value){document.querySelectorAll('#homeTrophies,#homeTrophiesHub').forEach(el=>el.textContent=String(Math.max(0,+value||0)));}"""
after = b"""function setTrophyCounters(value){
  const text=String(Math.max(0,+value||0));
  const home=document.getElementById('homeTrophies');
  const hub=document.getElementById('homeTrophiesHub');
  if(home&&home.textContent!==text)home.textContent=text;
  if(hub&&hub.textContent!==text)hub.textContent=text;
}"""
assert data.count(before) == 1
for id_ in [b'homeTrophies', b'homeTrophiesHub']:
    assert data.count(b'id="' + id_ + b'"') == 1, "Counter must have a unique ID in this game"
updated = data.replace(before,after,1)
assert updated.replace(after,before,1) == data
output.write_bytes(updated)
print(hashlib.sha256(updated).hexdigest())
