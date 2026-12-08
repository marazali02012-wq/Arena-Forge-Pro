import hashlib,sys
from pathlib import Path
src,dst=map(Path,sys.argv[1:])
before=src.read_bytes()
b=before
pairs=[]
assert hashlib.sha256(b).hexdigest()=='079f61e819dc092b8c477b8905e3f77a7a8d575f1d398502a57fc284d42eedd8'
def replace(old,new):
 global b
 old=old.encode(); new=new.encode(); assert b.count(old)==1,old[:120]
 pairs.append((old,new))
 b=b.replace(old,new,1)
# Rig: lower peak and reduce draw-only duration, leave heavy reactions/stuns on existing path.
replace("hurt=(env.softMinionHurt?.18:.36)","hurt=(env.softMinionHurt?.10:.36)")
replace("(env.softMinionHurt?.068:.116)","(env.softMinionHurt?.043:.116)")
# Atlas: keep walk/attack priority and use only the first, earliest recoil pose.
replace("now - st.hurtAt < (gentleHurt ? .09 : .15)","now - st.hurtAt < (gentleHurt ? .047 : .15)")
replace("Math.min(gentleHurt ? 1 : 7,","Math.min(gentleHurt ? 0 : 7,")
# The same flash is displayed by rig and 2D paths; only ordinary units get less paint.
replace("const hurtGlow=(u.hitFlash||0)>0?Math.min(.17,(u.hitFlash||0)/.18*.17):0;",
        "const hurtGlow=(u.hitFlash||0)>0?Math.min(.17,(u.hitFlash||0)/.18*.17)*(af311UsesGrave(u)&&!u._af205Boss?.60:1):0;")
replace("const fl=(u.hitFlash||0)>0?Math.min(.16,(u.hitFlash||0)/.18*.16):st.hurt*.18;",
        "const fl=(u.hitFlash||0)>0?Math.min(.16,(u.hitFlash||0)/.18*.16)*(env.softMinionHurt?.60:1):st.hurt*.18;")
check=b
for old,new in reversed(pairs):
 assert check.count(new)==1
 check=check.replace(new,old,1)
assert check==before
with dst.open('xb') as f:f.write(b)
print(hashlib.sha256(b).hexdigest())

