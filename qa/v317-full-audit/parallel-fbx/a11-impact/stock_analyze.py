import json,sys
from pathlib import Path
j=json.loads(Path(sys.argv[1]).read_bytes())
assert j['sha']==sys.argv[2]
out={}
for k,rs in j['rows'].items():
 c=next(x for x in ('rear-depart','special','depart','immune','ward') if k.endswith('-'+x))
 start,end=rs[0],rs[-1]
 assert all(r['hp'][0]==3000 and r['portal']==[39819,39819] and r['attacks']==[0,0] for r in rs),k
 assert end['hp'][1]<3000 if c in ('special','rear-depart') else end['hp'][1]==3000,k
 assert end['hp'][2]<3000 if c!='rear-depart' else end['hp'][2]==3000,k
 assert end['shields'][0]<start['shields'][0] if c=='ward' else end['shields']==start['shields'],k
 hf=[(i,r['hp'][1]-z['hp'][1],r['hp'][2]-z['hp'][2],r['shields'][0]-z['shields'][0]) for i,(z,r) in enumerate(zip(rs,rs[1:]),1) if (r['hp'],r['shields'])!=(z['hp'],z['shields'])]
 cues={kind:[i for i,r in enumerate(rs) for m in r['marks'] if m['kind']==kind] for kind in ('sheet19','sheet32','burst')}
 no_contact=c in ('depart','immune')
 assert len(cues['sheet19'])>0,k
 assert all(cues[q] for q in ('sheet32','burst')),k
 if not no_contact:
  primary=[i for i,d,_,a in hf if d<0 or a<0]
  assert len(primary)==1 and primary[0]==cues['sheet32'][0]==cues['burst'][0],(k,primary,cues)
 out[k]={'hp_last':end['hp'],'shield_delta':end['shields'][0]-start['shields'][0],'first_hits':hf,'visual_count':{q:len(l) for q,l in cues.items()},'false_primary_frames':(len(cues['sheet32'])+len(cues['burst'])) if no_contact else 0}
print(json.dumps({'stock_sha':j['sha'],'cases':out,'false_primary_frames_total':sum(x['false_primary_frames'] for x in out.values())},indent=2))
