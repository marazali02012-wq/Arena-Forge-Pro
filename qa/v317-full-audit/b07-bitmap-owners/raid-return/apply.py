#!/usr/bin/env python3
"""Release battle bitmap pools on the two genuine special result-to-mode buttons."""
import hashlib,sys
from pathlib import Path
src,dst=map(Path,sys.argv[1:3])
doc=src.read_bytes()
assert hashlib.sha256(doc).hexdigest()=='e09696b8f13dd21fc988f95f2b78128d2203014111552c652ff2c88c51eb1513'
def put(a,b):
 global doc
 assert doc.count(a)==1,a[:100]
 doc=doc.replace(a,b)
marker=b' echoResumeWave:()=>af203ResumeWave(),'
put(marker,b' releaseResultBattleArt:()=>{if(playing)return false;afBatchBitmapPool?.releaseReady();window.AFNewMinions?.releaseHD?.();return true;},\n'+marker)
prefix=b"""      button.addEventListener('click',ev=>{
        ev.preventDefault();ev.stopPropagation();
        const panel=host.endPanel();if(panel)panel.classList.add('hide');
"""
assert doc.count(prefix)==2
doc=doc.replace(prefix,prefix.replace(b"        const panel=",b"        root.__AFP171Bridge?.releaseResultBattleArt?.();\n        const panel="))
dst.write_bytes(doc)
print(hashlib.sha256(doc).hexdigest())
