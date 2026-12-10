#!/usr/bin/env python3
"""Use both exact HTMLs in memory only; write separate result JSON after assertion."""
from pathlib import Path
from hashlib import sha256
import json,sys,subprocess
from apply import BASE,apply
s=Path(sys.argv[1]).read_bytes()
assert sha256(s).hexdigest()==BASE
candidate=apply(s)
def take(b,x,y):
    i=b.rindex(x)
    return b[i:b.index(y,i)]
assert take(s,b'function settleTrophyRewards(){',b'// Migrate older profiles:')==take(candidate,b'function settleTrophyRewards(){',b'// Migrate older profiles:')
r=Path(__file__).with_name('verify.cjs')
stock=json.loads(subprocess.run(['node',str(r),'-','red'],input=s,capture_output=True,check=True).stdout)
new=json.loads(subprocess.run(['node',str(r),'-','green'],input=candidate,capture_output=True,check=True).stdout)
for a in ('single','batch'):
    for k in ('deltaCredits','deltaShards'):assert stock[a][k]==new[a][k]
for k in ('locked','alreadyClaimed','belowView','failedSave'):assert stock[k]==new[k]
print(json.dumps({'stock':stock,'candidate':new},ensure_ascii=False,indent=2))
