"""Report the exact 10-match run; partial evidence never counts as completed."""
from pathlib import Path
from statistics import median
import json,sys
root=Path(sys.argv[1] if len(sys.argv)>1 else 'session-800')
assert root.with_suffix('.exit').read_text().strip()=='0'
data=json.loads((root/'result.json').read_text())
assert data['sha256']=='12507864a9495000efebb4b96c3924af2e36dc51fd62e0639a4dafb5f13927fc'
assert len(data['rows'])==10 and not data['errors']
rows=data['rows'];assert [r['match'] for r in rows]==list(range(1,11))
pid=data['warm_home']['pids']['renderer']
def mb(b):return round(b/1048576,2)
def mib(kib):return round(kib/1024,2)
out=[]
for i,row in enumerate(rows):
    assert row['before']['cups']==row['after']['cups']
    if i: assert row['before']==rows[i-1]['after']
    assert row['result']['mode']=='tower'
    p=row['frames']
    assert p['n']>=100
    q=row['end']
    assert q['pids']['renderer']==pid and row['begin']['pids']['renderer']==pid
    replay=row.get('replay')
    if i<9:
        assert len(replay)==2 and replay[1]['called'] and replay[1]['pool']['bytes']==0
        before_replay=mb(replay[0]['pool']['bytes'])
    else: before_replay=None
    out.append(dict(match=i+1,result=row['result']['v'],floor_before=row['before']['floor'],floor_after=row['after']['floor'],
      render_rss_mib=mib(q['rss_kib']['renderer']),gpu_rss_mib=mib(q['rss_kib']['GPU']) if 'GPU' in q['rss_kib'] else None,
      js_heap_mib=mb(q['heap_bytes']),atlas_mib=mb(q['atlas']['bytes']),before_replay_atlas_mib=before_replay,
      after_replay_atlas_mib=0 if i<9 else None,frames=p,peak_units=row['peak_units']))
print(json.dumps({'sha256':data['sha256'],'width':data['width'],'same_renderer':True,'browser_only':True,'rows':out,
   'rss_delta_mib':round(out[-1]['render_rss_mib']-out[0]['render_rss_mib'],2),
   'heap_delta_mib':round(out[-1]['js_heap_mib']-out[0]['js_heap_mib'],2),
   'renderer_rss_after_final_gc_mib':mib(data['after_final_gc']['rss_kib']['renderer']),
   'long_gaps_over_250ms':sum(r['frames']['over_250ms'] for r in out),
   'per_match_p95_median_ms':median(r['frames']['p95_ms'] for r in out)},indent=2))
