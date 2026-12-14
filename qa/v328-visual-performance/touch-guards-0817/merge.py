"""Private three-guard touch QA overlay. --stdout is supported for controlled test piping."""
from pathlib import Path
import hashlib,json,re,subprocess,sys
base=Path(sys.argv[1]).read_bytes();d=Path(__file__).parent
h=lambda x:hashlib.sha256(x).hexdigest()
pin='54ba781a9f15525d13366a3974449355369cfa19a7d33c75525ac1ce0d1410e8'
assert h(base)==pin
manifest=json.loads((d/'hud-manifest.json').read_text())
assert manifest['base']==pin
aa=[(x['old'].encode(),x['new'].encode()) for x in manifest['changes']]
bb=[tuple(x.encode() for x in json.loads((d/'drag-edit.json').read_text()))]
def put(raw,p):
 for a,b in p:
  assert raw.count(a)==1,a[:90]
  raw=raw.replace(a,b,1)
 return raw
loc=sorted((base.index(a),base.index(a)+len(a)) for a,_ in aa+bb)
assert all(y<=x1 for (_,y),(x1,_) in zip(loc,loc[1:]))
assert h(put(base,aa))=='630277a5d8b39ef16e847e4a8b51d0bce0dc158645fddd866de0e4f7e24d5d09'
assert h(put(base,bb))=='3b4b215aab5e7a0b32fe748d053c5dec27c8c68c0b2ba6455aa4cf70cee9bdd9'
q=put(base,aa+bb)
assert put(base,bb+aa)==q
assert put(q,[(y,x) for x,y in reversed(aa+bb)])==base
if '--stdout' in sys.argv:sys.stdout.buffer.write(q)
else:
 scripts=[m[1] for m in re.finditer(rb'<script\b[^>]*>(.*?)</script\s*>',q,re.I|re.S) if any(y in m[1] for _,y in aa+bb)]
 assert scripts
 for s in scripts:subprocess.run(['node','--check'],input=s,check=True)
 print(json.dumps({'base':pin,'candidate':h(q),'bytes':len(q),'reverse':h(base),'syntax':[h(s) for s in scripts]}))
