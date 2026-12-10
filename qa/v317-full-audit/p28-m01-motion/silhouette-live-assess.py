"""Read only same-frame draw order. Screen-space ellipses are proxies, not alpha masks."""
import argparse,json,math
from pathlib import Path
from collections import Counter
p=argparse.ArgumentParser(description=__doc__);p.add_argument('candidate');a=p.parse_args()
PIN='1347c016f28520b7bf8cb04e5c398020544728da2fbe8b6ef35d479ce1a9c436'
def add(a,b):return (a[0]+b[0],a[1]+b[1])
def sub(a,b):return (a[0]-b[0],a[1]-b[1])
def mul(a,s):return (a[0]*s,a[1]*s)
def rotate(p,pivot,angle):
    x,y=sub(p,pivot); t=math.radians(angle)
    return add(pivot,(math.cos(t)*x-math.sin(t)*y,math.sin(t)*x+math.cos(t)*y))
def sample_disc(h,r):
    return [add(h,(x*r/12,y*r/12)) for x in range(-12,13) for y in range(-12,13) if x*x+y*y<=144]
def ellipse(quad,p):
    q0,q1,q2,q3=quad
    center=mul(add(q0,q2),.5);ux=mul(sub(q1,q0),.5);uy=mul(sub(q3,q0),.5);delta=sub(p,center)
    d=ux[0]*uy[1]-uy[0]*ux[1]
    if abs(d)<.00001:return False
    a=(delta[0]*uy[1]-delta[1]*uy[0])/d; b=(ux[0]*delta[1]-ux[1]*delta[0])/d
    return a*a+b*b<=1
def fractions(back,front,shield_angle):
    q=[rotate(point,front['shieldSocket'],shield_angle) for point in front['shieldQuad']]
    disc=sample_disc(back['head'],back['headRadius'])
    head=shield=shield_only=0
    for point in disc:
        hits_head=math.dist(point,front['head'])<=front['headRadius']
        hits_shield=ellipse(q,point)
        head+=hits_head;shield+=hits_shield;shield_only+=hits_shield and not hits_head
    den=len(disc)
    return dict(head=head/den,shield=shield/den,shield_only=shield_only/den,head_or_shield=(head+shield_only)/den)
def assess(rows):
    pairs=[]
    for j,x in enumerate(rows):
        for y in rows[j+1:]:
            if not x.get('rig') or not y.get('rig') or x['id']!='af37_kilicli_asker' or y['id']!=x['id']:continue
            if x['team']!=y['team'] or x['lane']!=y['lane'] or not x.get('group') or x['group']!=y.get('group'):continue
            if x['side']==y['side'] or abs(x['x']-y['x'])>1e-8:continue
            assert x['rank']<y['rank']
            base=fractions(x,y,0);trial={ang:fractions(x,y,ang) for ang in (-18,-12,-6,0,6,12,18)}
            best=min(trial,key=lambda ang:(trial[ang]['head_or_shield'],abs(ang)))
            pairs.append(dict(draw=[x['actor'],y['actor']], frontRank=y['rank'],mode=x['mode'],
                rendered=[x['handledBy'],y['handledBy']],tau=[x['tau'],y['tau']],
                headDistance=math.dist(x['head'],y['head']), shieldGrip=[math.dist(z['shieldHand'],z['shieldSocket']) for z in (x,y)],
                base=base,shieldAngle=best,boundedShieldOnly=trial[best]))
    return pairs

# Known positives/negative controls and mirrored affine transforms.
back={'head':(0,0),'headRadius':5}
front={'head':(0,0),'headRadius':5,'shieldSocket':(20,5),'shieldQuad':[(15,0),(25,0),(25,10),(15,10)]}
assert fractions(back,front,0)=={'head':1.,'shield':0.,'shield_only':0.,'head_or_shield':1.}
front['head']=(30,0)
for mir in (1,-1):
    q=[(mir*x,y) for x,y in [(15,0),(25,0),(25,10),(15,10)]]
    assert ellipse(q,(mir*20,5)) and not ellipse(q,(mir*20,40))
assert assess([])==[]
data=json.loads(Path(a.candidate).read_text());assert data['sha']==PIN
result={}
for c in data['cases']:
    overlays=[]
    for tick,r in enumerate(c['trace']):
        rows=r['silhouette']; assert list(range(len(rows)))==[q['rank'] for q in rows]
        if tick:assert rows and all(x['mode']=='2d' for x in rows)
        for q in assess(rows):
            overlays.append(dict(tick=tick,**q))
    result[c['label']]={'pairs':len(overlays),'paths':dict(Counter('/'.join(x['rendered']) for x in overlays)),
     'worst_head':sorted(overlays,key=lambda x:x['base']['head'],reverse=True)[:7],
     'best_shield_only_gain':sorted(overlays,key=lambda x:x['base']['head_or_shield']-x['boundedShieldOnly']['head_or_shield'],reverse=True)[:5]}
print(json.dumps({'scope':'exact same-frame draw order; geometric mask proxy, no runtime shield candidate', 'results':result},indent=2))
