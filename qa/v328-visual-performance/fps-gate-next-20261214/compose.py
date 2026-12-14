from pathlib import Path
import hashlib,sys,re,subprocess,os
sha=lambda b:hashlib.sha256(b).hexdigest()
BASE='ea96f350444d151001bd8f3606dee62deab8805b7bece0f1ffff01c456123fe4'
EDITS=[
(b'function drawFallenUnits(dt){\n',b'function af328StepFallen(dt,paint){\n'),
(b'  for(const f of fallenUnits){f.life-=dt;const ',b'  for(const f of fallenUnits){f.life-=dt;if(!paint)continue;const '),
(b'  fallenUnits=fallenUnits.filter(f=>f.life>0);\n}',b'  fallenUnits=fallenUnits.filter(f=>f.life>0);\n}\nfunction drawFallenUnits(dt){af328StepFallen(dt,true);}\nfunction af328AgeFallenOnly(dt){af328StepFallen(dt,false);}'),
(b'function af321PerfSample(ms){\n',b'let afV328PerfCapMode=null;\nfunction af321PerfSample(ms){\n'),
(b'  if(iv>0&&iv<250)af321IvEma=af321IvEma?af321IvEma+(iv-af321IvEma)*.05:iv;',b'  const capped=!!(LOW_POWER_DEVICE||af222W.cap);\n  // Intentional frame caps must not count as rendering overload. Clear mixed-rate samples.\n  if(afV328PerfCapMode!==capped){afV328PerfCapMode=capped;af321IvEma=0;af321PerfSlow=0;af321PerfEma=0;}\n  else if(iv>0&&iv<250)af321IvEma=af321IvEma?af321IvEma+(iv-af321IvEma)*.05:iv;'),
(b'  const budget=LOW_POWER_DEVICE?20:11,ivLimit=(LOW_POWER_DEVICE?1000/30:1000/60)*1.6;',b'  const budget=capped?20:11,ivLimit=(capped?1000/30:1000/60)*1.6;')]
def apply(raw,edits):
 for a,b in edits:
  assert raw.count(a)==1,a
  raw=raw.replace(a,b,1)
 return raw
if __name__=='__main__':
 raw=Path(sys.argv[1]).read_bytes();assert sha(raw)==BASE
 out=apply(raw,EDITS);assert apply(out,[(b,a) for a,b in reversed(EDITS)])==raw
 pat=rb'<script\b[^>]*>(.*?)</script\s*>';a,b=[list(re.finditer(pat,v,re.I|re.S)) for v in (raw,out)];assert len(a)==len(b)==116
 changed=[i for i,(x,y) in enumerate(zip(a,b)) if x[1]!=y[1]]
 for i in changed:subprocess.run(['node','--check'],input=b[i][1],check=True)
 with os.fdopen(os.open(sys.argv[2],os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600),'wb') as f:f.write(out)
 print(sha(out),len(out),changed,'reverse PASS')
