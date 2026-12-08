"""QA: report phase-specific ankle drift; ankle is NOT a sole contact point."""
import json, math, sys, zipfile
PHASES={'start':(15,21),'steady':(21,51),'stop':(51,57),'settled':(65,71)}
CASES=[(740,'ally'),(740,'enemy'),(800,'ally'),(800,'enemy')]
def measure(rows):
    assert len(rows)>=2
    def stance(r,i): return (r['p']+.5*i)%1<r['sf']
    dx=[abs(q['feet'][i][0]-p['feet'][i][0]) for p,q in zip(rows,rows[1:]) for i in (0,1) if stance(p,i) and stance(q,i)]
    ground=[max(r['soles'])-r['vis']['y'] for r in rows]
    assert dx and all(math.isfinite(x) for x in dx+ground)
    return dict(samples=len(dx),max_ankle_dx=max(dx),max_lowest_sole_air=max([0]+[-e for e in ground]),max_lowest_sole_sink=max([0]+ground))
def analyze(z):
    a,b=[json.loads(z.read(v+'/transition.json')) for v in ('v4','v7')]
    assert [(c['w'],c['team']) for c in a]==CASES==[(c['w'],c['team']) for c in b]
    result=[]
    for p,q in zip(a,b):
        x,y=p['trace'],q['trace']
        assert len(x)==len(y)==127
        assert all(r['command']==s['command'] and r['x']==s['x'] and r['hp']==s['hp'] for r,s in zip(x,y))
        for name,(lo,hi) in PHASES.items():
            m,n=measure(x[lo:hi]),measure(y[lo:hi])
            result.append(dict(width=p['w'],team=p['team'],phase=name,before=m,after=n))
    return result
if __name__=='__main__':
    with zipfile.ZipFile(sys.argv[1]) as z:
        assert z.testzip() is None
        rows=analyze(z)
    print(json.dumps(rows,indent=2))
