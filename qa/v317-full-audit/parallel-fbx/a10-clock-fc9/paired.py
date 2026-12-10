import json
from pathlib import Path
import sys

def trace(directory, sha):
    j=json.loads((Path(directory)/'trace.json').read_bytes())
    assert j['sha']==sha and len(j['rows'])==60
    return j['rows']

before=trace(sys.argv[1],'fc9cc97f08b2367dcee6b1a9ff73ab2024545d75ae69bcfc1265d166092c06bb')
after=trace(sys.argv[2],'c5e7b1e7cba03f2d9f7a54f90b1743d698e1c3e22ce45d322c8ee7a5305cf9c8')
assert before.keys()==after.keys()
counts=dict(cases=0,ticks=0,false_before=0,false_after=0,legitimate_draws_unchanged=0)
for k, old in before.items():
    new=after[k]
    assert len(old)==len(new)==155,k
    counts['cases']+=1
    for idx,(a,b) in enumerate(zip(old,new)):
        counts['ticks']+=1
        assert {key:v for key,v in a.items() if key!='overlays'}=={key:v for key,v in b.items() if key!='overlays'},(k,idx)
        if k.endswith('-pre-depart'):
            assert not a['actualFields'] and not b['actualFields'] and not a['marks'] and not b['marks']
            assert not b['overlays'],(k,idx)
            counts['false_before']+=len(a['overlays'])
            counts['false_after']+=len(b['overlays'])
        else:
            assert a['overlays']==b['overlays'],(k,idx)
            counts['legitimate_draws_unchanged']+=len(a['overlays'])
assert counts==dict(cases=60,ticks=9300,false_before=480,false_after=0,legitimate_draws_unchanged=1920),counts
print(json.dumps(counts,indent=2))
