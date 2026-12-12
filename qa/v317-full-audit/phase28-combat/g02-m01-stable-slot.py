#!/usr/bin/env python3
"""Isolated Phase 28 M01 middle-lane stable-slot candidate, not a shipped change.

Native base integration commit: 6337026eb12f6d9a9464bce14c4f6d1e4b1bbc28.
Input reproduction: python g02-m01-stable-slot.py /private/exact-nine.html
Stream only with --stream; never redirect stdout over the original input.
Prints exact source/target SHA-256 and independently checks rollback, syntax, hash distribution.

Actual local Canvas 740/800:
  Each stock and candidate, normal/repeat/two-extra-render case, 300 fixed engine
  ticks. 12 cases/3,600 steps total, four accepted GUI deployments per arm.
  M01 accepted at step 225. At step 299, stock replays choose opposite flank and
  neighboring ally X differs by 0.0042; all candidate repeats choose identical
  stable bit/side and x. Actual hit receipts identical (44 per arm).
  Artwork phase still varies; no global Math.random override or artificial HP.
  Raw engine/GUI logs and runtime harness are kept in the owner-only QA backup.
  Historical lower-lane HP 88/89 not reproduced or closed by this candidate.

The one new private field is assigned at accepted M01 middle-lane squad spawn.
Native player and local bot share this constructor. Render phase remains unchanged.
The fixed-seat peer uses existing snapshots for presentation, not simulation.
No current authority snapshot restore in inspected offline/current fixed-seat paths.
Future authoritative migration through mirror snapshots is unsupported by this proof;
it would need explicit serialization and validation. No live/Play/main/common change.
"""

from pathlib import Path
import sys, hashlib, json, subprocess, re
base=Path(sys.argv[1]).read_bytes()
sha=lambda p:hashlib.sha256(p).hexdigest()
assert sha(base)=='79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73'
m=b'function af214SpawnSquad(type,team,lane,xs,stats,level){'
helper=b'''function af214M01SlotBit(seed,t,lane,team,x,member){
  const nx=Math.max(0,Math.min(1,team==='enemy'?1-x:x));
  const spawnMs=Math.max(0,Math.min(3600000,Math.round(t*1000)))|0;
  const spawnX=Math.round(nx*100000)|0;
  let h=(seed>>>0)^Math.imul(spawnMs,0x9e3779b1)^Math.imul(spawnX,0x85ebca6b)^Math.imul(((lane|0)&3)+1,0xc2b2ae35)^Math.imul(((member|0)&1)+1,0x27d4eb2d);
  h=Math.imul(h^(h>>>16),0x7feb352d);h=Math.imul(h^(h>>>15),0x846ca68b);return (h^(h>>>16))&1;
}
function af214CrowdSlotBit(u){
  return u._afM01SlotBit===0||u._afM01SlotBit===1?u._afM01SlotBit:Math.floor(Math.abs(u.phase||0)*10)%2;
}
'''
before=b'''    units.push(unit);
    af264Start(unit);
    if(!enemy){'''
after=b'''    if(type==='af37_kilicli_asker'&&unit.lane===1)
      Object.defineProperty(unit,'_afM01SlotBit',{value:af214M01SlotBit(af330Seed,unit.spawnedAt,unit.lane,unit.team,unit.x,i)});
    units.push(unit);
    af264Start(unit);
    if(!enemy){'''
read=b'Math.floor(Math.abs(u.phase||0)*10)%2'
trial=base
assert trial.count(read)==2
trial=trial.replace(read,b'af214CrowdSlotBit(u)')
for a,b in [(m,helper+m),(before,after)]:
 assert trial.count(a)==1 and trial.count(b)==0
 trial=trial.replace(a,b,1)
rev=trial.replace(after,before,1).replace(helper+m,m,1).replace(b'af214CrowdSlotBit(u)',read)
assert rev==base
code=helper+rb'''
const A=require('assert/strict'),tally=[0,0];
for(let seed of [1,33,0x172833,0xffffffff])for(let t of [1,8,9,11.96,24])for(let i of [0,1])for(let a of [.028,.33,.44153,.68,.91]){
 const x=af214M01SlotBit(seed,t,1,'ally',a,i),y=af214M01SlotBit(seed,t,1,'enemy',1-a,i);
 A.equal(x,y);tally[x]++;
 for(let phase of [0,.11,5.05,6.799])A.equal(af214CrowdSlotBit({_afM01SlotBit:x,phase}),x);
}
for(let phase of [.01,.11,.21,6.898])A.equal(af214CrowdSlotBit({phase}),Math.floor(phase*10)%2);
A(tally.every(Boolean));
const rs=[{ally:[0,0],enemy:[0,0]},{ally:[0,0],enemy:[0,0]}];
for(let seed=1;seed<=64;seed++)for(let t=.04;t<16;t+=.32)for(let m=0;m<2;m++)for(let x of [.028,.10,.28,.335,.4315,.55,.68,.82,.91,.965]){
 const a=af214M01SlotBit(seed,t,1,'ally',x,m),b=af214M01SlotBit(seed,t,1,'enemy',1-x,m);
 A.equal(a,b);rs[m].ally[a]++;rs[m].enemy[b]++;
}
for(const c of rs){A.deepEqual(c.ally,c.enemy);A(Math.abs(c.ally[0]/(c.ally[0]+c.ally[1])-.5)<.01);}
console.log(JSON.stringify({mirrorPairs:tally[0]+tally[1],parityCounts:tally,representativeClassDistributions:rs}));

'''
if '--stream' in sys.argv:
 sys.stdout.buffer.write(trial)
else:
 rx=re.compile(rb'<script\b[^>]*>([\s\S]*?)</script>',re.I)
 sel=[x.group(1) for x in rx.finditer(trial) if b'function af214M01SlotBit(' in x.group(1) or b'af214CrowdSlotBit(u)' in x.group(1)]
 assert sel
 for sc in sel:subprocess.run(['node','--check'],input=sc,check=True)
 print(json.dumps({'stock':sha(base),'candidate':sha(trial),'byteDelta':len(trial)-len(base),'rollback':True,'parsed':len(sel)}),flush=True)
 subprocess.run(['node'],input=code,check=True)

