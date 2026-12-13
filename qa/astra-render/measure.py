"""Report horizontal planted ankle error in CSS pixels vs. latest skinned rig pose."""
import json,sys,statistics as st
from pathlib import Path

def report(path):
    frames=json.loads((Path(path)/'walk.json').read_text())['rows']
    counts=[]
    drift=[]
    missing=0
    for series in zip(*(f['units'] for f in frames)):
        stamps=set()
        for t,team,x,phase,q in series:
            if not q:
                missing+=1
                continue
            stamps.add(q['stamp'])
            if q['plant']:
                drift.append(abs(q['err']))
        counts.append(len(stamps))
    return dict(samples=len(drift),mean=round(st.mean(drift),3),max=round(max(drift),3),
                poses=counts,missing=missing,peak=max(f['baked'] for f in frames))

if __name__=='__main__':
    for path in sys.argv[1:]:
        print(path,report(path))
