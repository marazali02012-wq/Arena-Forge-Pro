from pathlib import Path
import json,sys,hashlib,math

candidate,archive,stage,ab0,ab1,boss=map(Path,sys.argv[1:7])
def js(p):return json.loads(p.read_bytes())
def sha(b):return hashlib.sha256(b).hexdigest()
s=candidate.read_bytes()
h=sha(s)
assert h=='3e2aed20a61e7880b29fc126fbcddd3564f0d23cc95be18b99d441dfc7fb749c'
m=json.JSONDecoder().raw_decode(s.split(b'const afBulkRig=',1)[1][:230000].decode('ascii',errors='ignore'))[0]
a=m['af37_tas_devi']; k=js(archive)
assert a['m']==26 and a['model']=='arms' and a['special']['keys']==k['slam']
assert len(a['normal'])==len(k['normal'])==len(k['slam'])==27
assert all(t[1:]==u[1:] and math.isclose(t[0],-1+u[0]/13,abs_tol=1e-9) for t,u in zip(a['normal'],k['normal']))
assert a['special']['cuts']==[0,10,15,26]
assert s.count(b"if(K.name==='af37_tas_devi'||K.name==='af37_agir_zirhli')")==1
assert s.count(b'if(u.isBoss||u._af205Boss||u._afp263Boss)afG14BossShadowFrame.set(u,afG14BossShadowTick);')==1
old=js(stage)
assert old['card']=='af37_tas_devi' and len(old['runs'])==48
for r in old['runs']:
    steps=r['steps'];c=r['scenario']
    assert all(not q['err'] and q['portal']==[39819,39819] for q in steps)
    if c=='normal':assert steps[19]['hp']==[3000,2961]
    if c=='special':assert steps[56]['hp']==[150,120]
    if c=='grave':assert len([q for q in steps if q['stones']])==68
    assert all(f['dv']==0 for q in steps for f in q['frames'])
prior, alt=js(ab0),js(ab1)
assert prior['sha']==old['sha'] and len(prior['runs'])==len(alt['runs'])==8
impact=[]
for x,y in zip(prior['runs'],alt['runs']):
    assert x['key']==y['key']
    a0=x['steps']; a1=y['steps']
    # Recheck the archived comparison, not a fresh runtime run.
    assert [{k:v for k,v in q.items() if k!='frames'} for q in a0]==[{k:v for k,v in q.items() if k!='frames'} for q in a1],x['key']
    idx=[i for i in range(1,len(a0)) if a0[i]['hp']!=a0[i-1]['hp']]
    if x['scenario']=='cut':
        assert not idx
        continue
    assert idx==[56]
    def gap(rows,i):
        f=rows[i]['frames'][-1];return f['groundY']-f['points'][1]['h'][1]
    impact.append({'case':x['key'],'hp_step':56,'stock_wrist_y_to_lane_css':round(gap(a0,56),3),'alt_wrist_y_to_lane_css':round(gap(a1,56),3)})
g=js(boss); assert len(g['rows'])==2 and not g['errors']
assert all(r['start']['key']=='boss.ancient_giant' for r in g['rows'])
print(json.dumps({'current_sha':h,'archive_sha':sha(archive.read_bytes()),'current_archive_mapping':'A15=M26 (not M18), 27+27 source keys; stock phase 0/10/15/26','stock_visual_sha':old['sha'],'reused_stock_cases':len(old['runs']),'reused_stock_ticks':sum(len(r['steps']) for r in old['runs']),'special_stock_sha':prior['sha'],'special_test_alt_sha':alt['sha'],'old_retime_mechanics_same_ticks':sum(len(r['steps']) for r in prior['runs']),'old_special_wrist_proxies':impact,'g14_boss_only_sha':g['sha'],'fresh_gameplay':False},ensure_ascii=False,indent=2))
