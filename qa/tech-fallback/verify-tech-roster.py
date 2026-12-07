from pathlib import Path
import json,sys,glob,math
from collections import Counter
base="9e8ddd4757a53a1c66e42c14cad7ed4bcddf41f7b8031da167d6c4cac60483db"
candidate="fe31047ab0a43fda3ce35fa0c3e3dd493fb8eb7b9fdd8e90da47acc061fd408e"
fresh={'af37_muhendis_nisanci','af37_savas_muhendisi'}
first=set('af37_alev_muhafizi af37_altin_muhafiz af37_kizil_duellocu af37_kristal_golem af37_ates_elementali af37_buz_elementali af37_buz_muhafizi af37_buz_sovalyesi af37_cuce_savasci af37_dovus_ustasi af37_dovus_ustasi_ii af37_elit_kadin_savasci af37_golge_avcisi af37_iskelet_kalkanli af37_iskelet_savasci af37_lav_golemi af37_ork_savasci af37_orman_ruhu af37_samuray af37_tas_devi af37_arbaletci af37_kesifci af37_orman_okcu af37_alev_silahcisi af37_ates_buyucusu af37_golge_buyucusu af37_isik_sifacisi af37_mavi_buyucu af37_nekromanci af37_ruh_cagirici af37_zehirci mage'.split())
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
assert counts=={'new':2,'preserved':32,'other':25}
out={'base':base,'candidate':candidate,'pairs':len(rows),'counts':dict(counts),'maxScreenYDrift':dy,'rows':rows}
Path(sys.argv[3]).write_text(json.dumps(out,ensure_ascii=False,separators=(',',':'))+'\n')
print({k:v for k,v in out.items() if k!='rows'})
