#!/usr/bin/env python3
"""M30 V2 only. All original source is read locally, never embedded."""
import argparse, hashlib, json, mmap
from pathlib import Path
def sha(b): return hashlib.sha256(b).hexdigest()
def locate(src,rules,side):
 hits=[[] for _ in rules]; line=0
 while line<len(src):
  for i,r in enumerate(rules):
   p=line+r['col']; e=r[side]
   if p+e['size']<=len(src) and sha(src[p:p+e['size']])==e['sha256']:hits[i].append(p)
  n=src.find(b'\n',line)
  if n<0:break
  line=n+1
 if not all(len(a)==1 for a in hits):raise ValueError('anchor count; no output '+str([len(a) for a in hits]))
 return [a[0] for a in hits]
def apply_span(old,r,side):
 out=old; ops=[(o['offset'],o['authored'].encode()) for o in r['insertions']]
 if side=='before':
  for x,p in reversed(ops):out=out[:x]+p+out[x:]
 else:
  shifted=[];prev=0
  for x,p in ops:
   shifted.append((x+prev,p));prev+=len(p)
  for x,p in reversed(shifted):
   if out[x:x+len(p)]!=p:raise ValueError('modified authored slice')
   out=out[:x]+out[x+len(p):]
 other=r['after' if side=='before' else 'before']
 if len(out)!=other['size'] or sha(out)!=other['sha256']:raise ValueError('span inverse mismatch')
 return out
def run():
 a=argparse.ArgumentParser(description=__doc__)
 a.add_argument('source',type=Path);a.add_argument('output',type=Path);a.add_argument('--revert',action='store_true'); z=a.parse_args()
 if z.output.exists() or z.source.resolve()==z.output.resolve():a.error('fresh output only')
 j=json.loads(Path(__file__).with_name('recipe.json').read_text())
 start,end,side=('candidate','stock','after') if z.revert else ('stock','candidate','before')
 try:
  with z.source.open('rb') as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as src:
   if sha(src)!=j[start]:a.error('input SHA mismatch')
   rules=j['changes']; offsets=locate(src,rules,side)
   def parts():
    prev=0
    for pos,r in sorted(zip(offsets,rules)):
     if pos<prev:raise ValueError('overlap')
     for p in range(prev,pos,1<<20):yield src[p:min(pos,p+(1<<20))]
     prev=pos+r[side]['size'];yield apply_span(src[pos:prev],r,side)
    for p in range(prev,len(src),1<<20):yield src[p:p+(1<<20)]
   check=hashlib.sha256()
   for p in parts():check.update(p)
   if check.hexdigest()!=j[end]:a.error('output SHA mismatch')
   with z.output.open('xb') as out:
    for p in parts():out.write(p)
 except (OSError,ValueError) as e:a.error(str(e))
 print(j[end],z.output)
if __name__=='__main__':run()
