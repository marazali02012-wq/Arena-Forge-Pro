"""Hash-only verification/tool-independent patch recipe. No HTML output."""
import hashlib,json,sys
from pathlib import Path
from itertools import permutations
def h(x): return hashlib.sha256(x).hexdigest()
raw=sys.stdin.buffer.read() if sys.argv[1]=='-' else Path(sys.argv[1]).read_bytes()
recipe=json.loads(Path(__file__).with_name('overlay-edit.json').read_text())
assert h(raw)==recipe['base']
def ed(r): return r['old'].encode(),r['new'].encode()
def put(inp,edit):
 a,b=edit;assert inp.count(a)==1;return inp.replace(a,b,1)
def sha_edit(src,edits,reverse=False):
 rows=[];p=0;dig=hashlib.sha256()
 with memoryview(src) as view:
  for a,b in edits:
   loc=src.find(a);assert loc>=0 and src.find(a,loc+len(a))==-1
   rows.append((loc,a,b))
  for n,a,b in sorted(rows):
   assert n>=p
   dig.update(view[p:n]);dig.update(b);p=n+len(a)
  dig.update(view[p:])
 return dig.hexdigest(),[row[0] for row in sorted(rows)]
a,b=ed(recipe)
solo, offsets=sha_edit(raw,[(a,b)])
assert solo==recipe['candidate']
rev=put(put(raw,(a,b)),(b,a));assert h(rev)==recipe['base'];del rev
res=dict(base=recipe['base'],candidate=solo,offset=offsets[0],inverse=recipe['base'])
if len(sys.argv)>2:
 m=json.loads(Path(sys.argv[2]).read_text());assert m['base']==recipe['base']
 c,d=ed(m)
 assert sha_edit(raw,[(c,d)])[0]==m['candidate']==recipe['manual']
 combined,o=sha_edit(raw,[(a,b),(c,d)])
 assert combined==recipe['combined']
 for edits in permutations([(a,b),(c,d)]):assert sha_edit(raw,edits)[0]==combined
 q=put(put(raw,(c,d)),(a,b));assert h(q)==combined and sha_edit(q,[(d,c),(b,a)])[0]==recipe['base']
 res.update(manual=recipe['manual'],combined=combined,combinedOffsets=o,combinedInverse=recipe['base'])
print(json.dumps(res))
