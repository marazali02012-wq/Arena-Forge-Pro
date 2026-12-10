#!/usr/bin/env python3
"""QA-only exact legacy reveal disposal change. Never changes opening or reward data."""
from hashlib import sha256
from pathlib import Path
import sys
BASE='556fbd30d24e5ad427c405631aba9fd501e20313dc3f6789dc5d3d63104ed269'
def digest(b): return sha256(b).hexdigest()
EDITS=[
 (b"  const old=document.getElementById('chestRevealBackdrop');if(old)old.remove();try{af274Beep",
  b"  const old=document.getElementById('chestRevealBackdrop');if(old){if(typeof old.afpDismissReveal==='function')old.afpDismissReveal();else old.remove();}try{af274Beep"),
 (b"  panel.querySelector('.chestRevealClose').addEventListener('click',close);",
  b"  backdrop.afpDismissReveal=close;\n  panel.querySelector('.chestRevealClose').addEventListener('click',close);")
]
def apply(b):
 assert digest(b)==BASE
 start=b.index(b'function afOpenBattleChest(index){')
 out=b
 for a,n in EDITS:
  assert out.count(a)==1
  out=out.replace(a,n,1)
 corrected=out
 for a,n in reversed(EDITS):
  assert corrected.count(n)==1
  corrected=corrected.replace(n,a,1)
 assert corrected==b and out[out.index(b'function afOpenBattleChest(index){'):]==b[start:]
 return out
if __name__=='__main__':
 a,b=map(Path,sys.argv[1:])
 v=apply(a.read_bytes())
 with b.open('xb') as out:out.write(v)
 print(digest(v))
