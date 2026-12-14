from pathlib import Path
import hashlib,re,subprocess,sys
sha=lambda b:hashlib.sha256(b).hexdigest()
PINS=['ea96f350444d151001bd8f3606dee62deab8805b7bece0f1ffff01c456123fe4','efad1b04b558dc46548fa514af08af9dfaf7bb614d72651a6833cd20a229fd19','26f00f9ae2f724be2ab19b8df27ed3de324e8d6a48a4d035bf8459ad4561e9aa']
OUT='5e9a2524b430d49ef16a6f3de671847fa087ba798ebc500b8fc3e6baeff92c8a'
if __name__=='__main__':
 a,b,c=[Path(p).read_bytes() for p in sys.argv[1:4]]
 assert [sha(x) for x in (a,b,c)]==PINS
 pat=rb'<script\b[^>]*>(.*?)</script\s*>'
 m,n,o=[list(re.finditer(pat,x,re.I|re.S)) for x in (a,b,c)]
 assert len(m)==len(n)==len(o)==116
 assert [i for i,(x,y) in enumerate(zip(m,n)) if x[0]!=y[0]]==[19]
 assert [i for i,(x,y) in enumerate(zip(m,o)) if x[0]!=y[0]]==[33]
 assert c.count(m[19][0])==1
 d=c.replace(m[19][0],n[19][0],1)
 assert d.replace(n[19][0],m[19][0],1)==c
 assert d.replace(o[33][0],m[33][0],1)==b
 assert b'const GROWTH_SALES=false;' in n[19][1]
 for s in (n[19][1],o[33][1]):subprocess.run(['node','--check'],input=s,check=True)
 assert sha(d)==OUT
 with open(sys.argv[4],'xb') as f:f.write(d)
 print(sha(d),len(d),'exact two-way inverse; syntax PASS')
