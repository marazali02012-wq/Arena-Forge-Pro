#!/usr/bin/env python3
"""Compact Chromium memory-infra comparison; allocator paths are nested, never added together."""
import json,re,sys
from pathlib import Path
root=Path(sys.argv[1]); log=json.loads((root/'result.json').read_text())
dump_ids=json.loads((root/'dump-ids.json').read_text())
trace=[]
with (root/'memory.trace.json').open() as f:
 for line in f:
  if '"dumps":' not in line and '"name":"process_name"' not in line:continue
  try:trace.append(json.loads(line.strip().rstrip(',')))
  except json.JSONDecodeError:continue
assert trace
def norm(s):
 try:return int(str(s),16)
 except (ValueError,TypeError):return None
names={}
for event in trace:
 if event.get('name')=='process_name':names[event.get('pid')]=str(event.get('args',{}).get('name',''))
def attrs(a):
 q=a.get('attrs',{})
 def size(key):
  v=q.get(key,{})
  if v.get('units')!='bytes':return None
  digits=v.get('value')
  return norm(digits) if not isinstance(digits,int) else digits
 return {'effective_bytes':size('effective_size'),'size_bytes':size('size')}
# The exported trace encodes the four explicit dumps as 0..3, whereas
# the CDP response returns 1..4. Require a one-to-one time-ordered export.
def event_id(e):return norm(e.get('id') or e.get('id2',{}).get('global'))
dump_times={}
for e in trace:
 if not e.get('args',{}).get('dumps',{}).get('allocators'):continue
 n=event_id(e)
 dump_times[n]=min(dump_times.get(n,float('inf')),e['ts'])
trace_ids=sorted(dump_times,key=dump_times.get)
guids=[norm(g) for g in dump_ids.values()]
assert len(trace_ids)==len(guids) and (trace_ids==guids or [v+1 for v in trace_ids]==guids),(trace_ids,guids)
groups={}
for name,g in zip(dump_ids,trace_ids):
 grouped={}
 for e in trace:
  if not isinstance(e.get('args',{}).get('dumps'),dict):continue
  eid=e.get('id') or e.get('id2',{}).get('global')
  if norm(eid)!=g:continue
  old=grouped.setdefault(e.get('pid'),{})
  d=e['args']['dumps']
  old.update({k:attrs(a) for k,a in d.get('allocators',{}).items() if isinstance(a,dict)})
 groups[name]=grouped
 assert grouped, f'empty memory dump: {name}'
assert list(groups)==["before-pressure","after-pressure"]
def kind(pid):return names.get(pid,'unknown')
paths=sorted({(pid,path) for batch in groups.values() for pid,vals in batch.items() for path in vals})
first,last=list(groups)[0],list(groups)[1]
def total(a):
 if not a:return None
 return a.get('effective_bytes') if a.get('effective_bytes') is not None else a.get('size_bytes')
rows=[]
for pid,path in paths:
 a=total(groups[first].get(pid,{}).get(path));b=total(groups[last].get(pid,{}).get(path))
 if a is None or b is None or a==b:continue
 rows.append({'process':kind(pid),'allocator':re.sub(r'0x[0-9A-Fa-f]+','<id>',path),'before_mib':round(a/2**20,3),'after_mib':round(b/2**20,3),'delta_mib':round((b-a)/2**20,3)})
selected=[]
for pid,path in paths:
 if not re.search(r'render|gpu',kind(pid),re.I) or path not in ('cc','cc/image_memory','cc/image_memory/at_raster','cc/tile_memory','partition_alloc','malloc','shared_memory'):
  continue
 a=total(groups[first].get(pid,{}).get(path)); b=total(groups[last].get(pid,{}).get(path))
 if a is not None and b is not None:
  selected.append({'process':kind(pid),'allocator':path,'before_mib':round(a/2**20,3),'after_mib':round(b/2**20,3)})
rows.sort(key=lambda x:-abs(x['delta_mib']))
print(json.dumps({'candidate_sha256':log['sha256'],'dump_points':list(groups),'cdp_guids':guids,'trace_ids':trace_ids,'time_gaps_s':[round((dump_times[b]-dump_times[a])/1e6,3) for a,b in zip(trace_ids,trace_ids[1:])],'before_warm':first,'after_warm':last,'process_names':sorted(set(map(kind,[pid for pid,_ in paths]))),'top_renderer_or_gpu_changes':[r for r in rows if re.search('render|gpu',r['process'],re.I)][:50],'top_unfiltered_changes':rows[:25],'selected':selected},indent=2))
