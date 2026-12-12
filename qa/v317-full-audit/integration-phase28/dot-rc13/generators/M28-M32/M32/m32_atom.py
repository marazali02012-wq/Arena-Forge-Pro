"""Exact RC1.2 visual-only M32 mark guard; no output HTML by default."""
import mmap,sys,hashlib,subprocess,json
STOCK='f1fa8c4006581d935d6a198e6a17c32cb737d44a9908788c74eae742a7f5c0f5'
BEFORE=b'return draw(f,p);}:n;}for(const k of ["steel_brace"'
ADD=(b'k==="scout_mark"?function(f,p){if(f.card!=="af37_kesifci"||!Number.isFinite(p)||p<0||p>=1)return;'
     b'const t=af285Unit(f.a,f.team==="ally"?"enemy":"ally"), owner=t?._af285MarkBy;'
     b'if(t&&t.hp>0&&t._af285MarkUntil>elapsed&&t._af285MarkUntil===f.t0+f.life&&'
     b'owner?.team===f.team&&owner.heroType===f.card)return draw(f,p);}:')
def sha(*pieces):
 h=hashlib.sha256()
 for p in pieces:h.update(p)
 return h.hexdigest()
def run(source):
 with open(source,'rb') as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as d:
  assert len(d)==92547781 and sha(d)==STOCK
  i=d.find(BEFORE); assert i>0 and d.find(BEFORE,i+1)==-1 and d.find(ADD)==-1
  end=d.find(b'})();',i)+5
  start=d.rfind(b'(function(){',i-2400,i)
  assert 0<end-start<2500
  at=i+len(b'return draw(f,p);}:')
  base=d[start:end]; off=at-start
  new=base[:off]+ADD+base[off:]
  assert new[off:off+len(ADD)]==ADD and new[:off]+new[off+len(ADD):]==base
  v=memoryview(d)
  try:
   cand=sha(v[:start],new,v[end:])
   assert sha(v[:start],new[:off],new[off+len(ADD):],v[end:])==STOCK
  finally:v.release()
  a=d.find(b'AF285_VFX.scout_mark=function('); b=d.find(b'\n};',a)+3
  assert a>0 and 0<b-a<800
  painter=d[a:b]
  q=Path(__file__).with_name('test_atom.js').read_bytes()
  r=subprocess.run(['node'],input=q.replace(b'/* BEFORE */',base).replace(b'/* AFTER */',new).replace(b'/* PAINTER */',painter),capture_output=True)
  assert r.returncode==0,r.stderr.decode()[:1000]
  return dict(source=STOCK,candidate=cand,bytes=len(d)+len(ADD),offset=at,insertBytes=len(ADD),insertSha256=sha(ADD),oldContextSha256=sha(base),newContextSha256=sha(new),painterSha256=sha(painter),rollbackExact=True,controls=json.loads(r.stdout))
from pathlib import Path
if __name__=='__main__':print(json.dumps(run(sys.argv[1]),indent=2))
