from pathlib import Path
import json,re,mmap,hashlib,subprocess,sys
D=Path(__file__).resolve().parent
PIN='f1fa8c4006581d935d6a198e6a17c32cb737d44a9908788c74eae742a7f5c0f5'
pairs=[
(b'AF285_DEFS.af37_lav_golemi={',b'const afM28PoolByCast=new WeakMap();\nAF285_DEFS.af37_lav_golemi={'),
(b'    AF285_POOLS.push({source:u,lane:u.lane,x,atk:u.atk,next:elapsed+.2,end:elapsed+3});',b'    const pool={source:u,lane:u.lane,x,atk:u.atk,next:elapsed+.2,end:elapsed+3};\n    AF285_POOLS.push(pool);afM28PoolByCast.set(c,pool);'),
(b"    const gateAtlas=u.heroType==='afn_kapi_ustasi'&&e.s===2&&when==='impact';",b"    if(u.heroType==='af37_lav_golemi'&&e.s===24&&when==='impact'&&!afM28PoolByCast.has(c))continue;\n    const gateAtlas=u.heroType==='afn_kapi_ustasi'&&e.s===2&&when==='impact';")]
def sha(x):return hashlib.sha256(x).hexdigest()
def uniq(m,a):i=m.find(a);assert i>=0 and m.find(a,i+1)<0;return i
def apply(x,p):
 for a,b in p:
  assert x.count(a)==1
  x=x.replace(a,b,1)
 return x
def main(path):
 with open(path,'rb') as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as m:
  assert sha(m)==PIN
  starts=[(uniq(m,a),a,b) for a,b in pairs];assert starts==sorted(starts)
  assert all(m.find(b)<0 for a,b in pairs)
  # Hash candidate/reverse via memoryview chunks; never materialize the 92MB package.
  v=memoryview(m);forward=hashlib.sha256();back=hashlib.sha256();ix=0; deltas=[]
  for j,a,b in starts:
   forward.update(v[ix:j]);back.update(v[ix:j]);forward.update(b);back.update(a);ix=j+len(a)
   deltas.append({'offset':j,'old_sha':sha(a),'new_sha':sha(b),'old_size':len(a),'new_size':len(b)})
  forward.update(v[ix:]);back.update(v[ix:]);v.release();assert back.hexdigest()==PIN
  p=uniq(m,b'AF285_DEFS.af37_lav_golemi={');z=m.find(b'\n\nAF285_DEFS.af37_mavi_buyucu',p);definition=m[p:z]
  p=uniq(m,b'function afp298Emit(u, c, when)');z=m.find(b'\nAF285_VFX.sheetfx = function',p);emit=m[p:z]
  nd=apply(definition,pairs[:2]);ne=apply(emit,pairs[2:]);assert apply(nd,[(b,a) for a,b in pairs[:2][::-1]])==definition and apply(ne,[(b,a) for a,b in pairs[2:]])==emit
  fixture={'before':(definition+b'\n'+emit).decode(),'after':(nd+b'\n'+ne).decode()}
  out=subprocess.check_output(['node',str(D/'m28-vm.cjs')],input=json.dumps(fixture).encode(),text=False)
  print(json.dumps({'base':PIN,'candidate':forward.hexdigest(),'inverse':back.hexdigest(),'deltas':deltas,'source_VM':json.loads(out)},indent=2))
if __name__=='__main__':main(sys.argv[1])
