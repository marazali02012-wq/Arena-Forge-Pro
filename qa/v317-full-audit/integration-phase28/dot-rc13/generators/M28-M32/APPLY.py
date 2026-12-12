"""Apply only the selected M28/M32 visual change to the exact final 325 HTML."""
import argparse, hashlib, importlib.util, mmap, os
from pathlib import Path
D=Path(__file__).parent
PIN="f1fa8c4006581d935d6a198e6a17c32cb737d44a9908788c74eae742a7f5c0f5"
OUT={"M28":"73f8e6949f48237146430fb905ff75ca68b7c5a44b297d16d6f446fbdb5f7b3f","M32":"e365bda2a9a79b13bea08b92afc0a441fcc75fe52f572e22ebacc37d528eb4d0","both":"1de35c88e40bb1a2c83d0afcc9a9edf09527f51452a78e1125fc582acd3eec84"}
def load(path):
 spec=importlib.util.spec_from_file_location(path.stem,path)
 m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
x=load(D/"M28/m28-candidate.py");y=load(D/"M32/m32_atom.py")
edits={"M28":x.pairs,"M32":[(y.BEFORE,b'return draw(f,p);}:'+y.ADD+b'n;}for(const k of ["steel_brace"')]}
a=argparse.ArgumentParser()
a.add_argument("source");a.add_argument("--only",choices=OUT,default="both");a.add_argument("--output",help="New file only; omit for dry verification");a.add_argument("--reverse",action="store_true")
a.add_argument("--roundtrip",action="store_true",help="Verify in private memory without writing HTML to disk")
args=a.parse_args()
before,after=(OUT[args.only],PIN) if args.reverse else (PIN,OUT[args.only])
groups=edits["M28"]+edits["M32"] if args.only=="both" else edits[args.only]
with open(args.source,"rb") as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as m:
 if hashlib.sha256(m).hexdigest()!=before:raise SystemExit("Source SHA mismatch; nothing written")
 hits=[]
 for old,new in groups:
  if args.reverse:old,new=new,old
  i=m.find(old)
  if i<0 or m.find(old,i+1)>=0:raise SystemExit("Missing or non-unique patch anchor")
  hits.append((i,old,new))
 def stream(out=None):
  h=hashlib.sha256(); prev=0
  with memoryview(m) as v:
   for i,old,new in sorted(hits):
    if i<prev:raise SystemExit("Overlapping edits")
    for part in (v[prev:i],new):
     h.update(part)
     if out:out.write(part)
    prev=i+len(old)
   h.update(v[prev:])
   if out:out.write(v[prev:])
  return h.hexdigest()
 if stream()!=after:raise SystemExit("Result SHA mismatch; nothing written")
 if args.roundtrip:
  fd=os.memfd_create("verify-roundtrip",os.MFD_CLOEXEC)
  with os.fdopen(fd,"w+b") as tmp:
   assert stream(tmp)==after
   tmp.flush()
   with mmap.mmap(tmp.fileno(),0,access=mmap.ACCESS_READ) as n:
    assert hashlib.sha256(n).hexdigest()==after
    undo=[]
    for _,old,new in hits:
     off=n.find(new)
     assert off>=0 and n.find(new,off+1)<0
     undo.append((off,new,old))
    h=hashlib.sha256(); k=0
    with memoryview(n) as nv:
     for pos,new,old in sorted(undo):
      assert k<=pos
      h.update(nv[k:pos]);h.update(old);k=pos+len(new)
     h.update(nv[k:])
    assert h.hexdigest()==before
 if args.output:
  with open(args.output,"xb") as out:
   if stream(out)!=after:raise SystemExit("Write verification failed")
  with open(args.output,"rb") as out:
   if hashlib.file_digest(out,"sha256").hexdigest()!=after:raise SystemExit("Disk verification failed")
 print(after)
