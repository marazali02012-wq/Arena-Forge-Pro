import hashlib,json,mmap,subprocess,sys
from pathlib import Path
D=Path(__file__).resolve().parent
PIN='40c5bc0017bde06d0f73fe704282cc500dd4f326236685a88f81dd2e55e6888e'
pairs=[
(b'AF285_DEFS.afn_ayaz_kalkanlisi={',b'const afM22BreakOwners=new WeakMap();\nAF285_DEFS.afn_ayaz_kalkanlisi={'),
(b"    af285LibEmit(u,'fx_ice_slash',u.x,u.lane,.53,3,11,1.3);",b"    const fx=af285LibEmit(u,'fx_ice_slash',u.x,u.lane,.53,3,11,1.3);\n    if(fx)afM22BreakOwners.set(fx,{u,last:Number.isFinite(u._vis?.x)?af285Pos(u):null});"),
(b"  const pos=flaskImpact?",b"""  const ayazBreak=f.card==='afn_ayaz_kalkanlisi'&&name==='fx_ice_slash'&&from===3&&to===11;
  const ayaz=ayazBreak?afM22BreakOwners.get(f):null;
  if(ayaz&&units.includes(ayaz.u)&&ayaz.u.hp>0&&ayaz.u.lane===f.lane&&Number.isFinite(ayaz.u._vis?.x))ayaz.last=af285Pos(ayaz.u);
  const pos=ayazBreak?(ayaz?.last||c):flaskImpact?""")]
sha=lambda b:hashlib.sha256(b).hexdigest()
def uniq(m,a):i=m.find(a);assert i>=0 and m.find(a,i+1)<0;return i
def apply(x,p):
 for a,b in p:
  assert x.count(a)==1
  x=x.replace(a,b,1)
 return x
def main(path):
 with open(path,'rb') as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as m:
  assert sha(m)==PIN
  starts=sorted((uniq(m,a),a,b) for a,b in pairs)
  assert all(m.find(b)<0 for a,b in pairs)
  v=memoryview(m);fw=hashlib.sha256();undo=hashlib.sha256();ix=0;records=[]
  for j,a,b in starts:
   fw.update(v[ix:j]);undo.update(v[ix:j]);fw.update(b);undo.update(a);ix=j+len(a)
   records.append(dict(offset=j,old=sha(a),new=sha(b)))
  fw.update(v[ix:]);undo.update(v[ix:]);v.release();assert undo.hexdigest()==PIN
  def cut(a,b):
   i=uniq(m,a);j=m.find(b,i+len(a));assert 0<j-i<7000
   return m[i:j]
  original=cut(b'AF285_DEFS.afn_ayaz_kalkanlisi={',b'\n\nAF285_DEFS.afn_bulut_dalgici=')+b'\n'+cut(b'function af285LibEmit(u,name,x,lane,life,from,to,scale)',b'\n/* ---- Buz')
  changed=apply(original,pairs)
  assert apply(changed,[(b,a) for a,b in reversed(pairs)])==original
  result=subprocess.check_output(['node',str(D/'m22-vm.cjs')],input=json.dumps([original.decode(),changed.decode()]).encode())
  print(json.dumps(dict(base=PIN,candidate=fw.hexdigest(),inverse=undo.hexdigest(),offsets=records,result=json.loads(result)),indent=2))
if __name__=='__main__':main(sys.argv[1])
