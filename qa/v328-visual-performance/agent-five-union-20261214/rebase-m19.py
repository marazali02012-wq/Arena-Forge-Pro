"""Rebase the exact 18547d72 R4 M19 output on the four-minion private candidate."""
from pathlib import Path
import hashlib,json,re,sys,os,subprocess
sha=lambda b:hashlib.sha256(b).hexdigest()
R4='c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743'
M19='81c1745809988028e9fb090df9aa7435451b612b5995aa3e39c4c9aa717ac5df'
FOUR='ad1a9bebfb1591d2b3fb19d240c229fc227473a1b179ca3a44c3f472e263fb7c'
FIVE='ea96f350444d151001bd8f3606dee62deab8805b7bece0f1ffff01c456123fe4'
KEY=b'"unit.atlas.af37_buz_muhafizi":"data:image/webp;base64,'
RIG=b'"w":[{"h":"L","t":"sword","p":[[60,150],[82,160],[192,208]],"r":8}],"body":"biped","ar":12,"lr":13'
ATK=b'"af37_buz_muhafizi":{"f":1,"atk":"slash",'
def atlas(s):
 i=s.index(KEY)+len(KEY);return s[i:s.index(b'"',i)]
def offsets(s):
 i=s.index(b'packOffsets={')+len(b'packOffsets=');return s[i:s.index(b'},packCache',i)+1]
def pack(s):
 i=s.index(b"s.id='AF_ART_PACK';s.text='")+len(b"s.id='AF_ART_PACK';s.text='");return s[i:s.index(b"'",i)]
def apply(s,edits):
 for a,b in edits:
  assert s.count(a)==1,a[:80];s=s.replace(a,b,1)
 return s
if __name__=='__main__':
 r,m,f=[Path(x).read_bytes() for x in sys.argv[1:4]]
 assert [sha(x) for x in (r,m,f)]==[R4,M19,FOUR]
 assert atlas(r)==atlas(f)
 edits=[(atlas(f),atlas(m)),(RIG,RIG.replace(b'"r":8}',b'"r":8,"box":[57,142,198,210]}')),(ATK,ATK.replace(b'slash',b'thrust'))]
 out=apply(f,edits);p=pack(out);no={}
 for q in re.finditer(rb'"([^\"]+)":"(data:image/[a-z+]+;base64,[A-Za-z0-9+/=]*)"',p):no[q[1].decode()]=[q.start(2),q.end(2)]
 assert set(no)==set(json.loads(offsets(f)))
 edits.append((offsets(f),json.dumps(no,separators=(',',':'),ensure_ascii=False).encode()));out=apply(out,edits[-1:])
 assert sha(out)==FIVE and apply(out,[(b,a) for a,b in reversed(edits)])==f
 assert all(p[a:b].decode()==v for k,v in json.loads(p).items() for a,b in [no[k]])
 pat=rb'<script\b[^>]*>(.*?)</script\s*>';a,b=[list(re.finditer(pat,v,re.I|re.S)) for v in [f,out]];assert len(a)==len(b)==116
 for i,(x,y) in enumerate(zip(a,b)):
  if x[1]!=y[1]:subprocess.run(['node','--check'],input=y[1],check=True)
 with os.fdopen(os.open(sys.argv[4],os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600),'wb') as h:h.write(out)
 print(sha(out),len(out),'exact reverse')
