"""Compose pinned private candidates using bounded memory; no game assets in Git."""
from pathlib import Path
from hashlib import sha256
from contextlib import ExitStack
import json,sys,os,mmap
PINS=['c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743','8036a0c7c9f9fabe3750e0ff748a7996f376fd664e5b23746b80383378f366e8','3ad5861a7b4ebf03cae06de81c18f81a076bb3b759dc24cdc79a5204936088b1','72b61db25cec509d4e66b3485d1d3805e42231d78be6b5f91f6c3f755f2cf101','87a80dd5c6e7bafa2a40201f3eb06778711d3eb4e54c02bd64ba2d6f740080bd']
def chunks(v,edits=()):
 at=0
 spans=[]
 for old,new in edits:
  i=v.find(old);assert i>=0 and v.find(old,i+1)<0,old[:80]
  spans.append((i,i+len(old),new))
 for i,j,new in sorted(spans):
  assert i>=at,'overlapping edits'
  for k in range(at,i,1<<20):yield v[k:min(i,k+(1<<20))]
  yield new;at=j
 for k in range(at,len(v),1<<20):yield v[k:min(len(v),k+(1<<20))]
def digest(seq):
 h=sha256()
 for b in seq:h.update(b)
 return h.hexdigest()
def rig(v,k):
 m=b'Object.assign(AF321_RIGS,';i=v.find(m)+len(m);j=v.find(b');',i)
 return json.dumps(json.loads(v[i:j])[k],separators=(',',':')).encode()
def art(v,k):
 m=('"unit.atlas.'+k+'":"').encode();i=v.find(m)+len(m);j=v.find(b'"',i);return v[i:j]
def section(v,a,b):
 i=v.find(a);j=v.find(b,i+len(a));return v[i:j]
def reverse(edits):return [(b,a) for a,b in edits]
assert len(sys.argv)==7,'R4 BASE M02 M14 M12 OUTPUT'
with ExitStack() as stack:
 views=[stack.enter_context(mmap.mmap(stack.enter_context(open(p,'rb')).fileno(),0,access=mmap.ACCESS_READ)) for p in sys.argv[1:6]]
 assert [digest(chunks(v)) for v in views]==PINS
 r4,base,m02,m14,m12=views
 ids=['af37_agir_zirhli','af37_samuray','af37_dovus_ustasi_ii']
 re=[(rig(r4,k),rig(v,k)) for k,v in zip(ids,[m02,m14,m12])]
 ae=(art(r4,ids[2]),art(m12,ids[2]));assert ae[0]!=ae[1]
 pre=b'  solve(K,P,st.M);\n';ret=b'  return st.M;';anchor=pre+ret
 b02=section(m02,pre+b'  // M02:',ret);b14=section(m14,pre+b'  // M14:',ret)
 assert digest(chunks(m02,reverse([re[0],(anchor,b02+ret)])))==PINS[0]
 assert digest(chunks(m14,reverse([re[1],(anchor,b14+ret)])))==PINS[0]
 angle=b'    // M18 uses the painted blade in R.w, not a separate K.items quad.'
 a12=section(m12,b'    // M12 pilot:',angle)+angle
 thrust=(b'  P.wt[W_]=thr*Hs;',b'  P.wt[W_]=R.afM12GripTrial?0:thr*Hs;')
 assert digest(chunks(m12,reverse([re[2],ae,(angle,a12),thrust])))==PINS[0]
 # Mutually exclusive flags share the return hook; preserve both exact bodies.
 edits=re+[ae,(anchor,b02+b14[len(pre):]+ret),(angle,a12),thrust]
 expected=digest(chunks(base,edits));fd=os.open(sys.argv[6],os.O_CREAT|os.O_EXCL|os.O_WRONLY,0o600)
 with os.fdopen(fd,'wb') as f:
  for b in chunks(base,edits):f.write(b)
 v=stack.enter_context(mmap.mmap(stack.enter_context(open(sys.argv[6],'rb')).fileno(),0,access=mmap.ACCESS_READ))
 assert digest(chunks(v))==expected and digest(chunks(v,reverse(edits)))==PINS[1]
 print(json.dumps({'base':PINS[1],'candidate':expected,'bytes':len(v),'added':ids,'exact_reverse':True,'dot_master_included':False}))
