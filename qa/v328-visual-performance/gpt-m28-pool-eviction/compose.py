from pathlib import Path
import hashlib,sys,os,re,subprocess,json
sha=lambda b:hashlib.sha256(b).hexdigest()
BASE='b44c6ebe2c55a027b6bb153d0ab501fc3ec04a97810eb06ee26748fc79568c1e'
a=b'const afM28PoolByCast=new WeakMap();'
b=b"    if(u.heroType==='afn_el_arabali_topcu'&&e.s===10&&when==='cast'&&c)afM37ShotOwner.set(f,{caster:u,cast:c});"
c=b'  if(!af285Fx.length&&!units.some(u=>u&&((u._af285S|0)>0||u._af285Ward>elapsed||u._af285Dome>0||u._af285Vine>0||u._af285Dizzy>elapsed)))return;'
d=b'  for(const render of afBulkFx4Draws){ctx.save();try{render();}finally{ctx.restore();}}'
edits=[(a,a+b'\nconst afM28PoolSheet=new WeakMap();'),(b,b+ b"\n    if(u.heroType==='af37_lav_golemi'&&e.s===24&&when==='impact'){const pool=afM28PoolByCast.get(c);if(pool)afM28PoolSheet.set(pool,f);}"),(c,c.replace(b'!af285Fx.length&&',b'!af285Fx.length&&!AF285_POOLS.length&&')),(d,b'''  // Active local pools outlive transient FX queue eviction; never draw a second copy.
  for(const pool of AF285_POOLS){
    const f=afM28PoolSheet.get(pool);
    if(!f||pool.end<=elapsed||af285Fx.includes(f))continue;
    const p=(elapsed-f.t0)/f.life;if(!(p>=0&&p<1))continue;
    ctx.save();try{AF285_VFX.sheetfx(f,p);}catch(e){}finally{ctx.restore();}
  }
'''+d)]
def apply(s,ops):
 for a,b in ops:
  assert s.count(a)==1,(a[:90],s.count(a));s=s.replace(a,b,1)
 return s
s=Path(sys.argv[1]).read_bytes();assert sha(s)==BASE
out=apply(s,edits);assert apply(out,[(b,a) for a,b in edits[::-1]])==s
pat=rb'<script\b[^>]*>(.*?)</script\s*>'
x,y=[list(re.finditer(pat,k,re.I|re.S)) for k in [s,out]];assert len(x)==len(y)==116
changed=[i for i,(a,b) in enumerate(zip(x,y)) if a[1]!=b[1]];assert changed==[33]
subprocess.run(['node','--check'],input=y[33][1],check=True)
with os.fdopen(os.open(sys.argv[2],os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600),'wb') as f:f.write(out)
assert sha(Path(sys.argv[2]).read_bytes())==sha(out)
print(json.dumps(dict(base=sha(s),candidate=sha(out),bytes=len(out),changed=changed,reverse=True)))
