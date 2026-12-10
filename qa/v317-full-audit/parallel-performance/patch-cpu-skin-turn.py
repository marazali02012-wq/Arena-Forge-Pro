from pathlib import Path
from hashlib import sha256
import sys

base,out=map(Path,sys.argv[1:])
raw=base.read_bytes()
assert sha256(raw).hexdigest()=="585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777"
old=b"""let af318SkinBudgetStart=0,af318SkinMade=0;
function af318SkinBegin(){af318SkinBudgetStart=performance.now();af318SkinMade=0;}"""
new=b"""let af318SkinBudgetStart=0,af318SkinMade=0,af320SkinSeen=0,af320SkinStart=0,af320SkinNext=0;
function af318SkinBegin(){
 const previousSeen=af320SkinSeen;
 af320SkinStart=previousSeen?af320SkinNext%previousSeen:0;
 af320SkinSeen=0;af318SkinBudgetStart=performance.now();af318SkinMade=0;
}"""
a=b" const age=e?now-e.time:Infinity;\n if((!e||age>48)&&af318SkinMade<4&&(af318SkinMade===0||now-af318SkinBudgetStart<7)){"
b=b" const age=e?now-e.time:Infinity,ordinal=af320SkinSeen++;\n if(ordinal>=af320SkinStart&&(!e||age>48)&&af318SkinMade<4&&(af318SkinMade===0||now-af318SkinBudgetStart<7)){"
p=b"if(n){e=n;af318SkinCache.set(key,e);af318SkinMade++;diag.cpuSkinBakes="
q=b"if(n){e=n;af318SkinCache.set(key,e);af318SkinMade++;af320SkinNext=ordinal+1;diag.cpuSkinBakes="
x=raw
for before,after in ((old,new),(a,b),(p,q)):
 assert x.count(before)==1
 x=x.replace(before,after)
assert x.replace(q,p).replace(b,a).replace(new,old)==raw
with out.open("xb") as f:f.write(x)
print(sha256(x).hexdigest())

