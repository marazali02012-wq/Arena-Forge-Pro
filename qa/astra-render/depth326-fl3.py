"""QA-only exact FL3 direct Canvas painter ordering fix. No overwrite."""
from pathlib import Path
import hashlib,sys
BASE='a210e0a485a74e3f230c08a88f881e245df6d1a1797c2dc165330862dc6ef4b4'
EDITS=[
('if(u.heroType!==AFP177_KUL||u.enemyType||u._afp177CaptiveBy)return false;\n  let kind=', 'if(u.heroType!==AFP177_KUL||u.enemyType||u._afp177CaptiveBy)return false;\n  if(af321Mode===\'gl\'&&AF321.queueLength())af316FlushLaneDepth();\n  let kind='),
('if(!u||u.heroType!==AFP179_LAV||u.enemyType)return false;\n  const size=', 'if(!u||u.heroType!==AFP179_LAV||u.enemyType)return false;\n  if(af321Mode===\'gl\'&&AF321.queueLength())af316FlushLaneDepth();\n  const size=')]
def transform(raw):
 assert hashlib.sha256(raw).hexdigest()==BASE
 s=raw.decode()
 for a,b in EDITS:
  assert s.count(a)==1 and b not in s
  s=s.replace(a,b)
 rev=s
 for a,b in reversed(EDITS):
  assert rev.count(b)==1
  rev=rev.replace(b,a)
 assert rev.encode()==raw
 return s.encode()
if __name__=='__main__':
 out=transform(Path(sys.argv[1]).read_bytes())
 with open(sys.argv[2],'xb') as f:f.write(out)
 print(len(out),hashlib.sha256(out).hexdigest())
