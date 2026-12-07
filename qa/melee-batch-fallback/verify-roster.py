from collections import Counter
from pathlib import Path
import json,sys,glob,math
old,expected=('27058fd39421dc526d6878cdd2bb93c0bc48efd390fbc090c6c83c5c428478fb','31b40d738eb42ee95ac875823ac217b79189234f23aae727e9a6d9b9f60aca5f')
group={'af37_alev_muhafizi','af37_altin_muhafiz','af37_kizil_duellocu','af37_kristal_golem'}
pilots={'af37_agir_zirhli','af37_kilicli_asker'}
def load(pattern,sha):
    result={}
    for p in glob.glob(pattern):
        j=json.loads(Path(p).read_text());assert j['sha']==sha and not j['errors'],p
        for x in j['results']:
            assert not x['errors'] and not x['drawErrors'] and not x['atlasErrors'],x['type']
            k=x['type'],x['team'];assert k not in result
            result[k]=x
    assert len(result)==118 and len({k[0] for k in result})==59
    return result
a,b=load(sys.argv[1],old),load(sys.argv[2],expected)
assert a.keys()==b.keys()
rows=[];counts=Counter();maxScreenY=0
for k,x in sorted(a.items()):
    y=b[k]
    assert x['hits']>0 and x['hits']==y['hits'] and math.isclose(x['applied'],y['applied'],rel_tol=0,abs_tol=1e-8),(k,'damage parity',x['hits'],x['applied'],y['hits'],y['applied'])
    # Independent Chromium boots may choose backgrounds with a 2px vertical
    # drawing offset. Compare horizontal anchors/scale and expose the drift.
    assert x['xy'] and y['xy'] and x['xy']['x']==y['xy']['x'] and x['xy']['px']==y['xy']['px'],k
    maxScreenY=max(maxScreenY,abs(x['xy']['y']-y['xy']['y']))
    assert maxScreenY<=2.01,(k,maxScreenY)
    path='pilot' if k[0] in pilots else 'atlas' if x['atlas'] else 'rigid'
    if path=='atlas': assert x['paths']['atlas']>0 and y['paths']['atlas']>0,k
    if path=='rigid': assert x['paths']['rigid']>0 and x['handTransforms']>=2,k
    if k[0] in group:
        assert path=='rigid' and x['paths']['meshBake']==0 and y['paths']['meshBake']>0 and len(y['bakedFrames'])>=10,k
    else:
        assert not y['bakedFrames'],k
    if k[1]=='ally':
        counts[path]+=1
        if path=='rigid':counts['rigid_'+('melee' if x['delivery']=='melee' else 'ranged')]+=1
    rows.append({'id':k[0],'team':k[1],'rendererBefore':path,'delivery':x['delivery'],'hitCount':x['hits'],'damage':x['applied'],'newBakedFrames':len(y['bakedFrames'])})
assert counts=={'pilot':2,'atlas':23,'rigid':34,'rigid_melee':20,'rigid_ranged':14},counts
out={'base':old,'candidate':expected,'counts':dict(counts),'controlledPairs':len(rows),'maxScreenYDrift':maxScreenY,'rows':rows}
Path(sys.argv[3]).write_text(json.dumps(out,ensure_ascii=False,separators=(',',':'))+'\n')
print({k:v for k,v in out.items() if k!='rows'})
