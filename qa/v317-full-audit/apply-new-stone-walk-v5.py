"""QA-only V5: balanced double-support correction on exact V4 HTML."""
from pathlib import Path
import hashlib, sys

src, dst = map(Path, sys.argv[1:3])
a = src.read_bytes()
assert hashlib.sha256(a).hexdigest() == '1a5ede32990b8a792b857108c231cc2aecbf309ab82e62a3b303ba8663c0591c'
old = b'''      let lowest=-1e9;
      for(let i=0;i<2;i++){
        const phase=(st.p+i*.5)%1;if(phase>=st.sf)continue;
        for(const q of K._af317StoneWalk[i])lowest=Math.max(lowest,afp286PosY(M,q));
      }
      if(lowest>-1e8)desired=Math.min(px*.03,Math.max(-px*.03,(K.anchor[1]-lowest)*k))*Math.min(1,(st.wW-.72)/.20);'''
new = b'''      // Measure each planted foot independently. V4 selected the deepest
      // foot across both feet, which can lift the other planted foot.
      let lo=Infinity,hi=-Infinity;
      for(let i=0;i<2;i++){
        const phase=(st.p+i*.5)%1;if(phase>=st.sf)continue;
        let sole=-Infinity;
        for(const q of K._af317StoneWalk[i])sole=Math.max(sole,afp286PosY(M,q));
        if(Number.isFinite(sole)){lo=Math.min(lo,sole);hi=Math.max(hi,sole);}
      }
      if(Number.isFinite(lo)&&Number.isFinite(hi)){
        const center=(lo+hi)*.5;
        desired=Math.min(px*.03,Math.max(-px*.03,(K.anchor[1]-center)*k))*Math.min(1,(st.wW-.72)/.20);
      }'''
assert a.count(old) == 1, 'Unexpected V4 contact block'
b = a.replace(old, new, 1)
assert b.count(new) == 1 and b.replace(new, old, 1) == a
assert src.resolve() != dst.resolve(), 'Keep baseline unchanged'
dst.write_bytes(b)
print(hashlib.sha256(b).hexdigest())
