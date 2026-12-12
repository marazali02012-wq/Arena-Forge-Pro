"""Derive a narrow A03 visibility/readability gate from test-only observations."""
import json
from pathlib import Path
import sys
p=Path(sys.argv[1]); result=json.loads((p/'result.json').read_text())
for w,run in result['runs'].items():
 t=json.loads((p/f'{w}-trace.json').read_text()); g=[]
 for uid in {e['uid'] for e in run['status']['events']}:
  eyes=[(f,a) for f in t['frames'] for a in f['actors'] if a['uid']==uid]
  tunnel=[(f,a) for f,a in eyes if a['tunnel']]
  phases=[]
  for f,a in tunnel:
   if not phases or f['t']-phases[-1][-1][0]['t']>.2:phases.append([])
   phases[-1].append((f,a))
  for cast in phases:
   fields={'uid':uid,'lane':cast[0][1]['lane'],'t_start':cast[0][0]['t'],'t_end':cast[-1][0]['t'],
       'tunnel_frames':len(cast),'drawable_ground_frames':0,'body_leaks':0,'readable_label_frames':0,
       'owner_matched_labels':0,'pinned_label_frames':0,'offsets':[]}
   for f,a in cast:
    fields['drawable_ground_frames']+=int(any(not v['entry'] and v['lane']==a['lane'] and abs(v['x']-a['x'])<.0002 for v in f['ground']))
    fields['body_leaks']+=int(any(v['uid']==uid for v in f['bodies']))
    ls=[l for l in f['labels'] if l['alpha']>.05 and l['uid']==uid]
    fields['readable_label_frames']+=int(bool(ls))
    for l in ls:
     fields['owner_matched_labels']+=1;fields['pinned_label_frames']+=bool(l['pin'])
     fields['offsets'].append(round(l['x']-a['px'],2))
   fields['launch_or_exit_hit']=next((hit for hit in t['hits'] if hit['uid']==uid and cast[-1][0]['t']<=hit['t']<=cast[-1][0]['t']+.25),None)
   g.append(fields)
 run['metrics']={'casts':g,'taken_pictures':run['pictures'],'observed_js_error_count':len(run['errors']),
  'hit_receipts':t['hits'],'observed_render_signals':len(t['frames'])}
s=json.dumps(result,indent=2,ensure_ascii=False)
(p/'metrics.json').write_text(s+'\n')
for w,r in result['runs'].items():
 print(w,r['status'],json.dumps(r['metrics'],ensure_ascii=False,separators=(',',':'))[:5000])
