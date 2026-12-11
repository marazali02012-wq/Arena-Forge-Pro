from pathlib import Path
import hashlib,re,subprocess,sys
H=lambda b:hashlib.sha256(b).hexdigest()
base=Path(sys.argv[1]).read_bytes(); src=Path(sys.argv[2]).read_bytes()
assert H(base)=='79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73'
assert H(src)=='70f9d911d8f0fdc770a6cb1888b244ebe5336bf85df1008b9c8e3ce5db4aa444'
old=b'if(AF285_VFX[k])AF285_VFX[k]=n;for(const k of ["steel_brace"'
new=b'if(AF285_VFX[k]){const draw=AF285_VFX[k];AF285_VFX[k]=k==="scout_mark"?function(f,p){if(f.card==="af37_kesifci")return draw(f,p);}:n;}for(const k of ["steel_brace"'
def apply(s,a,b):
 assert s.count(a)==1 and s.count(b)==0
 return s.replace(a,b,1)
trial=apply(base,old,new);assert H(trial)=='06e503aa239c065b666ea0489b42c35b75bb58be71471d360a9c4ea9b612de62';assert apply(trial,new,old)==base
out=apply(src,old,new);assert apply(out,new,old)==src
pat=rb'<script\b[^>]*>(.*?)</script\s*>';a,b=re.findall(pat,src,re.S|re.I),re.findall(pat,out,re.S|re.I);assert len(a)==len(b);changed=[i for i,(x,y) in enumerate(zip(a,b)) if x!=y];assert changed==[33],changed
subprocess.run(['node','--check'],input=b[33],check=True)
with Path(sys.argv[3]).open('xb') as f:f.write(out)
print('Dot exact reproduction PASS',H(trial));print('Candidate',H(out),len(out),'script',changed,'reverse exact PASS')
