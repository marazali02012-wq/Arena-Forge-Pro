import mmap,sys,hashlib,subprocess,json
from pathlib import Path
BASE='40c5bc0017bde06d0f73fe704282cc500dd4f326236685a88f81dd2e55e6888e'
def sha(*parts):
 h=hashlib.sha256()
 for p in parts:h.update(p)
 return h.hexdigest()
def splice(old):
 a=b'''    if(c&&victims.length){
      const visualTarget=victims.includes(c.t)?c.t:victims[0];
      afA07IceContact.set(c,visualTarget.x);
    }
    let shattered=0;
    for(const v of victims){
'''
 b=b'''    let shattered=0, visualTarget=null;
    for(const v of victims){
      const hp=v.hp, shield=v.absorbUntil>elapsed?v.absorb||0:0, ice=v._af264IceUntil>elapsed?v._af264Ice||0:0;
      const slow=v.slowUntil, root=v._af264RootUntil, brittleUntil=v._af285BrittleUntil;
'''
 x=b"""        af285Emit('ice_shatter',u,{x0:v.x,life:.32});
      }
    }
  },
  pose"""
 y=b"""        af285Emit('ice_shatter',u,{x0:v.x,life:.32});
      }
      const contact=v.hp<hp||(v.absorb||0)<shield||(v._af264Ice||0)<ice||
        v.slowUntil>elapsed&&v.slowUntil!==slow||v._af264RootUntil>elapsed&&v._af264RootUntil!==root||
        v._af285BrittleUntil>elapsed&&v._af285BrittleUntil!==brittleUntil;
      if(contact&&(!visualTarget||v===c?.t))visualTarget=v;
    }
    if(c&&visualTarget)afA07IceContact.set(c,visualTarget.x);
  },
  pose"""
 assert old.count(a)==old.count(x)==1 and old.count(b)==old.count(y)==0
 new=old.replace(a,b,1).replace(x,y,1)
 assert new.replace(b,a,1).replace(y,x,1)==old
 return new
def run(p):
 with open(p,'rb') as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as d:
  assert len(d)==92541377 and sha(d)==BASE
  a=d.find(b'AF285_DEFS.af37_buz_elementali={'); e=d.find(b'\n};',a)+3
  old=d[a:e];assert sha(old)=='dbd3681c627f4fa3c3d9a89cb884832667d7c571fa0150c0c3d8fb0366d7d686'
  new=splice(old);v=memoryview(d)
  try: changed=sha(v[:a],new,v[e:]);assert sha(v[:a],old,v[e:])==BASE
  finally:v.release()
  code=Path(__file__).with_name('fixture.js').read_bytes().replace(b'/* OLD */',old).replace(b'/* NEW */',new)
  r=subprocess.run(['node'],input=code,capture_output=True)
  assert not r.returncode,r.stderr.decode()[:1800]
  print(json.dumps(dict(source=BASE,candidate=changed,bytes=len(d)+len(new)-len(old),at=a,old=sha(old),new=sha(new),rollback=True,fixture=json.loads(r.stdout)),indent=2))
if __name__=='__main__':run(sys.argv[1])
