#!/usr/bin/env python3
"""Summarize local Chromium draw-gap markers. Timed overlap is not causal proof."""
import argparse
import json
import math
from pathlib import Path

PREFIX='v328gap|'
def union(intervals):
    left=right=None
    total=0.0
    for a,b in sorted(intervals):
        if left is None: left,right=a,b
        elif a>right: total+=right-left;left,right=a,b
        else: right=max(right,b)
    return total+(right-left if left is not None else 0.0)

def analyze(trace):
    if trace.get('dataLossOccurred'):
        raise ValueError('trace data loss: attribution not safe')
    events=trace['traceEvents']
    markers=[e for e in events if 'blink.user_timing' in (e.get('cat') or '').split(',') and (e.get('name') or '').startswith(PREFIX)]
    if not markers:
        raise ValueError('no V328 gap marker')
    spans=[e for e in events if e.get('ph')=='X' and isinstance(e.get('ts'),(int,float)) and isinstance(e.get('dur'),(int,float)) and math.isfinite(e['ts']) and math.isfinite(e['dur']) and e['dur']>0]
    rows=[]
    for m in markers:
        fields=m['name'].split('|')[1:]
        frame,prior,raf,draw,entry,stamp=map(float,fields)
        if not all(math.isfinite(n) for n in [frame,prior,raf,draw,entry,stamp,m['ts']]) or frame<0 or frame!=int(frame) or not (prior<=draw<=entry<=stamp and prior<raf<=entry+.1):
            raise ValueError('invalid gap marker ordering')
        lo=m['ts']+(draw-stamp)*1000
        hi=m['ts']+(entry-stamp)*1000
        threads={}
        for e in spans:
            a,b=max(lo,e['ts']),min(hi,e['ts']+e['dur'])
            if a>=b: continue
            key=e.get('pid'),e.get('tid')
            x=threads.setdefault(key,{'segments':[],'event_names':set()})
            x['segments'].append((a,b))
            x['event_names'].add(e['name'])
        def order(k):
            return (0 if k==(m.get('pid'),m.get('tid')) else 1 if k[0]==m.get('pid') else 2,str(k))
        arr=[]
        for k in sorted(threads,key=order):
            x=threads[k]
            arr.append({'pid':k[0],'tid':k[1],'role':['renderer-main','renderer-other','other-process'][order(k)[0]],'union_ms':union(x['segments'])/1000,'event_names':sorted(x['event_names'])})
        rows.append({'frame':int(frame),'raf_ms':raf-prior,'between_draw_and_callback_ms':entry-draw,
                     'status':'timed-overlap-only' if arr else 'no-timed-event','threads':arr})
    return rows

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('trace',type=Path)
    p.add_argument('--data-loss',action='store_true',help='Use when CDP Tracing.tracingComplete reports dataLossOccurred; refuses classification')
    a=p.parse_args()
    with a.trace.open() as stream:
        data=json.load(stream)
    if a.data_loss:data['dataLossOccurred']=True
    print(json.dumps(analyze(data),indent=2))
