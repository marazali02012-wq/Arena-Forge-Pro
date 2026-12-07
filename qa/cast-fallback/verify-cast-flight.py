import json,sys,math
from pathlib import Path
base='dcf88a0a64e4473ac180dc07e7dae625efd79711a3cf9650d16e2cf6fe619066'
candidate='9e8ddd4757a53a1c66e42c14cad7ed4bcddf41f7b8031da167d6c4cac60483db'
ids=set('af37_alev_silahcisi af37_ates_buyucusu af37_golge_buyucusu af37_isik_sifacisi af37_mavi_buyucu af37_nekromanci af37_ruh_cagirici af37_zehirci mage'.split())
where=Path(sys.argv[1]);report=Path(sys.argv[2]);rows=[];raw_y=0
for w in (740,800):
    def load(v,sha):
        a=json.loads((where/f'cast-{v}-{w}.json').read_text())
        assert a['sha']==sha and not a['errors']
        d={(x['type'],x['team']):x for x in a['results']}
        assert len(d)==18 and {k[0] for k in d}==ids
        return d
    a,b=load('base',base),load('new',candidate)
    assert a.keys()==b.keys()
    for (id,team),x in a.items():
        y=b[id,team];k=(w,id,team)
        assert not any(p[n] for p in (x,y) for n in ('errors','drawErrors','atlasErrors')),k
        assert not x['bakedFrames'] and len(y['bakedFrames'])>=10,k
        assert x['hits']==y['hits']>0 and x['applied']==y['applied']>0,k
        assert x['impacts']==y['impacts'] and len(x['impacts'])>=1,k
        assert len(x['shots'])==len(y['shots'])>=len(x['impacts']),k
        for q,r in zip(x['shots'],y['shots'],strict=True):
            assert q['kind']==r['kind']=='bolt' and q['t0']==r['t0'] and q['t1']==r['t1'] and q['x']==r['x'],(k,q,r)
            raw_y=max(raw_y,abs(q['y']-r['y']))
            assert abs((q['y']-q['anchorY'])-(r['y']-r['anchorY']))<.0001,(k,q,r)
            assert r['frame']==7 and 0<=r['skew']<=3.5,(k,r)
        for r,h in zip(y['shots'],y['impacts']):
            assert r['t0']<r['t1']<=h['t']<=r['t1']+.04001,(k,r,h)
        rows.append({'id':id,'name':y['name'],'team':team,'width':w,'frameCount':len(y['bakedFrames']),'shots':y['shots'],'impacts':y['impacts']})
out={'base':base,'candidate':candidate,'cases':len(rows),'boltReleases':sum(len(r['shots']) for r in rows),'impacts':sum(len(r['impacts']) for r in rows),'maxMuzzleOffsetCssPx':max(s['skew'] for r in rows for s in r['shots']),'maxRawSceneY':round(raw_y,5),'rows':rows}
report.write_text(json.dumps(out,ensure_ascii=False,separators=(',',':'))+'\n')
print({k:v for k,v in out.items() if k!='rows'})
