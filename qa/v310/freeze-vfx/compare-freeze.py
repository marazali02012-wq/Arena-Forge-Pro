import json, sys
from pathlib import Path
old,new=map(Path,sys.argv[1:3])
a,b=[json.loads((p/'results.json').read_text()) for p in (old,new)]
assert len(a)==len(b)==4
report=[]
for x,y in zip(a,b):
    assert {k:v for k,v in x.items() if k!='trace'}=={k:v for k,v in y.items() if k!='trace'}
    assert x['cast']['name']=='Sonsuz Ayaz' and x['cast']['cool']==24
    dur=x['cast']['ops'][0]['dur']
    n=1 if dur==2.5 else 4
    count=0; first=None; settle=None
    for r,s in zip(x['trace'],y['trace'],strict=True):
        assert {k:v for k,v in r.items() if k not in ('paint','legacy')}=={k:v for k,v in s.items() if k not in ('paint','legacy')}, (x['mode'],r,s)
        assert r['errors']==0
        expect=len(r['frozen'])
        assert r['legacy']==expect and s['legacy']==0 and len(s['paint'])==expect, (r['t'],r['legacy'],s['legacy'],len(s['paint']),expect)
        if not expect: continue
        assert expect==n
        count+=1
        assert all(u[0] not in (1,6,7) and abs(u[5]-u[6])<1e-8 and u[7]==u[6] for u in s['units'] if u[6]>s['t'])
        for (px,py,w,h),v in zip(sorted(s['frozen']),sorted(s['paint'],key=lambda box:box['x']),strict=True):
            assert abs(px-v['x'])<.001 and abs(py-v['ground'])<.001 and v['w']<=min(48,w*1.10)+1e-6 and v['h']<=min(38,h*.54)+1e-6
        first=first or s['paint'][0]['h']
        settle=max(settle or 0,s['paint'][0]['h'])
    assert x['damage']['hpLoss']>40
    assert count>50 and settle>first*1.5
    assert y['trace'][0]['paint']==y['trace'][-1]['paint']==[]
    report.append(dict(mode=y['mode'],steps=len(y['trace']),recipients=n,freezeSeconds=dur,cooldownSeconds=y['cast']['cool'],damage=y['damage'],activeFrames=count,risePx=[round(first,2),round(settle,2)],sameMechanics=True))
print(json.dumps(report,ensure_ascii=False,indent=2))
