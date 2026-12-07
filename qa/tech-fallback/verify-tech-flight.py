import json,sys
from pathlib import Path
base='9e8ddd4757a53a1c66e42c14cad7ed4bcddf41f7b8031da167d6c4cac60483db'
candidate='fe31047ab0a43fda3ce35fa0c3e3dd493fb8eb7b9fdd8e90da47acc061fd408e'
ids={'af37_muhendis_nisanci':'bullet','af37_savas_muhendisi':'shell'}
where=Path(sys.argv[1]);out=Path(sys.argv[2]);rows=[]
for w in (740,800):
    def load(v,sha):
        a=json.loads((where/f'tech-{v}-{w}.json').read_text())
        assert a['sha']==sha and not a['errors']
        d={(x['type'],x['team']):x for x in a['results']}
        assert len(d)==4 and {k[0] for k in d}==set(ids)
        return d
    a,b=load('base',base),load('new',candidate)
    assert a.keys()==b.keys()
    for (id,team),x in a.items():
        y=b[id,team];k=(w,id,team);kind=ids[id]
        assert not any(p[n] for p in (x,y) for n in ('errors','drawErrors','atlasErrors')),k
        assert not x['bakedFrames'] and len(y['bakedFrames'])>=12,k
        assert x['hits']==y['hits']==2 and x['applied']==y['applied']>0,k
        assert len(x['shots'])==len(y['shots'])==2,k
        assert x['impacts']==y['impacts'] and len(y['impacts'])>=1,k
        for q,r in zip(x['shots'],y['shots'],strict=True):
            assert q['kind']==r['kind']==kind and q['t0']==r['t0'] and q['t1']==r['t1'] and q['x']==r['x'],(k,q,r)
            assert abs((q['y']-q['anchorY'])-(r['y']-r['anchorY']))<.0001,(k,q,r)
            assert r['frame']==7,(k,r)
            if kind=='bullet':
                assert 0<=r['skew']<=3.5,(k,r)
            else:
                for n in ('atX','fromX','lane','fromLane'):assert q[n]==r[n],(k,q,r)
        for r,h in zip(y['shots'],y['impacts']):
            assert r['t0']<r['t1']<=h['t']<=r['t1']+.04001 and h['damage']>0,(k,r,h)
            if kind=='shell':
                assert len(h['area'])==2 and h['area'][0]>0 and h['area'][1]==0,(k,h)
        rows.append({'id':id,'team':team,'width':w,'kind':kind,'frameCount':len(y['bakedFrames']),'shots':y['shots'],'impacts':y['impacts']})
o={'base':base,'candidate':candidate,'cases':len(rows),'shots':sum(len(r['shots']) for r in rows),'impacts':sum(len(r['impacts']) for r in rows),'maxBulletSourceDrift':max(q['skew'] for r in rows if r['kind']=='bullet' for q in r['shots']),'rows':rows}
out.write_text(json.dumps(o,ensure_ascii=False,separators=(',',':'))+'\n')
print({k:v for k,v in o.items() if k!='rows'})
