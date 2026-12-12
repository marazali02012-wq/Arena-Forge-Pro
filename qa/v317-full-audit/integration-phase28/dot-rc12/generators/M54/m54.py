import mmap,sys,hashlib,subprocess,json
from pathlib import Path
BASE='40c5bc0017bde06d0f73fe704282cc500dd4f326236685a88f81dd2e55e6888e'
OLD=b'if(!u||!t||u.hp<=0||t.hp<=0||!af285Free(u)||u.lane!==f.lane||t.lane!==f.lane||t._af285DragEnd!==k.end)return true;'
NEW=b'if(!u||!t||t._af285DragEnd!==k.end||!units.includes(u)||u.lane!==f.lane||!af285Free(u)||!af285ValidTarget(u,t,.39)||!af285Pushable(t))return true;'
def dig(*xs):
 h=hashlib.sha256()
 for x in xs:h.update(x)
 return h.hexdigest()
with open(sys.argv[1],'rb') as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as m, memoryview(m) as v:
 assert dig(v)==BASE
 def chunk(a,b):
  a,b=a.encode(),b.encode()
  i=m.find(a);assert i>=0,a
  j=m.find(b,i+len(a));assert j>i,b
  return m[i:j].decode()
 base='\n'.join(chunk(a,b) for a,b in [
 ('function af264Targetable(u)','\n'),('function af264Hidden(u)','\n'),('function af264Buried(u)','\n'),
 ('function afp177Devour(u,target){','function afp177Step(dt)'),
 ('function af285Free(u){','function af285Foes(u,lane,x,r){'),
 ('function af285ValidTarget(u,v,range){','function af285BoneWall(u'),
 ('function af285Pushable(v){','AF285_DEFS.af37_ork_savasci='),
 ('function af285Ease(t)','\n'),('function af285Dir(u)','\n'),
 ('var AF285_PULLS=[];','AF285_VFX.pull_line=')])
 cord=chunk('function afM54Cord(k){','// V310 M55 sample SHA256')
 assert cord.count(OLD.decode())==1
 at=m.find(OLD);assert at>=0 and m.find(OLD,at+1)<0 and m.find(NEW)<0
 assert cord.replace(OLD.decode(),NEW.decode()).replace(NEW.decode(),OLD.decode())==cord
 out=dict(sourceHash=BASE,candidateSha256=dig(v[:at],NEW,v[at+len(OLD):]),rollbackSha256=dig(v[:at],OLD,v[at+len(OLD):]),base=base,cord=cord,oldGuard=OLD.decode(),newGuard=NEW.decode())
 assert out['rollbackSha256']==BASE
 if '--raster-js' in sys.argv:
  paint=chunk('const M54_TUG=','// V310 M55 sample SHA256')
  ribbon=chunk('function afM53Ribbon(A,B,C,D,c,d){','function afM53Begin(u,c,dur){')
  source=base+'\n'+ribbon+'\n'+paint
  out={'base':out['sourceHash'],'candidate':out['candidateSha256'],'rollback':out['rollbackSha256'],'painter':dig(paint.encode()),'stock':source,'candidateSrc':source.replace(OLD.decode(),NEW.decode(),1)}
  print('const input='+json.dumps(out)+';')
  print(Path(__file__).with_name('raster.js').read_text())
 elif '--recipe' in sys.argv:
  print(json.dumps({k:out[k] for k in ['sourceHash','candidateSha256','rollbackSha256']}|dict(offset=at,old=OLD.decode(),new=NEW.decode(),delta=len(NEW)-len(OLD)),indent=2))
 else:
  r=subprocess.run(['node',str(Path(__file__).with_name('fixture.cjs'))],input=json.dumps(out),capture_output=True,text=True)
  if r.returncode: sys.stderr.write(r.stderr);sys.exit(r.returncode)
  print(r.stdout,end='')
