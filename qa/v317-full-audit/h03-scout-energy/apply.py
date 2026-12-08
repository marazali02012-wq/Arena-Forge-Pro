"""Scope: refresh both hands after an actual energy change; no rules change."""
from pathlib import Path
import hashlib,sys
source,out=map(Path,sys.argv[1:3]); data=source.read_bytes()
assert hashlib.sha256(data).hexdigest()=='3372dcc00371e69e7cbd6e9fd5d6f1897f49c08b8e95ede130b7fa5943bda3f8'
key=b"    {const localGold=gold;gold=clamp(snapshot.enemyEnergy,0,12,gold);"
changes=[
(b"  const energyAtCeiling=gold>=energyCap;",
 b"  const goldBeforeRegen=gold;\n  const energyAtCeiling=gold>=energyCap;"),
(b"  if(enemyGoldClock>=energyInterval)",
 b"  if(gold!==goldBeforeRegen)updateBattleRosterLive();\n  if(enemyGoldClock>=energyInterval)"),
(key,b"    const localGold=gold;\n    {gold=clamp(snapshot.enemyEnergy,0,12,gold);"),
(b"    if(seq)ctx.lastAppliedSnapshot=seq;\n    try{updateHUD();}catch(_){}",
 b"    if(seq)ctx.lastAppliedSnapshot=seq;\n    // Snapshot followers do not run the host's per-second hand refresh.\n    if(gold!==localGold)try{updateBattleRosterLive();}catch(_){}\n    try{updateHUD();}catch(_){}"),
]
patched=data
for a,b in changes:
 assert patched.count(a)==1,a
 patched=patched.replace(a,b,1)
rev=patched
for a,b in reversed(changes):
 assert rev.count(b)==1,b
 rev=rev.replace(b,a,1)
assert rev==data
out.write_bytes(patched)
print(hashlib.sha256(patched).hexdigest())
