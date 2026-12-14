"""Three-way merge of exact pinned private V328 QA candidates. No source is printed or uploaded."""
import re,difflib,sys,os,hashlib,json,subprocess
from pathlib import Path
sha=lambda b:hashlib.sha256(b).hexdigest()
PINS=['c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743','2e15a541f21d24c1ea640fa6265fb512bea3c14e46eefa37ba95513cd2e2fb4f','54ba781a9f15525d13366a3974449355369cfa19a7d33c75525ac1ce0d1410e8']
r,g,d=map(lambda p:Path(p).read_bytes(),sys.argv[1:4]);assert list(map(sha,(r,g,d)))==PINS
pat=rb'<script\b[^>]*>(.*?)</script\s*>'
ss=lambda v:list(re.finditer(pat,v,re.I|re.S))
rs,gs,ds=map(ss,(r,g,d));assert len(rs)==len(gs)==len(ds)==116
def shell(v,s):
 at=0;out=[]
 for m in s:out.append(v[at:m.start(1)]);at=m.end(1)
 out.append(v[at:]);return out
assert shell(r,rs)==shell(g,gs)==shell(d,ds)
def edits(base,target,owner):
 return [(a,b,target[c:e],owner) for t,a,b,c,e in difflib.SequenceMatcher(None,base,target,autojunk=False).get_opcodes() if t!='equal']
def merge(base,changes):
 at=0;out=[]
 for a,b,new,owner in sorted(changes,key=lambda x:(x[0],x[1])):
  assert at<=a,'overlapping edits';out.extend(base[at:a]);out.extend(new);at=b
 out.extend(base[at:]);return b''.join(out)
reports=[];parts=[];at=0
for i,(m,n,o) in enumerate(zip(rs,gs,ds)):
 base,one,two=m[1],n[1],o[1];out=base
 if one!=base and two!=base:
  b=base.splitlines(keepends=True);u=edits(b,one.splitlines(keepends=True),'GPT');v=edits(b,two.splitlines(keepends=True),'Dot')
  for a,z,_,_ in u:
   for c,e,_,_ in v:
    assert not ((a<z and c<e and a<e and c<z) or (a==z and c<=a<=e) or (c==e and a<=c<=z)),('conflict',i,a,z,c,e)
  assert merge(b,u)==one and merge(b,v)==two
  out=merge(b,u+v);assert merge(b,v+u)==out
  # Remove the opposite side's changes in projected coordinates, without recomputing the diff.
  rev={'GPT':[],'Dot':[]};shift=0
  for a,z,new,owner in sorted(u+v,key=lambda x:(x[0],x[1])):
   start=a+shift;rev[owner].append((start,start+len(new),b[a:z],owner));shift+=len(new)-(z-a)
  projected=out.splitlines(keepends=True)
  assert merge(projected,rev['GPT'])==two and merge(projected,rev['Dot'])==one
  reports.append({'script':i,'gpt_edits':len(u),'dot_edits':len(v),'sha':sha(out)})
 elif one!=base or two!=base:
  out=one if one!=base else two
  reports.append({'script':i,'gpt_edits':int(one!=base),'dot_edits':int(two!=base),'sha':sha(out)})
 if out!=base:
  p=subprocess.run(['node','--check'],input=out,stdout=subprocess.PIPE,stderr=subprocess.PIPE);assert p.returncode==0,(i,p.stderr[-1000:])
 parts.extend((r[at:m.start(1)],out));at=m.end(1)
parts.append(r[at:]);out=b''.join(parts)
assert len(out)==len(g)+len(d)-len(r)
assert len(reports)==4
# Recover both whole parents by selecting their bodies from the projected merged file.
for expected,seq in [(g,gs),(d,ds)]:
 joined=[];at=0
 for a,b in zip(ss(out),seq):joined.extend((out[at:a.start(1)],b[1]));at=a.end(1)
 joined.append(out[at:]);assert b''.join(joined)==expected
fd=os.open(sys.argv[4],os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
with os.fdopen(fd,'wb') as f:f.write(out)
assert sha(Path(sys.argv[4]).read_bytes())==sha(out)
print(json.dumps({'sha256':sha(out),'bytes':len(out),'changed_scripts':reports,'parents':PINS,'scope':'exact three-way line merge, reverse projection, full syntax, not gameplay'},indent=2))
