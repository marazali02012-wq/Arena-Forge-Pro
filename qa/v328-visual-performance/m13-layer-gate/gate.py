import argparse,json,math,sys
from pathlib import Path
D=Path(__file__).parent
ref=json.loads((D/'projected.json').read_text())
assert ref['source'].startswith('93470ce5')
r=ref['rig']
dist=math.dist
def add(a,b): return (a[0]+b[0],a[1]+b[1])
def sub(a,b): return (a[0]-b[0],a[1]-b[1])
def mul(a,k): return (a[0]*k,a[1]*k)
def cross(a,b):return a[0]*b[1]-a[1]*b[0]
def chain(S,H,L1,L2,side):
 d=dist(S,H)
 if not abs(L1-L2)+.75<d<L1+L2-1.5:return None
 v=mul(sub(H,S),1/d)
 h=(L1**2-L2**2+d**2)/(2*d)
 return add(add(S,mul(v,h)),mul((-v[1],v[0]),side*math.sqrt(max(0,L1**2-h**2))))
def lens(S):return dist(r['s'+S],r['e'+S]),dist(r['e'+S],r['h'+S])
# Bottom-to-top. Only finger plates may cover the axe grip area.
ORDER=['torso','far_forearm','far_palm','near_forearm','near_palm','axe','far_fingers','near_fingers']
def make(row):
 t=row['scale']; sL=row['shoulder'];sR=row['shoulderR']; d=row['facing']
 axle=sub(*row['shaft'][::-1]); heading=math.atan2(axle[1],axle[0]); right=row['right']
 l1,l2=map(lambda v:v*t,lens('L'));r1,r2=map(lambda v:v*t,lens('R'))
 oldLeft=row['left']; best=None
 for angle in range(-60,61,10):
  a=heading+math.radians(angle)*d; u=(math.cos(a),math.sin(a))
  for yy in range(-32,33,4):
   for xx in range(-36,33,4):
    near=add(right,(xx*t*d,yy*t));far=sub(near,mul(u,30*t))
    E=chain(sL,far,l1,l2,-d);F=chain(sR,near,r1,r2,d)
    if E is None or F is None:continue
    cost=dist(near,right)**2+.32*dist(far,oldLeft)**2+(.09*angle)**2
    if best is None or cost<best[0]:best=(cost,u,near,far,E,F)
 if best is None:raise ValueError('no achievable grip at '+repr(row))
 _,u,near,far,E,F=best
 return {**{k:row[k] for k in ['width','height','facing','phase','i']},'hands':{'far':{'wrist':far,'elbow':E},'near':{'wrist':near,'elbow':F}},
  'axe':{'butt':sub(far,mul(u,16*t)), 'tip':add(near,mul(u,42*t)), 'farSocket':far,'nearSocket':near},'order':ORDER[:]}
def key(x):return tuple(x[k] for k in ('width','height','facing','phase','i'))
def check(frame,row):
 e=[]; t=row['scale']; ax=frame['axe']; shaft=sub(ax['tip'],ax['butt']); dist_axis=math.hypot(*shaft)
 if abs(dist_axis/t-88)>.8:e.append('shaft_length')
 if frame['order']!=ORDER:e.append('layer_order')
 for layer,side,skey in [('far','L','shoulder'),('near','R','shoulderR')]:
  H=frame['hands'][layer]['wrist']; E=frame['hands'][layer]['elbow']; S=row[skey]; socket=ax[layer+'Socket']; L1,L2=lens(side)
  if dist(H,socket)>max(.65,1.25*t):e.append(layer+'_wrist_gap')
  if abs(dist(S,E)/t-L1)>1 or abs(dist(E,H)/t-L2)>1:e.append(layer+'_arm_stretch')
  if dist(S,H)>(L1+L2-1.5*t)*t:e.append(layer+'_locked_elbow')
  hs=sub(socket,ax['butt'])
  if dist_axis<.01 or abs(cross(shaft,hs))/max(dist_axis,.01)>.75*t:e.append(layer+'_off_axis')
  else:
   along=sum(a*b for a,b in zip(hs,shaft))/dist_axis/t
   if abs(along-(16 if layer=='far' else 46))>1.0:e.append(layer+'_socket_slide')
 if dist(ax['farSocket'],ax['nearSocket'])<24*t:e.append('overlapping_hands')
 return e
def cross_valid(frames):
 failures=[]; F={key(f):f for f in frames}
 if len(frames)!=len(F):failures.append(('global',['duplicate_frame']))
 for row in ref['rows']:
  k=key(row)
  if k not in F:failures.append((k,['missing_frame']));continue
  f=F.pop(k); errors=check(f,row)
  if not all(math.isfinite(float(v)) for p in [*f['axe'].values(),*[q for z in f['hands'].values() for q in z.values()]] for v in p):errors.append('not_finite')
  if errors:failures.append((k,errors))
 if F:failures.append(('global',['unexpected_frame']))
 return failures
def main():
 ap=argparse.ArgumentParser();ap.add_argument('candidate',nargs='?');ap.add_argument('--fixture',action='store_true');ap.add_argument('--emit',action='store_true');args=ap.parse_args()
 if args.emit:
  print(json.dumps({'mode':'synthetic_coordinates_only','frames':[make(r) for r in ref['rows']]},indent=2));return
 if args.fixture:
  from copy import deepcopy
  good=[make(r) for r in ref['rows']];tests={}
  for name in ('PASS','GAP','STRETCH','ORDER','SLIDING','SQUASH','MISSING'):
   f=deepcopy(good);x=f[0]
   if name=='GAP':x['hands']['near']['wrist']=add(x['hands']['near']['wrist'],(5,0))
   if name=='STRETCH':x['hands']['far']['elbow']=add(x['hands']['far']['elbow'],(0,12))
   if name=='ORDER':x['order'][5],x['order'][7]=x['order'][7],x['order'][5]
   if name=='SLIDING':x['axe']['farSocket']=add(x['axe']['farSocket'],(6,0))
   if name=='SQUASH':x['axe']['tip']=x['axe']['nearSocket']
   if name=='MISSING':f.pop()
   tests[name]=cross_valid(f)
  assert not tests['PASS'] and all(tests[k] for k in tests if k!='PASS')
  print(json.dumps({'scope':'geometry only, not art acceptance','samples':len(good),'source':ref['source'],'fixtures':tests},indent=2));return
 d=json.loads(Path(args.candidate).read_text());e=cross_valid(d['frames']);print(json.dumps({'geometryPassed':not e,'artAccepted':False,'errors':e},indent=2));sys.exit(bool(e))
if __name__=='__main__':main()
