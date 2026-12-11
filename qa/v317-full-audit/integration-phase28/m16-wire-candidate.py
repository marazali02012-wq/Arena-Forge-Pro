"""Isolated M16 presentation wire fix; do not publish or merge without real two-client acceptance."""
from pathlib import Path
import hashlib,re,sys,subprocess
H=lambda x:hashlib.sha256(x).hexdigest()
base=Path(sys.argv[1]).read_bytes();assert H(base)=='0f1c40e0ea5d2792554a18266a26d2dafb9b5838802feb0ba747ba85751f2484'
pairs=[(b'    x0:afA09GlyphFX.get(f)?.t.x??f.x0,x1:Number.isFinite(f.x1)?f.x1:null,t0:f.t0,life:f.life,a:+f.a||0,b:+f.b||0,id:f.id}));',b'''    x0:afA09GlyphFX.get(f)?.t.x??f.x0,x1:Number.isFinite(f.x1)?f.x1:null,t0:f.t0,life:f.life,a:+f.a||0,b:+f.b||0,id:f.id,
    ...(f.card==='af37_iskelet_savasci'&&f.k==='bone_wall'&&afM16CueOwners.has(f)?{m16Origin:afM16CueOwners.get(f).origin,m16Dir:afM16CueOwners.get(f).dir}:{})}));'''),(b'''      a:cl(f.a,-1e6,1e6,0),b:cl(f.b,-1e6,1e6,0)});
  }
}

/* ---- yetenek''',b'''      a:cl(f.a,-1e6,1e6,0),b:cl(f.b,-1e6,1e6,0)});
    if(f.card==='af37_iskelet_savasci'&&f.k==='bone_wall'&&
       Number.isFinite(f.m16Origin)&&f.m16Origin>=0&&f.m16Origin<=1&&
       (f.m16Dir===1||f.m16Dir===-1)){
      afM16CueOwners.set(af285Fx[af285Fx.length-1],{origin:1-f.m16Origin,dir:-f.m16Dir});
    }
  }
}

/* ---- yetenek''')]
out=base
for a,b in pairs:assert out.count(a)==1;out=out.replace(a,b,1)
back=out
for a,b in reversed(pairs):assert back.count(b)==1;back=back.replace(b,a,1)
assert back==base
pat=rb'<script\b[^>]*>(.*?)</script\s*>';aa,bb=re.findall(pat,base,re.S|re.I),re.findall(pat,out,re.S|re.I);assert len(aa)==len(bb)==116
changed=[i for i,(a,b) in enumerate(zip(aa,bb)) if a!=b];assert changed==[33]
for i in changed:subprocess.run(['node','--check'],input=bb[i],check=True)
with Path(sys.argv[2]).open('xb') as f:f.write(out)
print(H(out),len(out),'reverse exact, syntax PASS')
