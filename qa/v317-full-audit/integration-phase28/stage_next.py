#!/usr/bin/env python3
"""P0.1: stage existing agent receipts on immutable 16-patch candidate.
No promotion or visual acceptance. Verify standalone hashes and exact rollback.
Usage: python stage_next.py BASE9 STAGED16 OUTPUT
"""
from pathlib import Path
import hashlib, re, sys, subprocess, json, itertools
H=lambda x:hashlib.sha256(x).hexdigest()
BASE9='79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73'
BASE16='1f163070728b281b87e751c0c477e7dbc8fe46fe7292af8523b691bcd43b30ab'
EXPECTED={'M10':'6fbb88223ef935449510874c20ae255ba85be37c19b65d478e73ece4e06c58cc','M18':'fab461a9bc0f9208149aa5dc30c992d52663f19c9d1b95690c39be9a034ab35a'}
EDITS={
'M10':[(b'\nAF285_DEFS.af37_kizil_duellocu={\n',b'\nconst afM10DuelMarkReceipt=new WeakSet();\nAF285_DEFS.af37_kizil_duellocu={\n'),(b'    u._af285DuelTarget=t;u._af285DuelUntil=elapsed+3;\n    u._afTgt=t;\n    af285Dmg',b'    u._af285DuelTarget=t;u._af285DuelUntil=elapsed+3;\n    u._afTgt=t;\n    afM10DuelMarkReceipt.add(c);\n    af285Dmg'),(b"    if(u.heroType==='afn_kirik_saat_efendisi'&&e.s===18&&when==='impact'&&!afA10ClockFieldReceipt.has(c))continue;",b"    if(u.heroType==='af37_kizil_duellocu'&&e.s===7&&when==='impact'&&!afM10DuelMarkReceipt.has(c))continue;\n    if(u.heroType==='afn_kirik_saat_efendisi'&&e.s===18&&when==='impact'&&!afA10ClockFieldReceipt.has(c))continue;")],
'M18':[(b"""    for(const v of victims){af285Dmg(u,v,u.atk*.4,true,'#d6f3ff');af264Slow(v,1.8,2.5);if(!v.isBarrier)af327Timed(v,'tslow','tslowUntil',v.isBoss?1.08:1.2,2);
      af285LibEmit(u,'fx_ice_slash',v.x,v.lane,.8,3,11,1.45);}""",b"""    for(const v of victims){
      const shield=v.absorbUntil>elapsed?(v.absorb||0):0,tempo=v.tslow,tempoUntil=v.tslowUntil;
      const dealt=af285Dmg(u,v,u.atk*.4,true,'#d6f3ff');
      const chilled=af264Slow(v,1.8,2.5);
      if(!v.isBarrier)af327Timed(v,'tslow','tslowUntil',v.isBoss?1.08:1.2,2);
      if(dealt>0||shield>(v.absorbUntil>elapsed?(v.absorb||0):0)||chilled||
         v.tslow!==tempo||v.tslowUntil!==tempoUntil)
        af285LibEmit(u,'fx_ice_slash',v.x,v.lane,.8,3,11,1.45);
    }""")]
}
def apply(s,ops):
 for a,b in ops:
  assert s.count(a)==1,(a[:120],s.count(a))
  s=s.replace(a,b,1)
 return s
def reverse(s,ops):return apply(s,[(b,a) for a,b in reversed(ops)])
def main():
 nine,base=[Path(p).read_bytes() for p in sys.argv[1:3]];assert H(nine)==BASE9 and H(base)==BASE16
 o=base; allops=[]
 for key,ops in EDITS.items():
  separate=apply(nine,ops); assert H(separate)==EXPECTED[key],(key,H(separate));assert reverse(separate,ops)==nine
  o=apply(o,ops);allops.extend(ops)
 assert reverse(o,allops)==base
 for keys in itertools.permutations(EDITS):
  c=base
  for k in keys:c=apply(c,EDITS[k])
  assert c==o
 pat=rb'<script\b([^>]*)>(.*?)</script\s*>';a,b=re.findall(pat,base,re.S|re.I),re.findall(pat,o,re.S|re.I);assert len(a)==len(b)==116
 changed=[i for i,(x,y) in enumerate(zip(a,b)) if x!=y]
 for i in changed:subprocess.run(['node','--check'],input=b[i][1],check=True)
 with Path(sys.argv[3]).open('xb') as f:f.write(o)
 print(json.dumps({'base':H(base),'candidate':H(o),'bytes':len(o),'standalone':EXPECTED,'changed_scripts':changed,'rollback_exact':True,'order_equal':True,'syntax':'PASS','status':'STAGED_NOT_ACCEPTED'},indent=2))
if __name__=='__main__':main()
