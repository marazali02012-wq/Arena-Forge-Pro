from pathlib import Path
import json,sys
before,after=map(Path,sys.argv[1:3])
a=json.loads((before/'trace.json').read_text()); b=json.loads((after/'trace.json').read_text())
assert a['rows'].keys()==b['rows'].keys()
out={'stock':a['sha'],'candidate':b['sha'],'cases':len(a['rows']),'ticks':0,'stockGhostCasts':0,'stockGhostPulls':0,'candidateGhostCasts':0,'candidateGhostPulls':0,'detail':[]}
labels=('stockGhostCasts','stockGhostPulls','candidateGhostCasts','candidateGhostPulls')
for k,ra in a['rows'].items():
 rb=b['rows'][k]; case=k.split('-')[-1]
 assert len(ra)==len(rb)
 dl={'case':k,**dict.fromkeys(labels,0)}
 for x,y in zip(ra,rb):
  rx=x.pop('marks');ry=y.pop('marks');assert x==y,(k,x,y)
  if case=='cut' and x['hookCut']:
   for prefix,rows in (('stock',rx),('candidate',ry)):
    dl[prefix+'GhostCasts']+=sum(m['kind']=='cast' for m in rows)
    dl[prefix+'GhostPulls']+=sum(m['kind']=='pull' for m in rows)
  else:assert rx==ry,(k,x['t'],rx,ry)
  out['ticks']+=1
 for f in labels:out[f]+=dl[f]
 out['detail'].append(dl)
assert [out[k] for k in ('cases','ticks',*labels)]==[36,3024,108,12,0,0],out
print(json.dumps(out,indent=2))
