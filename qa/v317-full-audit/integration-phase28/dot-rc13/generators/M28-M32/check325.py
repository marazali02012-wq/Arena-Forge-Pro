"""Report anchor compatibility on exact RC1.3; never writes the game."""
import hashlib, importlib.util, json, mmap, sys
from pathlib import Path
D=Path(__file__).parent
PIN='f1fa8c4006581d935d6a198e6a17c32cb737d44a9908788c74eae742a7f5c0f5'
def get(path):
 s=importlib.util.spec_from_file_location(path.stem,path)
 m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
x=get(D/'M28/m28-candidate.py')
y=get(D/'M32/m32_atom.py')
cases={'M28':x.pairs,'M32':[(y.BEFORE,b'return draw(f,p);}:'+y.ADD+b'n;}for(const k of ["steel_brace"')]}
def places(m,key):
 out=[]; p=-1
 while (p:=m.find(key,p+1))>=0:out.append(p)
 return out
def build(m,edits):
 v=memoryview(m); a=hashlib.sha256(); b=hashlib.sha256(); p=0
 try:
  for i,old,new in sorted(edits):
   assert p<=i and m[i:i+len(old)]==old
   a.update(v[p:i]); a.update(new); b.update(v[p:i]); b.update(old); p=i+len(old)
  a.update(v[p:]); b.update(v[p:])
 finally:v.release()
 assert b.hexdigest()==PIN
 return a.hexdigest()
with open(sys.argv[1],'rb') as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as m:
 assert len(m)==92547781 and hashlib.sha256(m).hexdigest()==PIN
 out={}; all_edits=[]
 for label,pairs in cases.items():
  rows=[]; edits=[]
  for old,new in pairs:
   src,dst=places(m,old),places(m,new); rows.append({'source_count':len(src),'candidate_count':len(dst),'offsets':src})
   if len(src)==1 and not dst:edits.append((src[0],old,new))
  ok=len(edits)==len(pairs)
  out[label]={'rows':rows,'candidate_sha256':build(m,edits) if ok else None, 'status':'anchors_only' if ok else 'manual_port_required'}
  if ok:all_edits+=edits
 out['source']=PIN
 if all(out[k]['status']=='anchors_only' for k in cases):out['joint_candidate_sha256']=build(m,all_edits)
 print(json.dumps(out,indent=2))
