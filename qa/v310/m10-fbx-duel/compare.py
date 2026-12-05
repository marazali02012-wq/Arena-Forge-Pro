from pathlib import Path
import hashlib,json,sys
def load(s):return {r['label']:r for r in json.loads(Path(s).read_bytes())}
old=load(sys.argv[1]);new=load(sys.argv[2]);assert new.keys()<=old.keys()
metrics={'cases':0,'ticks':0,'normal_hits':0,'special_hits':0,'original_title_clashes':0,'candidate_title_clashes':0,'with_mark':0,'mark_visible':0}
for name,n in new.items():
 o=old[name];ne=n['trace'];oe=o['trace'];assert n['errors']==o['errors']==[]
 assert len(ne)==len(oe),name
 for t,b in zip(ne,oe):
  for k in ('t','x','p','prog','mark','until','lane','normal','hits','errors'):
   assert t[k]==b[k],(name,k,t[k],b[k])
  assert [{k:v for k,v in e.items() if k!='id'} for e in t['events']]==[{k:v for k,v in e.items() if k!='id'} for e in b['events']],name # FX sequence ID is allocated per fixture order.
  metrics['with_mark']+=bool(t['mark'] and t['t']<t['until'])
  metrics['mark_visible']+=bool(t.get('seals'))
 for k,out in (('hits','special_hits'),('normal','normal_hits')):metrics[out]+=len(ne[-1][k])
 metrics['original_title_clashes']+=sum(t.get('titleClash',0) for t in oe)
 metrics['candidate_title_clashes']+=sum(t['titleClash'] for t in ne)
 assert not any(t['overlap'] or t['titleClash'] for t in ne)
 metrics['cases']+=1
 metrics['ticks']+=len(ne)
print(json.dumps(metrics,indent=2))
