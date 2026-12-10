from pathlib import Path
import json,sys,math
p,q,r=[json.loads((Path(d)/'trace.json').read_text()) for d in sys.argv[1:4]]
assert p['sha']=='d708e4ce52391a949e084f8c02e1049e9d2760647a758d1862c75d8904f0766b'
assert q['sha']==r['sha']=='5283f97c0e5f47a192ca0b186433bc225557cc1df655e809bd4b031ab7864413'
out={}
for label,d in zip(('740-parent','740-candidate','800-candidate'),(p,q,r)):
 rows=d['rows']; assert len(rows)==49 and d['reapplied'] is False
 assert all(x['host']==y['host'] for x,y in zip(p['rows'],rows))
 assert all(a['client']['hp']==a['host'][:2] and a['client']['team']==['enemy','ally'] and all(abs(k+v-1)<1e-6 for k,v in zip(a['client']['at'],a['host'][2:])) for a in rows)
 hostFrames=[a['i'] for a in rows if a['hostFrozen']];assert hostFrames==list(range(33,42))
 active=[a for a in rows if a['client']['frozen']]
 if label.endswith('parent'): assert not active
 else:
  assert [a['i'] for a in active]==list(range(33,42))
  assert all(len(a['client']['frozen'])==1 and a['fx'][0]['a']==701 and a['fx'][0]['b']==702 for a in active)
  assert len({a['fx'][0]['id'] for a in active})==1
  first=active[0]['client']
  assert math.dist(first['bow']['bow'],first['frozen'][0][:2])<1e-6
  assert all(a['client']['frozen'][0][:2]==first['frozen'][0][:2] and a['client']['frozen'][0][0]>a['client']['frozen'][0][2] for a in active)
  assert [x['client']['frozen'][0][-2] for x in active]==sorted({x['client']['frozen'][0][-2] for x in active})
 assert rows[41]['client']['hp'][1]-rows[42]['client']['hp'][1]==12
 out[label]={'snapshots':len(rows),'hostFrames':len(hostFrames),'followerFrames':len(active),'impactHP':rows[42]['client']['hp'][1],'duplicateAccepted':d['reapplied']}
print(json.dumps(out,indent=2))
