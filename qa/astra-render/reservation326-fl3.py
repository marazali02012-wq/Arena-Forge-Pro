"""Exact FL3 QA-only stale fallback reservation repair; no overwrite."""
from pathlib import Path
import hashlib,sys
BASE='a210e0a485a74e3f230c08a88f881e245df6d1a1797c2dc165330862dc6ef4b4'
EDITS=[('function begin(){queue.length=0;afBulkCanvasBudget=1;af318SkinBegin();}', 'function begin(activeUnits){queue.length=0;afBulkCanvasBudget=1;af318SkinBegin(activeUnits);}'),('function af318SkinBegin(){','function af318SkinBegin(activeUnits){'),(' afSkinTurn=afSkinNext;afSkinNext=null;afSkinWait=0;', ''' // Frame caller owns the roster; the rig closure does not share that scope.
 const next=afSkinNext;
 afSkinTurn=next&&(!Array.isArray(activeUnits)||(activeUnits.includes(next)&&next.hp>0&&!next._afp177CaptiveBy))?next:null;
 afSkinNext=null;afSkinWait=0;'''),("if(typeof AF321!=='undefined')AF321.begin();try{afp295DrawGroundShadows();}","if(typeof AF321!=='undefined')AF321.begin(units);try{afp295DrawGroundShadows();}")]
def transform(raw):
 assert hashlib.sha256(raw).hexdigest()==BASE
 s=raw.decode('utf8')
 for a,b in EDITS:
  assert s.count(a)==1 and b not in s
  s=s.replace(a,b)
 rev=s
 for a,b in reversed(EDITS):
  assert rev.count(b)==1
  rev=rev.replace(b,a)
 assert rev.encode('utf8')==raw
 return s.encode('utf8')
if __name__=='__main__':
 out=transform(Path(sys.argv[1]).read_bytes())
 with open(sys.argv[2],'xb') as f:f.write(out)
 print(len(out),hashlib.sha256(out).hexdigest())
