import collections,json,math,sys
from pathlib import Path
a,b=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
fast='--mechanics-only' in sys.argv
assert len(a)==len(b) and len(a)>1
strip=lambda x:{k:v for k,v in x.items() if k!='draws'}
near=lambda x,y:math.isclose(x,y,abs_tol=1e-6)
counts=collections.Counter()
for s,n in zip(a,b):
 assert s['label']==n['label'] and s['init']==n['init']
 label=n['label'];tag=label.split('-')[-1]
 rs,ns=s['trace'],n['trace'];assert len(rs)==len(ns)==96
 assert [strip(x) for x in rs]==[strip(x) for x in ns],label
 counts[tag]+=1
 assert all(not x['draws'] for x in rs)
 events=ns[-1];ps=events['pulses'];ss=events['stuns']
 own=[(row,f) for row in ns for f in row['fields'] if f[0]==1]
 anydraw=lambda k,uid=None:any(z[0]==k and (uid is None or z[1]==uid) for row in ns for z in row['draws'])
 urows=lambda uid:[u for row in ns for u in row['units'] if u[0]==uid]
 assert all(len(p[3])<=6 for p in ps),label
 assert len({s[0] for s in ss})==len(ss),label
 for uid,d,worked,until,t in ss:
  assert near(d,.52) and (not worked or near(until-t,.52)),label
 # A valid field has one unchanged create event and exactly a 2.6-second life.
 if tag in ['escape','range','dies','empty','stun','capacity','normal','death']:
  assert not own and not ps and not ss and not anydraw('dial') and not anydraw('stun') and not anydraw('slow'),label
 else:
  assert own and ps,label
  seen=[f for row in ns for f in row['fx'] if f[1]=='clock_field']
  assert len({f[0] for f in seen})==1 and all(near(f[6],2.6) for f in seen),label
  r,f=own[0];assert near(f[3]-r['t'],2.6) and not events['fields'],(label,events['fields'])
  assert all(p[0]<f[3] and p[1]==f[2] and p[2]==f[1] for p in ps),label
  assert all(near(y[0]-x[0],.20) for x,y in zip(ps,ps[1:])),label
  assert all(u[2]==1500 for uid in [2,3,7,*range(40,48)] for u in urows(uid)),label
  if not fast:
   assert anydraw('dial') and not events['draws'],label
   assert all(near(z[3], f[2]) and z[2]==f[1] for t in ns for z in t['draws'] if z[0]=='dial'),label
 if tag in ['full','lite']:
  assert len(ps)==13 and len(ss)==2 and all(z[2] for z in ss),label
  assert all(near(u[5],1.55) and near(u[4],u[6]) for u in urows(2) if u[4]>0),label
  assert not any(7 in p[3] for p in ps) and not anydraw('stun',7) and not anydraw('slow',7),label
  if not fast:
   assert anydraw('wind') and anydraw('stun',2) and anydraw('slow',2),label
   assert len({z[3] for row in ns for z in row['draws'] if z[0]=='wind'})>=5,label
 if tag=='boss':
  assert not ss and all(near(u[5],1.15) and u[7]==0 for u in urows(2) if u[4]>0),label
  assert any(u[4]>0 for u in urows(2)) and not anydraw('stun',2),label
  p=next(row for row in ns if row['pulses']);u=next(u for u in p['units'] if u[0]==2);assert near(u[4]-p['t'],.20),label
  if not fast:assert anydraw('slow',2),label
 if tag=='gate':
  assert ss and not ss[0][2] and not anydraw('stun',2),label
  if not fast:assert anydraw('slow',2),label
 if tag in ['immune','barrier']:
  assert all(u[4]==u[6]==u[7]==0 for u in urows(2)) and not anydraw('stun',2) and not anydraw('slow',2),label
 if tag=='enter':
  lane=ps[0][2];assert not any(7 in p[3] for p in ps[:3]) and any(7 in p[3] for p in ps[3:]) and any(x[0]==7 and x[2] for x in ss),label
 if tag=='reenter':
  assert 2 in ps[0][3] and not any(2 in p[3] for p in ps[2:6]) and any(2 in p[3] for p in ps[6:]) and len([x for x in ss if x[0]==2])==1,label
 if tag=='capacity':
  assert any(len(t['fields'])==8 for t in ns) and all(len(t['fields'])<=8 for t in ns),label
 if tag=='cap':
  assert any(len(p[3])==6 for p in ps) and len(set().union(*(set(p[3]) for p in ps)))==6,label
 if tag=='origin':
  assert events['flows'][0][2]==ps[0][2] and next(u for u in events['units'] if u[0]==1)[3]!=ps[0][2],label
 if tag=='midDeath':
  assert not any(u[0]==1 and u[2]>0 for u in events['units']) and len(ps)>=10,label
 if tag=='normal':
  assert events['norm'] and all(x[1]==24 for x in events['norm']),label
 if not fast:
  for z in ns:
   for kind,uid,*etc in z['draws']:
    if kind not in ('slow','stun'):continue
    u=next(u for u in z['units'] if u[0]==uid)
    assert u[2]>0 and not u[10] and u[11]<=z['t'] and u[4]>z['t'],label
    if kind=='stun':assert not u[9] and u[7]>z['t'],label
print(len(a),'eşli Chromium koşusu /',sum(len(q['trace']) for q in a),'eşli oyun adımı;',dict(counts))
print('Dünya/HUD etkileri hariç tüm kaydedilen motor durumu ve yerleşik olaylar birebir.')
