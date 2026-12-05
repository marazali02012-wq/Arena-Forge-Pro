from pathlib import Path
import hashlib,base64,sys
p,q=map(Path,sys.argv[1:]);old=p.read_bytes();s=old.decode()
assert hashlib.sha256(old).hexdigest()=='400ce2b7c5ceee0f20623057c2e1c5b6f96d582a30f8d9e428b6879781edd329'
a=Path(__file__).with_name('ash-arrow.webp').read_bytes()
assert a[:4]==b'RIFF' and a[8:12]==b'WEBP' and len(a)<8000
ed=[]
def one(x,y):
 global s
 assert s.count(x)==1
 s=s.replace(x,y,1);ed.append((x,y))
one("function af321DrawShot(p,x0,y0,lx,ly,s,alpha){","""// M03 normal arrow: brown shaft and olive fletching, distinct from Donduran Ok.
const afM03AshArrow=new Image();
afM03AshArrow.src='data:image/webp;base64,"""+base64.b64encode(a).decode()+"""';
function af321DrawShot(p,x0,y0,lx,ly,s,alpha){""")
one("  }else if(p.kind==='arrow'){\n    const L=", """  }else if(p.kind==='arrow'&&p.u?.heroType==='af37_orman_okcu'&&
           afM03AshArrow.complete&&afM03AshArrow.naturalWidth===110&&afM03AshArrow.naturalHeight===36){
    const w=Math.max(24,Math.min(33,H*.084)),h=w*36/110;
    ctx.drawImage(afM03AshArrow,-w*.908,-h*.50,w,h);
  }else if(p.kind==='arrow'){
    const L=""")
r=s
for x,y in reversed(ed):r=r.replace(y,x,1)
assert r.encode()==old
q.write_bytes(s.encode());print(hashlib.sha256(q.read_bytes()).hexdigest())
