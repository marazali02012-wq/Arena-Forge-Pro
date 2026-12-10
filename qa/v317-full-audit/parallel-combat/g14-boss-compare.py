from pathlib import Path
import json,sys
a,b=[json.loads((Path(d)/'results.json').read_text()) for d in sys.argv[1:]]
assert a['sha']=='c5c6bc98499926379536bb054fef7d755637fdf150f8ad5eae96e6d9accafd49'
assert b['sha']=='7af3d6b6c7827cdc376848c60d96088a0bda6966a728d968ac4a11a02f37af4b'
assert not a['errors'] and not b['errors'] and len(a['rows'])==len(b['rows'])==2
o={}
def splits(q):
 return [[s for s in q['sh'] if s[0]==key] for key in ('global','rig')]
for p,q in zip(a['rows'],b['rows']):
 assert p['width']==q['width']
 for k in ('start','normal','special','playerHit','results','k0'):
  assert p[k]==q[k],(p['width'],k)
 P,Q=p['shadow'],q['shadow']; A,B=splits(P),splits(Q)
 assert len(A[0])==len(B[0])==P['unitCount'] and A[0]==B[0] and len(A[1])==1 and len(B[1])==0
 assert p['fallback']==q['fallback'] and list(map(len,splits(q['fallback'])))==[0,1]
 boss=A[1][0]
 closest=min(A[0],key=lambda x:abs(x[1]-boss[1]));assert abs(closest[2]-boss[2])<5
 assert len(p['steps'])==len(q['steps']) and p['k0'] is not None
 k=p['k0']
 for i,(r,s) in enumerate(zip(p['steps'],q['steps'])):
  assert {z:r[z] for z in r if z not in ('shadow','bodyDraw')}=={z:s[z] for z in s if z not in ('shadow','bodyDraw')},(p['width'],i)
  if i>=k:assert r['shadow']==s['shadow'],(p['width'],i,r['shadow'],s['shadow'])
 assert any(x[0]=='rig' for row in q['steps'][k:] for x in row['shadow'])
 o[p['width']]={'primaryBossShadowCounts':[2,1],'allPrimaryPass':[len(P['sh']),len(Q['sh'])],'fallbackDedicatedCounts':[1,1],'contactCenterDifferenceY':abs(closest[2]-boss[2]),'sameDeathAndCombatTicks':len(p['steps']),'hit':p['playerHit']}
print(json.dumps(o,indent=2))
