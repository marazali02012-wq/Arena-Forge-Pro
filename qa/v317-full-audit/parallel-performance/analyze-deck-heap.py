#!/usr/bin/env python3
"""Summarize marked deck object retainers locally. Never upload raw snapshots."""
from array import array
from collections import deque
from pathlib import Path
import json,sys
p=Path(sys.argv[1]);h=json.loads(p.read_bytes());m=h['snapshot']['meta']
n,ed,st=h['nodes'],h['edges'],h['strings']
nf,ef=len(m['node_fields']),len(m['edge_fields'])
nt,et=m['node_types'][0],m['edge_types'][0]
N=len(n)//nf;E=len(ed)//ef
heads=array('i',[-1])*N
nxt=array('i',[-1])*E
owners=array('i',[-1])*E
marks=[]; starts=[]
e=0
for i in range(N):
 starts.append(e)
 for _ in range(n[nf*i+4]):
  j=ed[e*ef+2]//nf;typ=et[ed[e*ef]];key=ed[e*ef+1]
  if typ=='property' and st[key]=='__qaRetentionID':
   marks.append((j,i))
  if typ!='weak':
   nxt[e]=heads[j];heads[j]=e;owners[e]=i
  e+=1
assert e==E
def text(j):
 v=st[n[j*nf+1]]
 if nt[n[j*nf]]!='concatenated string':return v
 ret=''
 for e in range(starts[j],starts[j]+n[j*nf+4]):
  key=st[ed[e*ef+1]]
  if key in ('first','second'):ret+=text(ed[e*ef+2]//nf)
 return ret
marks=[(text(j),i) for j,i in marks if text(j).startswith('qaRetainerDeckMenu__')]
def label(i):
 return f"{nt[n[nf*i]]} {st[n[nf*i+1]][:220]}"
def edge(e):
 typ=et[ed[e*ef]];raw=ed[e*ef+1]
 return typ+':'+(str(raw) if typ in ('element','hidden') else st[raw])
def paths(src):
 pending=deque([(src,[])]);seen={src};result=[];buckets=set()
 while pending and len(result)<14 and len(seen)<180000:
  j,path=pending.popleft();e=heads[j]
  while e!=-1:
   i=owners[e];what=label(i);link=edge(e);e=nxt[e]
   # Cache layouts/shapes are not contextual retainers. Keep native roots and JS contexts.
   if i in seen or link in ('internal:map','internal:descriptors','internal:prototype') or len(path)>12:continue
   seen.add(i)
   b=path+[(link,what)]
   if (what.startswith('synthetic ') or ('Window' in what and ('context:' in link or 'property:' in link))):
    bucket=what+'|'+(' '.join(x[0] for x in b[-4:]))
    if bucket not in buckets:buckets.add(bucket);result.append(b)
   else:pending.append((i,b))
 return {'retainers':result,'seen':len(seen)}
rows=[{'marker':tag,'type':label(i),'detachedness':n[nf*i+5] if 'detachedness' in m['node_fields'] else None,**paths(i)} for tag,i in marks]
print(json.dumps({'nodes':N,'edges':E,'marked':rows},indent=2))
