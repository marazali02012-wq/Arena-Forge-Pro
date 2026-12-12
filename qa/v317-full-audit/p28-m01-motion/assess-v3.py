"""Measure M01 foot stance slip, swing continuity, grip and matched game state."""
import json,math,sys,os
from pathlib import Path
from statistics import mean
BASE='d47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b'
CAND=os.getenv('ARENA_MOTION_CANDIDATE','bc929432c662bfc850d07e2c4d0e1a249bf385eca7c75b8a76ccfdb45317eaea')
def metrics(c):
    trace=c['trace']; stance=[]; swing=[]; liftoff=[]; grip=[]; heads=[]
    for n,(r,s) in enumerate(zip(trace,trace[1:]),1):
        for j,(a,b) in enumerate(zip(r['actors'],s['actors'],strict=True)):
            x,y=a['pose'],b['pose']
            if not x or not y or not(a['live'] and b['live']):continue
            grip.append(math.dist(y['hand'],y['grip']))
            if x['tau'] is not None or y['tau'] is not None or min(x['weight'],y['weight'])<.98 or b['x']==a['x']: continue
            for i in range(2):
                q0,q1=[(t['phase']+.5*i)%1 for t in (x,y)]
                d=math.dist(x['feet'][i],y['feet'][i])
                if q0<=q1<x['stance']: stance.append((d,n,j,i))
                if q1>=x['stance']>q0: liftoff.append(d)
                if q1>=q0>=x['stance']: swing.append(d)
        if s['hits']:
            for k in (0,2):
                p,q=s['actors'][k:k+2]
                if p['live'] and q['live'] and p['pose'] and q['pose']:
                    heads.append(math.dist(p['pose']['head'],q['pose']['head']))
    return dict(stanceCount=len(stance),stanceMax=max(stance),stanceMean=mean(d[0] for d in stance),swingMax=max(swing),liftoffMax=max(liftoff),gripMax=max(grip),squadHeadMin=min(heads))
def state(row):
    return ({k:row[k] for k in ['t','hits','errors','graves','specialHits'] if k in row},[{k:a[k] for k in ['team','x','hp','live']} for a in row['actors']])
out={}
for pre,post in zip(sys.argv[1::2],sys.argv[2::2],strict=True):
    p,q=[json.loads(Path(f).read_text()) for f in (pre,post)]
    assert p['sha']==BASE and q['sha']==CAND
    for a,b in zip(p['cases'],q['cases'],strict=True):
        assert a['label']==b['label'] and not a['errors'] and not b['errors']
        assert [state(r) for r in a['trace']]==[state(r) for r in b['trace']]
        ma,mb=metrics(a),metrics(b)
        assert ma['stanceCount']==mb['stanceCount'] and mb['stanceMax'][0]<=min(.95,ma['stanceMax'][0]+.02)
        assert mb['liftoffMax']<=ma['liftoffMax']+.20 and mb['swingMax']<=ma['swingMax']+.20
        assert mb['squadHeadMin']>=ma['squadHeadMin']-.20
        assert mb['gripMax']<.00002
        out[a['label']]=dict(samples=len(a['trace']),before=ma,after=mb,normalHits=len(a['trace'][-1]['hits']),specialHits=len(a['trace'][-1].get('specialHits',[])),oneGrave=any(r.get('graves')==1 for r in a['trace']))
print(json.dumps(out,indent=2))
