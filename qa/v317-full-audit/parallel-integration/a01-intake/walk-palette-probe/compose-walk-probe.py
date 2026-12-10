"""QA-only rendered walk color probe; never edits source atlases."""
from pathlib import Path
from hashlib import sha256
import sys
p,o=map(Path,sys.argv[1:])
b=p.read_bytes()
assert sha256(b).hexdigest()=='d14bde9285703c804d2bc13d0a172b98a91c107b157fafe464a28e0bcc26cee7'
old=b"else if(type==='afn_gece_yirticisi' && state!=='death' && img.naturalWidth===960 && img.naturalHeight===480) ctx.drawImage(img,col*240,row*240,240,240,-size*.5,0,size,size);"
new=b"""else if(type==='afn_gece_yirticisi' && state!=='death' && img.naturalWidth===960 && img.naturalHeight===480){
     const q=state==='walk' && ctx.filter==='none';
     if(q)ctx.save();
     try{
       if(q)ctx.filter='saturate(1.25) contrast(1.14) brightness(1.09)';
       ctx.drawImage(img,col*240,row*240,240,240,-size*.5,0,size,size);
     }finally{if(q)ctx.restore();}
   }"""
assert b.count(old)==1 and b.count(new)==0
q=b.replace(old,new,1)
assert q.count(new)==1 and q.replace(new,old,1)==b
with o.open('xb') as f:f.write(q)
print(sha256(q).hexdigest())
