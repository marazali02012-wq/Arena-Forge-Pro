from pathlib import Path
import sys, hashlib
src=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(src).hexdigest()=="920f72fba349517bcd3a05b316df27a75bfd439a63963397986788e96d02929c"
data=src
patches=[
("function releaseReady(){for(const [id,e] of entries)remove(id,e);}",
"""function releaseReady(){
    for(const [id,e] of entries){
      if(remove(id,e))continue;
      e.retired=true;entries.delete(id);
      // A pending decode retains its reservation until settled. It must not re-enter the pool.
    }
  }"""),
("if(bitmap.width!==w||bitmap.height!==h){bitmap.close();throw new Error('attack atlas dimensions');}",
"""if(e.retired){bitmap.close();bytes-=cost;return null;}
      if(bitmap.width!==w||bitmap.height!==h){bitmap.close();throw new Error('attack atlas dimensions');}"""),
("}).catch(()=>{failed.add(id);entries.delete(id);bytes-=cost;return null;}).finally(()=>{pending--;});",
""" }).catch(()=>{if(!e.retired){failed.add(id);entries.delete(id);}bytes-=cost;return null;}).finally(()=>{pending--;});"""),
("const afpCanvasExit=$('game');if(afpCanvasExit)afpCanvasExit.style.visibility='hidden';",
 "const afpCanvasExit=$('game');if(afpCanvasExit)afpCanvasExit.style.visibility='hidden';afBatchBitmapPool?.releaseReady();"),
("const afpCanvasAgain=$('game');if(afpCanvasAgain)afpCanvasAgain.style.visibility='hidden';",
 "const afpCanvasAgain=$('game');if(afpCanvasAgain)afpCanvasAgain.style.visibility='hidden';afBatchBitmapPool?.releaseReady();")]
if b'\r\n' in src:
    patches=[(a.replace('\n','\r\n'),b.replace('\n','\r\n')) for a,b in patches]
for a,b in patches:
    assert data.count(a.encode())==1,a
    data=data.replace(a.encode(),b.encode(),1)
check=data
for a,b in reversed(patches):
    assert check.count(b.encode())==1,b
    check=check.replace(b.encode(),a.encode(),1)
assert check==src
Path(sys.argv[2]).write_bytes(data)
print(hashlib.sha256(data).hexdigest())
