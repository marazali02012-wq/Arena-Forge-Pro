from pathlib import Path
import json,sys,glob,math
from collections import Counter
base="31b40d738eb42ee95ac875823ac217b79189234f23aae727e9a6d9b9f60aca5f"
candidate="7eb02a66c92a97dceec4106e40af5222ccb0e74e1ef596b022af70e50c7a43fd"
fresh={'af37_ates_elementali','af37_buz_elementali','af37_buz_muhafizi','af37_buz_sovalyesi','af37_cuce_savasci','af37_dovus_ustasi'}
first={'af37_alev_muhafizi','af37_altin_muhafiz','af37_kizil_duellocu','af37_kristal_golem'}
def load(pattern,sha):
    r={}
    for p in glob.glob(pattern):
        d=json.loads(Path(p).read_text())
        assert d['sha']==sha and not d['errors'],p
        for x in d['results']:
            k=x['type'],x['team']
            assert k not in r and not (x['errors'] or x['drawErrors'] or x['atlasErrors']),k
            r[k]=x
    assert len(r)==118 and len({k[0] for k in r})==59
    return r
a,b=load(sys.argv[1],base),load(sys.argv[2],candidate)
assert a.keys()==b.keys()
rows=[];counts=Counter();dy=0
for k,x in sorted(a.items()):
    y=b[k]
    assert x['hits']>0 and x['hits']==y['hits'] and math.isclose(x['applied'],y['applied'],rel_tol=0,abs_tol=1e-8),(k,'damage parity',x['applied'],y['applied'])
    assert x['xy']['x']==y['xy']['x'] and x['xy']['px']==y['xy']['px'],k
    dy=max(dy,abs(x['xy']['y']-y['xy']['y']))
    assert dy<=2.01,(k,dy)
    if k[0] in first|fresh:
        assert y['paths']['meshBake']>0 and len(y['bakedFrames'])>=10,k
        if k[0] in fresh:assert not x['bakedFrames'],k
        else:assert sorted(y['bakedFrames'])==sorted(x['bakedFrames']),k
    else:
        assert not y['bakedFrames'],k
        if x['atlas']:assert y['paths']['atlas']>0,k
    if k[1]=='ally':
        counts['new' if k[0] in fresh else 'preserved' if k[0] in first else 'other']+=1
    rows.append([k[0],k[1],x['hits'],x['applied'],len(x['bakedFrames']),len(y['bakedFrames'])])
assert counts=={'new':6,'preserved':4,'other':49}
out={'base':base,'candidate':candidate,'pairs':len(rows),'counts':dict(counts),'maxScreenYDrift':dy,'rows':rows}
Path(sys.argv[3]).write_text(json.dumps(out,ensure_ascii=False,separators=(',',':'))+'\n')
print({k:v for k,v in out.items() if k!='rows'})
