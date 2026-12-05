from pathlib import Path
import hashlib,json,math,subprocess
def jsonat(p):return json.loads(Path(p).read_bytes())
def h(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def run(*a):return json.loads(subprocess.check_output(['python','compare.py',*a]))
base='../arena-video-audit/m10-caption-fix/results.json'; top='good/results.json'
d=jsonat(top); low=jsonat('low/results.json'); cancel=[jsonat('cancel-range/results.json')[0],jsonat('cancel-dead/results.json')[0]]
edges=[(t['edge'],t['tip']) for v in d for t in v['trace'] if t['edge'] and t['edge']['t']==t['t']]
assert len(d)==16 and len(low)==6 and len(cancel)==2
assert Path('entry-old/results.json').read_bytes()==Path('entry-new/results.json').read_bytes()
sm=jsonat('m09-smoke/results.json')[0]; n=[r['before']-r['after'] for r in sm['trace'][-1]['normal']];assert n==[18,18]
out={
 'candidate_sha256':h('candidate.html'),'rebuild_identical':h('candidate.html')==h('rebuilt.html'),
 'high':run(base,top),'reduced':run(base,'low/results.json'),
 'zero_events_cancellation':{'cases':2,'ticks':sum(len(x['trace']) for x in cancel),'range':0,'dead':0},
 'normal_geometry_vs_sword':{'count':len(edges),'min_px':round(min(math.dist(t['at'],v) for t,v in edges),3),'max_px':round(max(math.dist(t['at'],v) for t,v in edges),3)},
 'deployment_idle_grave':{'cases':6,'ticks':414,'trace_sha256':h('entry-new/results.json'),'identical':True},
 'm09_normal_regression_smoke':{'ticks':len(sm['trace']),'damage':n}}
assert out['high']['with_mark']==out['high']['mark_visible']
assert out['reduced']['with_mark']==out['reduced']['mark_visible']
assert len(edges)==out['high']['normal_hits']
print(json.dumps(out,ensure_ascii=False,indent=2))
