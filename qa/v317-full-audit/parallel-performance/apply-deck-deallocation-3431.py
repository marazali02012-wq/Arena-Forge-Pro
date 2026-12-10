#!/usr/bin/env python3
"""Exact DEV deck-overlay deallocation only: release observed pointer closure and slot watcher."""
from pathlib import Path
from hashlib import sha256
import sys
BASE='3431e70d77d682509dd8bb276f784a2d243b0be80d29bb82c6e909ff7d6e5b63'
OLD_CLOSE=b"  const close=()=>{saveCurrentPreset();wrap.remove();};"
NEW_CLOSE=b"  const afDeckRelease=()=>{afDeckDocOff();if(window.__af333DeckRender===renderAll)window.__af333DeckRender=null;};\n  const close=()=>{saveCurrentPreset();afDeckRelease();wrap.remove();};"
OLD_LAUNCH=b"af329SetDiff(ds?ds.value:'normal');saveCurrentPreset();wrap.remove();"
NEW_LAUNCH=b"af329SetDiff(ds?ds.value:'normal');saveCurrentPreset();afDeckRelease();wrap.remove();"
OLD_OBSERVER=b"new MutationObserver(()=>{const s=$('hmdDeckSlots');if(s&&s!==deckHooked)hookDeck();}).observe(document.body,{childList:true,subtree:true});"
NEW_OBSERVER=b"new MutationObserver(()=>{const s=$('hmdDeckSlots');if(s&&s!==deckHooked)hookDeck();else if(!s&&deckHooked){deckObs.disconnect();clearTimeout(deckT);deckT=0;deckHooked=null;}}).observe(document.body,{childList:true,subtree:true});"
PAIRS=[(OLD_CLOSE,NEW_CLOSE),(OLD_LAUNCH,NEW_LAUNCH),(OLD_OBSERVER,NEW_OBSERVER)]
def edits(b,ps):
 for a,n in ps:
  assert b.count(a)==1,a[:60]
  b=b.replace(a,n,1)
 return b
def apply(b):
 assert sha256(b).hexdigest()==BASE
 out=edits(b,PAIRS)
 assert edits(out,[(n,a) for a,n in reversed(PAIRS)])==b
 return out
if __name__=='__main__':
 src,out=map(Path,sys.argv[1:]);final=apply(src.read_bytes())
 with out.open('xb') as f:f.write(final)
 print(sha256(final).hexdigest())
