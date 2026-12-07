import json,sys
from pathlib import Path
base="34cf6b04aa51652fd4b4244ee1c976e68790983cd6eb5b48bc69e59f57268014"
candidate="dcf88a0a64e4473ac180dc07e7dae625efd79711a3cf9650d16e2cf6fe619066"
ids={'af37_arbaletci','af37_kesifci','af37_orman_okcu'}
where=Path(sys.argv[1]);report=Path(sys.argv[2]);rows=[];raw_y=0
for w in (740,800):
    def load(v,sha):
        a=json.loads((where/f'bow-{v}-{w}.json').read_text());assert a['sha']==sha and not a['errors']
        d={(x['type'],x['team']):x for x in a['results']}
        assert len(d)==6 and {k[0] for k in d}==ids
        return d
    a,b=load('base',base),load('new',candidate)
    assert a.keys()==b.keys()
    for (id,team),x in a.items():
        y=b[id,team]
        assert not(x['errors'] or y['errors'] or x['atlasErrors'] or y['atlasErrors'] or x['drawErrors'] or y['drawErrors'])
        assert not x['bakedFrames'] and len(y['bakedFrames'])>=12
        assert x['hits']==y['hits']==2 and x['applied']==y['applied']>0
        assert x['impacts']==y['impacts'] and len(x['impacts'])==2
        assert len(x['shots'])==len(y['shots'])==2
        for q,r,h in zip(x['shots'],y['shots'],y['impacts'],strict=True):
            assert q['kind']==r['kind']=='arrow' and q['t0']==r['t0'] and q['t1']==r['t1'] and q['x']==r['x']
            raw_y=max(raw_y,abs(q['y']-r['y']))
            assert abs((q['y']-q['anchorY'])-(r['y']-r['anchorY']))<.0001,(w,id,team,q,r)
            assert r['frame']==7 and 0<=r['skew']<=2.5
            assert r['t0']<r['t1']<=h['t']<=r['t1']+.04001
        rows.append({'name':y['name'],'team':team,'width':w,'frameCount':len(y['bakedFrames']),'shots':y['shots'],'impacts':y['impacts']})
out={'base':base,'candidate':candidate,'cases':len(rows),'arrowReleases':sum(len(r['shots']) for r in rows),'maxMuzzleOffsetCssPx':max(s['skew'] for r in rows for s in r['shots']),'maxRawSceneY':round(raw_y,5),'rows':rows}
report.write_text(json.dumps(out,ensure_ascii=False,separators=(',',':'))+'\n')
print({k:v for k,v in out.items() if k!='rows'})
