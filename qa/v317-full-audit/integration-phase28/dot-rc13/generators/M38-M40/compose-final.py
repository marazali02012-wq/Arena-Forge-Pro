"""Compose only the verified M38/M39/M40 visual hunks of the pinned 325F HTML."""
import argparse, hashlib, json, mmap, os, re, runpy, subprocess
from pathlib import Path
D=Path(__file__).resolve().parent
BASE='f1fa8c4006581d935d6a198e6a17c32cb737d44a9908788c74eae742a7f5c0f5'
def inputs():
 return [(label,runpy.run_path(str(D/(label+'.py')))['HUNKS']) for label in ('m38','m39','m40')]
def find(m,pairs):
 rows=[]
 for group,p in pairs:
  for a,b in p:
   i=m.find(a)
   assert i>=0 and m.find(a,i+1)<0 and m.find(b)<0, group
   rows.append((i,a,b,group))
 rows.sort()
 assert all(x[0]+len(x[1])<=y[0] for x,y in zip(rows,rows[1:]))
 return rows
def stream(m,rows,out=None):
 h=hashlib.sha256();k=0
 with memoryview(m) as v:
  for i,a,b,_ in rows:
   assert i>=k and m[i:i+len(a)]==a
   for part in (v[k:i],b):
    h.update(part)
    if out is not None: out.write(part)
   k=i+len(a)
  h.update(v[k:])
  if out is not None: out.write(v[k:])
 return h.hexdigest()
def syntax_ranges(n,offs):
 spans=set()
 opens=list(re.finditer(rb"(?im)^[ \t]*<script(?:[ \t]+[^<>\r\n]{0,400})?>",n))
 assert len(opens)>1
 for at in offs:
  entry=next((m for m in reversed(opens) if m.end()<=at),None)
  assert entry is not None
  closing=re.compile(rb"(?i)</script[ \t]*>").search(n,entry.end())
  assert closing is not None and closing.start()>at
  spans.add((entry.end(),closing.start()))
 for left,right in sorted(spans):
  assert right-left<50000000,(left,right,right-left)
  p=subprocess.run(['node','--check'],input=n[left:right],capture_output=True)
  if p.returncode:raise RuntimeError('Touched script failed syntax check: '+p.stderr.decode(errors='replace')[:220])
 return [r-l for l,r in sorted(spans)]
p=argparse.ArgumentParser()
p.add_argument('source');p.add_argument('--output',help='Optional new file; no overwrite; not a release promotion')
a=p.parse_args()
P=inputs()
with open(a.source,'rb') as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as m:
 assert len(m)==92547781 and hashlib.sha256(m).hexdigest()==BASE
 rows=find(m,P)
 assert len(rows)==9
 with os.fdopen(os.memfd_create('325F-visual-integration',os.MFD_CLOEXEC),'w+b') as corrected:
  h=stream(m,rows,corrected);corrected.flush()
  with mmap.mmap(corrected.fileno(),0,access=mmap.ACCESS_READ) as n:
   assert hashlib.sha256(n).hexdigest()==h
   rev=[]; shift=0
   for old_at,old,new,group in rows:
    off=old_at+shift
    assert n[off:off+len(new)]==new and n.find(new)==off and n.find(new,off+1)<0
    rev.append((off,new,old,group)); shift+=len(new)-len(old)
   assert stream(n,rev)==BASE
   spans=syntax_ranges(n,[x[0] for x in rev])
   if a.output:
    with open(a.output,'xb') as out:
     for off in range(0,len(n),1024*1024):out.write(n[off:off+1024*1024])
    with open(a.output,'rb') as out: assert hashlib.file_digest(out,'sha256').hexdigest()==h
   print(json.dumps({'source_sha256':BASE,'candidate_sha256':h,'rollback_sha256':BASE,'candidate_bytes':len(n),'delta':len(n)-len(m),'hunks':len(rows),'whole_affected_script_syntax_bytes':spans,'scope':'isolated joint composition and JavaScript syntax; no joint runtime or natural-match acceptance'},indent=2))
