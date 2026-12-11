from pathlib import Path
import hashlib, re, subprocess, sys
H=lambda b:hashlib.sha256(b).hexdigest()
base=Path(sys.argv[1]).read_bytes(); src=Path(sys.argv[2]).read_bytes()
assert H(base)=='79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73'
assert H(src)=='238b4cc727b7ea4c91c21cf947079ea6cfaf6acd18560d4e50317bc67c1adabe'
a=base.index(b'AF285_DEFS.af37_nekromanci={'); b=base.index(b'\n};\n',a)+4
old=base[a:b]; assert old.count(b'    soul.claimed=true;')==1
new=b'const afM44SoulReceipt=new WeakSet();\n'+old.replace(b'    soul.claimed=true;',b'    soul.claimed=true;\n    afM44SoulReceipt.add(c);')
gate=b"    const gateAtlas=u.heroType==='afn_kapi_ustasi'&&e.s===2&&when==='impact';"
M44=[(old,new),(gate,b"    if(u.heroType==='af37_nekromanci'&&e.s===0&&when==='impact'&&!afM44SoulReceipt.has(c))continue;\n"+gate)]
a=base.index(b'function afM52Wall(t,n,d){');b=base.index(b'\n}',a)+2;old=base[a:b];new=old.replace(b'af285BoneWall(t,n,d);',b'af327Shield(t,n,d);').replace(b'prior){afM52Walls',b'prior){t._af285Dome=elapsed;t._af285DomeM=t.absorb;t._af285DomeC=2;t._af285DomeB=0;afM52Walls')
M52=[(old,new)]
def apply(s,edits):
 for a,b in edits:
  assert a!=b and s.count(a)==1,(a[:100],s.count(a),s.count(b))
  s=s.replace(a,b,1)
 return s
for edits,target in [(M44,'604f4e8e687d6f2b5c6ecd7eda97157ca44371fc162e9aa8c08ce5e6ae4995e1'),(M52,'bfd0b7881e5c43b12229a2544acae8771ea4b6bceae5ed53895ee3c43e27fba1')]:
 out=apply(base,edits); assert H(out)==target,(H(out),target);assert apply(out,[(b,a) for a,b in reversed(edits)])==base
 print('Dot original SHA exact',target)
out=apply(src,M44+M52);assert out==apply(src,M52+M44);assert apply(out,[(b,a) for a,b in reversed(M44+M52)])==src
pat=rb'<script\b[^>]*>(.*?)</script\s*>';a,b=re.findall(pat,src,re.S|re.I),re.findall(pat,out,re.S|re.I);assert len(a)==len(b);changed=[i for i,(x,y) in enumerate(zip(a,b)) if x!=y];assert changed==[33,] or changed==[32,],changed
for i in changed:subprocess.run(['node','--check'],input=b[i],check=True)
with Path(sys.argv[3]).open('xb') as f:f.write(out)
print('Candidate',H(out),len(out),'scripts',changed,'both orders and reverse exact PASS')
