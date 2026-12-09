from pathlib import Path
import json,sys
manifest=json.loads(Path(sys.argv[1]).read_text())
root=Path(sys.argv[2])
rows=manifest['actors']
ids={x['id']:x['m'] for x in rows}
assert sorted(ids.values())==list(range(1,60)) and len(ids)==59
A,B,C,D,E=[json.loads((root/n/'checks.json').read_text()) for n in ['1','2','3','4','bow']]
sha='062050b4000508e7c4c70ec2810befee77bd2f858d78136fafa43d203092700a'
assert A['sha']==B['sha']==C['sha']==D['sha']==E['sha256']==sha
results=[]
for k,(a,b,c,d,e) in enumerate(zip(A['runs'],B['runs'],C['runs'],D['runs'],E['cases'],strict=True)):
 w=(740,800)[k];assert a['w']==b['w']==c['w']==d['w']==e['width']==w
 assert all(not x['errors'] for x in (a,b,c,d)) and not d['fx_errors']
 assert set(a['visual'])==set(b['visual'])==set(ids)
 out={}
 for name,batch in [('movement',a),('pose',b)]:
  for id,frames in batch['visual'].items():
   paints=[mode for mode,r in frames.items() if r['paint']]
   if not paints:continue
   assert id not in out and not set(paints).intersection({'idle','stunned'})
   out[id]={'kind':name,'phases':paints}
 for id,frames in c['real'].items():
  good=[f for f in frames if f['paint']]
  assert id not in out and len(good)>0
  out[id]={'kind':'equipment','painted_engine_steps':len(good)}
 for id,frames in d['real'].items():
  good=[f for f in frames if f['paint']]
  assert id not in out and len(good)>0
  out[id]={'kind':'ability_effect','painted_engine_steps':len(good)}
 id='af37_orman_okcu'; archer=e['frames']
 good=[f for f in archer if f['grip'] and f['draw']]
 assert id not in out and len(good)>=9 and any(f['resolved'] for f in archer)
 out[id]={'kind':'archer','painted_engine_steps':len(good)}
 missing=set(ids)-set(out);extra=set(out)-set(ids)
 assert not missing and not extra,(w,missing,extra)
 expected={'movement':40,'pose':7,'archer':1,'equipment':2,'ability_effect':9}
 counts={n:sum(f['kind']==n for f in out.values()) for n in expected}
 assert counts==expected,(counts,expected)
 results.append(dict(width=w,team=a['team'],counts=counts,cards=[{'m':ids[i],'id':i,**out[i]} for i in sorted(ids,key=ids.get)]))
(root/'SONUC.json').write_text(json.dumps(dict(sha256=sha,coverage_each_size=59,runs=results), ensure_ascii=False,indent=2)+'\n')
