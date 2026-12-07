from pathlib import Path
import json,sys,statistics
p=Path(sys.argv[1])
d=json.loads((p/'perf-outline-cache.json').read_text());r=d['rounds']
assert len(r)==4 and [x['version'] for x in r]==[0,1,1,0]
assert d['sha']==['d4f3db35f3f2214f6e640c58426fa7650805f0f2213cdb60f2f8405338cf0f02','080766af18f6946d2aa83358166610a353776f6d0f97cfd69b9f4d3eb6b2c27d']
assert all(x['playing'] and not x['paused'] and x['hits']>0 and x['peakUnits']>=24 and not (x['errors'] or x['drawErrors']) and x['presented']['n']>=35 for x in r)
probes=[x['outline'] for x in r if x['version']==1]
assert all(x['hits']>100 and 0<x['misses']<=x['hits']/2 and 0<x['peak']<=x['limit']==4194304 for x in probes)
b,n=[[x['presented']['p95'] for x in r if x['version']==i] for i in (0,1)]
improvement=1-statistics.mean(n)/statistics.mean(b)
print(json.dumps({'baseline_ms':b,'candidate_ms':n,'relative_mean_pair_gain':round(improvement,4),'clear_gain':max(n)<min(b) and improvement>=.12,'sustained_30_draw_p95':max(n)<=33.4,'nominal_peak_bytes':max(x['peak'] for x in probes),'note':'Cloud Chromium positive heuristic, not physical Android FPS.'},indent=2))
