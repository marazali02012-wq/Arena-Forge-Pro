#!/usr/bin/env python3
"""Align main-thread events and Long Tasks using the *same* browser User Timing mark."""
import json,sys
from collections import defaultdict,Counter
from pathlib import Path
p=Path(sys.argv[1]);w=int(sys.argv[2]);q=json.loads((p/f'{w}.json').read_text())
events=json.loads((p/f'{w}.trace.json').read_text())['traceEvents']
marks=[m for m in events if m.get('name')=='afp-qa-clock-anchor' and 'blink.user_timing' in m.get('cat','') and 'ts' in m]
assert marks, 'no alignment clock mark'
mark=marks[0];clock=mark['ts']-q['anchor']*1000
thread=mark['pid'],mark['tid']
main=[e for e in events if (e.get('pid'),e.get('tid'))==thread and e.get('ph')=='X' and e.get('dur',0)>0]
main.sort(key=lambda e:e['ts'])
assert main
rows=[];total=defaultdict(Counter)
early=q['steadyStart'];late=early+20000
observed=[(t,l,'observer') for t,l in q['long'] if early<=t and t+l<=late]
draws=[t for t in q['draw'] if early<=t<=late]
gaps=[(a,b-a,'draw-gap') for a,b in zip(draws,draws[1:]) if b-a>50]
for start,duration,typ in observed+gaps:
 lo=clock+start*1000;hi=lo+duration*1000
 found=[e for e in main if e['ts']<hi and e['ts']+e['dur']>lo]
 runners=[e for e in found if e['name']=='RunTask']
 segments=[];names=Counter()
 for e in found:
  if e['name']=='RunTask':continue
  a=max(lo,e['ts']);b=min(hi,e['ts']+e['dur'])
  segments.append((a,b,e))
 points=sorted({lo,hi,*[p for a,b,_ in segments for p in (a,b)]})
 for a,b in zip(points,points[1:]):
  cur=min((e for s,t,e in segments if s<=a and b<=t),key=lambda e:e['dur'],default=None)
  if cur is None:k='unattributed'
  else:
   k=cur['name']
   if k=='FunctionCall':
    d=cur.get('args',{}).get('data',{});k+=':'+str(d.get('functionName') or d.get('lineNumber') or '?')
  names[k]+=(b-a)/1000
 total[typ].update(names)
 rows.append({'click_ms':round(start-q['click'],1),'duration_ms':round(duration,3),'kind':typ,'run_tasks':len(runners),'exclusive_ms':{k:round(v,2) for k,v in names.most_common(9)}})
print(json.dumps({'width':w,'clock_mark':mark.get('ph'),'observer_long_tasks':len(observed),'draw_gaps':len(gaps),'top_exclusive_ms':{kind:{k:round(v,2) for k,v in group.most_common(22)} for kind,group in total.items()},'long_tasks':sorted(rows,key=lambda r:-r['duration_ms'])[:12],'max_draw_gap_ms':round(max((b-a for a,b in zip(draws,draws[1:])),default=0),3),'draws':len(draws),'tepe':q['peak_units']},indent=2))
