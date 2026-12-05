from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess,json,hashlib,sys
def read(path):return json.loads(Path(path).read_bytes())
def h(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()
old=read('before/results.json'); new=read('final/results.json'); alt=read('diag-before/results.json'); confirm=read('diag-after/results.json')
assert [len(x) for x in (old,new,alt,confirm)]==[16,16,4,4]
k='740-enemy-0-swap'
pick=lambda a:next(q for q in a if q['label']==k)
a,b,c,d=map(pick,(old,new,alt,confirm))
# In the ranged fixture, the original itself has a late 2 HP variant.
# Repeat on both versions and require the exact direct-hit/DoT timeline instead of ignoring it.
assert (a['trace'][-1]['hp'], b['trace'][-1]['hp'], c['trace'][-1]['hp'],d['trace'][-1]['hp'])==(19,21,21,21)
assert c['trace'][-1]['damageEdges']==d['trace'][-1]['damageEdges']
for i,(x,y) in enumerate(zip(a['trace'],c['trace'])):
 assert x['hp']==y['hp'] or i==68

with TemporaryDirectory() as td:
 p=Path(td)/'old.json';p.write_text(json.dumps(old))
 def cmp(n):return json.loads(subprocess.check_output([sys.executable,'compare.py',str(p),n,'--record-ranged-late']))
 high=cmp('final/results.json');low=cmp('low/results.json')
clean=json.loads(subprocess.check_output([sys.executable,'compare.py','clean-before/results.json','clean-after/results.json']))
assert clean['cases']==8 and clean['normal']==32 and len(high['late_hp_differences'])==4
assert high['title_after']==high['badge_after']==0
assert high['normal']==high['prism_normal']==32 and high['special']==high['prism_special']==8
assert high['reduced_incoming']==8 and low['reduced_incoming']==6
ent=read('entry-new/results.json');assert len(ent)==6 and Path('entry-new/results.json').read_bytes()==Path('entry-old/results.json').read_bytes()
cancel=read('cancel/results.json');assert len(cancel)==1 and not any(x['hits'] or x['seals'] for x in cancel[0]['trace'])
out={'candidate':h('final.html'),'rebuild_byte_equal':h('final.html')==h('rebuilt.html'),'high':high,'low':low,'clean_ranged_present_not_fired':clean,
 'dead_target_no_counter':{'cases':1,'ticks':len(cancel[0]['trace'])},
 'entry_grave_identical':{'cases':6,'ticks':414,'trace_sha256':h('entry-new/results.json')},
 'ranged_final_hp_recheck':{'case':k,'original_first':19,'original_repeat':21,'candidate_first':21,'candidate_repeat':21,'same_dot_timeline_on_recheck':d['trace'][-1]['damageEdges']}}
assert out['rebuild_byte_equal']
print(json.dumps(out,ensure_ascii=False,indent=2))
