"""Compose only exact private source candidates. Do not upload game bytes to GitHub."""
from pathlib import Path
import hashlib,re,subprocess,sys,importlib.util
sha=lambda b:hashlib.sha256(b).hexdigest()
PINS=['ea96f350444d151001bd8f3606dee62deab8805b7bece0f1ffff01c456123fe4','a47712c7062ab9de00473254215bd77d5822f7f70a152c20256e64d0a0fcdffb','d22398d88848ddca34ff351e188679134322ed36e7587253f8e93c70c74610c1']
UNION='ba3eb5c9210fcc41fac4394ba1f6ae40e091ac25b2ed3aa8d1ad5e28b6bdc44c'
OUT='4782a50813b094bce563e86686f8e9113f21d4c3957cc57de9cc989cec538c93'
OLD=b' Paket verilmedi\xc4\x9fi i\xc3\xa7in Google Play bu \xc3\xb6demeyi 3 g\xc3\xbcn i\xc3\xa7inde otomatik iade eder.'
NEW=' Paket teslim edilmedi. Ödeme ve iade durumunu Google Play sipariş geçmişinden kontrol et.'.encode()
if __name__=='__main__':
 a,b,c=[Path(p).read_bytes() for p in sys.argv[1:4]];assert [sha(x) for x in (a,b,c)]==PINS
 pat=rb'<script\b[^>]*>(.*?)</script\s*>';A,B,C=[list(re.finditer(pat,x,re.I|re.S)) for x in (a,b,c)]
 assert len(A)==len(B)==len(C)==116
 assert [i for i,(x,y) in enumerate(zip(A,B)) if x[0]!=y[0]]==[19]
 assert [i for i,(x,y) in enumerate(zip(A,C)) if x[0]!=y[0]]==[33]
 assert c.count(A[19][0])==1
 d=c.replace(A[19][0],B[19][0],1);assert sha(d)==UNION
 assert d.replace(B[19][0],A[19][0],1)==c;assert d.replace(C[33][0],A[33][0],1)==b
 spec=importlib.util.spec_from_file_location('atomic',Path(__file__).resolve().parent.parent/'store-atomic-pilot-20261214/compose.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
 e=m.apply(d,m.EDITS);assert m.apply(e,[(y,x) for x,y in reversed(m.EDITS)])==d
 assert e.count(OLD)==1 and e.count(NEW)==0
 e=e.replace(OLD,NEW,1);assert sha(e)==OUT and len(e)==121660769
 assert e.count(b'const GROWTH_SALES=false;')==1
 E=list(re.finditer(pat,e,re.I|re.S));assert len(E)==116
 changes=[i for i,(x,y) in enumerate(zip(A,E)) if x[0]!=y[0]];assert changes==[19,33,45,80]
 for i in changes:subprocess.run(['node','--check'],input=E[i][1],check=True)
 with open(sys.argv[4],'xb') as f:f.write(e)
 print(sha(e),len(e),changes,'exact reverse; sales off')
