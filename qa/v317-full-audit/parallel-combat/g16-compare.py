from pathlib import Path
from collections import Counter
import json,sys
p=json.loads((Path(sys.argv[1])/'trace.json').read_text())
assert p['sha']=='585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777'
assert len(p['rows'])==12
archive={'#613019','#ffb23b','#fff4cc'}
cases={}
for k,t in p['rows'].items():
 lane=int(k[-1])
 assert len(t)==80 and not any(r['hasArchivedPath'] for r in t) and sum(r['ownShots'] for r in t)==0,k
 assert all(abs(r[s]['vis'][1]-[101,152,203][lane])<9 for r in t for s in ('a','b')),k
 assert all(not any(i!=701 and n for i,n in r['trailCounts']) for r in t),k
 own=[(i,e) for i,r in enumerate(t) for e in r['log'] if e[0]=='hit']
 emitted=[(i,e[1]) for i,r in enumerate(t) for e in r['log'] if e[0]=='ownEmit']
 bone=sum(e[0]=='boneRender' for r in t for e in r['log'])
 trail=Counter(v for r in t for scope,v in r['strokes'] if scope=='blade-trail')
 signature=Counter(v for r in t for scope,v in r['strokes'] if scope=='m01-bone')
 assert not (archive & (set(trail)|set(signature))) and trail and bone,k
 assert sum(e[1]=='bone_wall' for e in emitted)==2,k
 assert all(t[i-1]['b']['hp']-t[i]['b']['hp']==sum(e[2] for j,e in own if j==i) for i in range(1,len(t))),k
 assert any(e[1]==701 and e[-1]=='hit' for _,e in own)
 assert len([e for _,e in own if e[-1]=='af285Physical'])==2 and {e[1] for _,e in own if e[-1]=='af285Physical'}=={701,703},(k,own)
 assert [(e[2],e[3]) for _,e in own]==[(17,'hit'),(11,'af285Physical'),(9,'af285Physical'),(17,'hit'),(17,'hit')],(k,own)
 cases[k]={'lane':lane,'m01OwnEffectCalls':emitted,'boneRenderFrames':bone,'meleeDamages':own,'trailColors':dict(trail),'m01BoneStrokeColors':dict(signature),'rejectedExactStrokes':0,'newMeleeProjectiles':0}
print(json.dumps({'sha':p['sha'],'cases':cases,'rows':12*80},indent=2))
