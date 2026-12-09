"""Release cached ability sprite sheets after an actual return to idle main menu."""
import hashlib,sys
from pathlib import Path
src,dst=map(Path,sys.argv[1:3]); d=src.read_bytes()
assert hashlib.sha256(d).hexdigest()=='0ba71ffa9a4f31bfff3432a232a51a794c920d8c2d21fc9e3250d6ee68693faa'
def edit(a,b):
 global d
 assert d.count(a)==1,a
 d=d.replace(a,b)
q=b'    if(!playing)AF321.releaseIdleRigGpu();\n'
edit(q,q+b"""    // Same idle boundary as rig textures; keep warm while a new match is opening.
    if(!playing && $('menu') && !$('menu').classList.contains('hide') &&
       $('end')?.classList.contains('hide') && !$('af332Vs'))afp298ReleaseIdle();
""")
k=b'const AFP298_IMG = [];\n'
edit(k,k+b"""function afp298ReleaseIdle() {
  for (const im of AFP298_IMG) if (im) {
    try {im.removeAttribute('src');} catch (_) {}
  }
  AFP298_IMG.length = 0;
}
""")
dst.write_bytes(d);print(hashlib.sha256(d).hexdigest())
