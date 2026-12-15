from pathlib import Path
import sys,hashlib
H=lambda b:hashlib.sha256(b).hexdigest()
b=Path(sys.argv[1]).read_bytes();assert H(b)=='633280898a99d84a40578986f1babeb6cf791b7edcb2018704ad4f137f5b4851'
a=b'''   for(const item of gQueue().filter(x=>x.uid===a.id)){
    let drop=false;'''
z=b'''   // Re-read after each asynchronous verification: receipts can arrive during the await.
   // Attempt each account/SKU/token only once per drain, including PENDING and errors.
   const attempted=new Set();
   while(account()?.id===a.id&&gReady()){
    const key=x=>JSON.stringify([x.uid,x.productId,x.token]);
    const item=gQueue().find(x=>x.uid===a.id&&!attempted.has(key(x)));
    if(!item)break;
    attempted.add(key(item));
    let drop=false;'''
assert b.count(a)==1 and z not in b
out=b.replace(a,z,1);assert out.replace(z,a,1)==b
assert b'const GROWTH_SALES=false;' in out and b'const RELEASE_ENABLED=false;' in out
with Path(sys.argv[2]).open('xb') as f:f.write(out)
print(H(b),H(out))
