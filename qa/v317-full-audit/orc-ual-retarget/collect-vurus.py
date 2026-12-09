from pathlib import Path
from hashlib import sha256
import json,sys
root=Path(__file__).resolve().parent
old=Path(sys.argv[1])
out=[]
for model in ('orc','guard-visible'):
 for lane in range(3):
  for team in ('ally','enemy'):
   prior=(lane,team)==(1,'ally')
   d=old/f'{model}-attack' if prior else root/f'{model}-{lane}-{team}'
   for w in (740,800):
    p=d/'qa/arena'/team/f'trace-{w}.json'
    rec={'model':model,'lane':lane+1,'team':team,'width':w,'reused_center':prior}
    if p.exists():
     tr=json.loads(p.read_text());a,z=tr['before'],tr['after']
     hit=[dict(frame=i,damage=x['e'][1]-y['e'][1],pose=y['pose'][:2] if y['pose'] else None) for i,(x,y) in enumerate(zip(z,z[1:]),1) if x['e'] and y['e'] and x['e'][1]>y['e'][1]]
     rec.update(hit=hit, same=all(x['a']==y['a'] and x['e']==y['e'] for x,y in zip(a,z)), fx=z[-1]['fx'], faces=sorted({q['pose'][5] for q in z if q['pose']}), trace_sha256=sha256(p.read_bytes()).hexdigest())
     rec['pass']=len(a)==len(z)==238 and bool(hit) and len(hit)==rec['fx'] and all(q['pose'] and q['pose'][0]=='strike' and 4<=q['pose'][1]<=5 for q in hit) and rec['same'] and rec['faces']==[1 if team=='ally' else -1] and all(q['err']==[0,0] for q in a+z)
    else:rec['pass']=False
    out.append(rec)
data={'source_sha256':'591a4bb8d0caa207abd48b1bb4871dca928bd3b1e6a84d6ac919286e48b94b7b','renderer':'controlled Chromium canvas 2D, not physical device','passed':sum(r['pass'] for r in out),'total':len(out),'tests':out}
(root/'SONUC.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
print(data['passed'],data['total'])
