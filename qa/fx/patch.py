"""Private C55 HTML -> FX candidate. Apply only to the pinned input."""
from hashlib import sha256
from pathlib import Path
import sys

def patch(data):
    if sha256(data).hexdigest() != '6acc19b7581eca8bb580b20321a59a27cfeab4b001b4399658c71bddfd7026a3':
        raise ValueError('Expected C55')
    old = b" if(ev.sp.aim==='point'&&Number.isFinite(ev.x))return af327Pt(ev.lane,ev.x);"
    new = b""" // Mirror af332Summon placement for the preview without changing the cast.
 if(ev.sp.id==='al_clone'&&Number.isFinite(ev.x))
  return af327Pt(ev.lane,me?Math.max(.14,Math.min(.49,ev.x)):Math.max(.51,Math.min(.86,ev.x)));
""" + old
    if data.count(old) != 1:
        raise ValueError('Unexpected visual anchor')
    return data.replace(old, new)

if __name__ == '__main__':
    result = patch(Path(sys.argv[1]).read_bytes())
    with open(sys.argv[2], 'xb') as out:
        out.write(result)
    print(sha256(result).hexdigest())
