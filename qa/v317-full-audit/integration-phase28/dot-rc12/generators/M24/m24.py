import hashlib,json,mmap,subprocess,sys
from pathlib import Path
D=Path(__file__).resolve().parent
PIN='40c5bc0017bde06d0f73fe704282cc500dd4f326236685a88f81dd2e55e6888e'
KEY=b":rootVines?(bound||null):units.find(v=>v&&v.lane===f.lane&&Math.abs(v.x-f.x0)<.012&&v.hp>0);"
NEW=KEY.replace(b':units.find',b":(f.card==='afn_kutup_kiricisi'&&name==='fx_302_ice'&&from===0&&to===15)?null:units.find")
def sha(b):return hashlib.sha256(b).hexdigest()
def uniq(m,k):
 i=m.find(k);assert i>=0 and m.find(k,i+1)<0;return i
def prep(path):
 with open(path,'rb') as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as m:
  assert sha(m)==PIN
  def cut(a,b,limit=10000):
   i=uniq(m,a);j=m.find(b,i+len(a));assert 0<j-i<limit;return m[i:j]
  i=uniq(m,KEY);assert m.find(NEW)<0; v=memoryview(m)
  out=hashlib.sha256(); inv=hashlib.sha256()
  for x in (v[:i],NEW,v[i+len(KEY):]):out.update(x)
  for x in (v[:i],KEY,v[i+len(KEY):]):inv.update(x)
  del x;v.release()
  assert inv.hexdigest()==PIN
  exact=cut(b'AF285_DEFS.afn_kutup_kiricisi=',b'\n};')+b'\n};\n'+cut(b'function af285LibEmit(u,name,x,lane,life,from,to,scale)',b'\n/* ---- Buz')
  candidate=exact.replace(KEY,NEW)
  assert candidate!=exact and candidate.replace(NEW,KEY)==exact
  asset=cut(b'AF285_FXLIB.fx_302_ice=',b';\n',1000000)+b';'
  runtime=cut(b'function af285Emit(k,u,o)',b'\nfunction af285NetFx')+b'\n'+cut(b'function af285Pos(u)',b'\nfunction af285Unit')+b'\n'+cut(b'function af285FxImg(name)',b'\n/* Genel k')
  return dict(base=PIN,candidate=out.hexdigest(),inverse=inv.hexdigest(),delta=len(NEW)-len(KEY),offset=i,stock=exact.decode(),patch=candidate.decode(),asset=asset.decode(),runtime=runtime.decode())
if __name__=='__main__':
 z=prep(sys.argv[1])
 payload=json.dumps({k:v for k,v in z.items() if k not in ('asset','runtime')}).encode()
 r=subprocess.check_output(['node',str(D/'m24-vm.cjs')],input=payload)
 print(r.decode(),end='')
