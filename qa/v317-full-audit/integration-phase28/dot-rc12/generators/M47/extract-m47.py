import mmap,sys,json,hashlib,subprocess
from pathlib import Path
D=Path(__file__).resolve().parent
base='40c5bc0017bde06d0f73fe704282cc500dd4f326236685a88f81dd2e55e6888e'
def sha(b):return hashlib.sha256(b).hexdigest()
def extract(x):
 k={
  'timed':(b'function af327Timed(',b'function af327AddDot('),
  'heal':(b'function af264HealAmount(',b'/* Tek sald'),
  'hot':(b'  if((u.hotUntil||0)>elapsed&&u.hp>0)',b'  if(u.absorb&&(u.absorbUntil||0)<=elapsed)'),
  'def':(b"AF285_CONVERTED.add('af37_orman_ruhu');",b'AF285_VFX.vine_sprout='),
  'draw':(b'AF285_CUE.vine_heal=function(u)',b'/* ---------- 2.'),
  'commit':(b'  if(af378Heals.length){for(const q of af378Heals.splice(0))',b'  if(af378Pushes.length)'),
 }
 spans={}
 for n,(a,b) in k.items():
  i=x.find(a);j=x.find(b,i+len(a));assert i>=0 and 0<j-i<(1800 if n!='def' else 500000)
  if n=='hot':
   i2=x.find(a,i+1);assert i2>i and x.find(a,i2+1)<0 and x[i:j]==x[i2:i2+j-i]
  else:assert x.find(a,i+1)<0,(n,i,x.find(a,i+1))
  v=x[i:j]
  if n=='def':
   v=v[:v.index(b'\n};')+3] # no private atlas/class helper trim
   j=i+len(v)
  spans[n]=(i,j,v)
 return spans
def fixture(parts):
 t=(D/'fixture.cjs').read_bytes()
 for n,(_,_,c) in parts.items():
  a=('#'+n+'#').encode();assert t.count(a)==1;t=t.replace(a,c,1)
 return json.loads(subprocess.check_output(['node','-'],input=t))
if __name__=='__main__':
 with open(sys.argv[1],'rb') as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as x:
  assert sha(x)==base
  q=extract(x);a=fixture(q)
  print(json.dumps(dict(source=base,spans={n:(i,j,sha(v)) for n,(i,j,v) in q.items()},rows=a),indent=2))
