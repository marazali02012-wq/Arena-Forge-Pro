"""G02 preflight, exact V319/V320. Static and RNG checks only; no battle parity claim."""
import hashlib, json, difflib, subprocess, sys
from pathlib import Path
A,B=map(Path,sys.argv[1:3])
raw=[x.read_bytes() for x in (A,B)]
expected=['4ede02f15b2936a894c277b66479ba7462f1e32c9ebaa38e318e9690655d51f0','585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777']
assert [hashlib.sha256(x).hexdigest() for x in raw]==expected
lines=[x.decode().splitlines() for x in raw]
# Use unique full-line function headers and next function boundary, not brace parsing.
def span(src, start, end):
    a=[i for i,l in enumerate(src) if l.startswith(start)]
    assert len(a)==1,(start,a)
    b=next(i for i in range(a[0]+1,len(src)) if src[i].startswith(end))
    return '\n'.join(src[a[0]:b])
blocks=[('function attack(u,target){','function af323ApplyHit('),('function af323ApplyHit(','function '),('function af327AttackMods(','function af327PeriodMul('),('function tick(ts){','function '),('function af330SeedRng(','function af330NewSeed(')]
result={}
for start,end in blocks:
    x,y=[span(s,start,end) for s in lines]; assert x==y,start
    result[start]=hashlib.sha256(x.encode()).hexdigest()
# Compare the actual game RNG with the same seed and check a different seed.
rng=span(lines[0],'function af330SeedRng(','function af330NewSeed(')
js='let af330Seed=0,af330State=0;\n'+rng+'''\nconst assert=require('node:assert/strict');function seq(seed){af330SeedRng(seed);return Array.from({length:1000},()=>af330Rand());}assert.deepEqual(seq(12345),seq(12345));assert.notDeepEqual(seq(12345),seq(12346));console.log('RNG 1000/1000 same-seed values match');'''
print(subprocess.check_output(['node','-e',js],text=True).strip())
changes=[(tag,a,b,c,d) for tag,a,b,c,d in difflib.SequenceMatcher(None,*lines,autojunk=False).get_opcodes() if tag!='equal']
for tag,a,b,c,d in changes:
    changed='\n'.join(lines[0][a:b]+lines[1][c:d]); assert 'af330Rand(' not in changed and 'Math.random(' not in changed
print(json.dumps({'exact_inputs':expected,'unchanged_blocks':result,'changed_hunks':len(changes),'direct_rng_call_changes':0,'scope':'static source + isolated RNG; no real match proof'},indent=2))
