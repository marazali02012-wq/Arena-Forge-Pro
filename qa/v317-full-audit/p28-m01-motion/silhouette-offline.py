"""Compute an upper bound on shield-only M01 readability from prior true engine captures.
Rig head radius gives a circle proxy, not measured pixel occlusion. Tie order reconstructed,
not asserted live until the same-frame collector is run.
"""
import json,math,re,sys
from collections import Counter
from hashlib import sha256
from pathlib import Path
PIN='d47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b'
s=Path(sys.argv[1]).read_bytes()
assert sha256(s).hexdigest()==PIN
prefix=b'Object.assign(AF321_RIGS,{"af37_kilicli_asker":'
assert s.count(prefix)==1
i=s.index(prefix)+len(prefix)
rig=json.JSONDecoder().raw_decode(s[i:i+4100].decode(errors='replace'))[0]
assert rig['wh']=='L' and rig['shd']['h']=='R' and len(rig['w'])==1
assert s.count(b'const af320Order=units.slice().sort((a,b)=>((a.lane|0)-(b.lane|0))||(a.x-b.x))')==1
assert s.count(b' af320BodyOrder.forEach(u=>{if(u.lane!==af316Lane)')==1
assert s.count(b'  units.sort((a,b)=>a.x-b.x);')==1
def equal_discs(r,d):
    if d>=2*r:return 0.
    x=d/(2*r)
    return (2*math.acos(x)-2*x*math.sqrt(1-x*x))/math.pi
def replay(trace):
    order=list(range(len(trace[0]['actors'])))
    rows=[]; negative=Counter()
    for tick,frame in enumerate(trace):
        by=frame['actors']
        # tick sort at simulation entry uses last observed X; body sort uses current X. Python
        # sorting is stable like current JS, but warm setup and hidden ordering need live capture.
        key=(trace[tick-1] if tick else frame)['actors']
        order=sorted((j for j in order if by[j]['live']),key=lambda j:key[j]['x'])
        draw=sorted(order,key=lambda j:by[j]['x'])
        for j,k in [(0,1),(2,3),(0,2),(1,3)]:
            a,b=by[j],by[k]
            if not (a['live'] and b['live'] and a['pose'] and b['pose']):negative['nonlive']+=1;continue
            if a['team']!=b['team']:negative['opposite_team']+=1;continue
            if abs(a['vis']['x']-b['vis']['x'])>.15:negative['not_equal_x']+=1;continue
            p,q=a['pose'],b['pose']
            r=rig['hr']*min(abs(p['scale']),abs(q['scale']))
            d=math.dist(p['head'],q['head'])
            headcover=equal_discs(r,d)
            # Even removing 100% of front shield pixels cannot improve this head/head proxy.
            rows.append(dict(tick=tick,pair=[j,k],drawOrderProjection=[n for n in draw if n in (j,k)],
              visualXDelta=abs(a['vis']['x']-b['vis']['x']),visualYDelta=abs(a['vis']['y']-b['vis']['y']),
              headDistance=d, headRadiusProxy=r, unavoidableHeadAreaProxy=headcover))
    return {'same_x_live':len(rows),'negative':negative,'worst_head_overlap':sorted(rows,key=lambda q:q['unavoidableHeadAreaProxy'],reverse=True)[:5]}
rr={x['label']:replay(x['trace']) for x in json.loads(Path(sys.argv[2]).read_text())['cases']}
# Mutation controls keep geometry detector honest.
assert abs(equal_discs(5,0)-1)<1e-10
assert equal_discs(5,10)==equal_discs(5,15)==0
assert 0<equal_discs(5,7)<equal_discs(5,4)<1
print(json.dumps({'scope':'offline exact source + true prior joint captures; drawn alpha or runtime draw tie-order not verified','cases':rr},indent=2))
