#!/usr/bin/env python3
"""Isolated presentation patch: don't offer battles for elapsed season weeks."""
from pathlib import Path
from hashlib import sha256
import sys

BASE = 'd47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b'
EDITS = tuple((a.encode(), b.encode()) for a,b in (
  ('''const locked=W.status==='locked',opens=(W.w-1)*7+1-st.day;''',
   '''const locked=W.status==='locked',past=W.status==='past',opens=(W.w-1)*7+1-st.day;
    const ended=text=>'<span class="af4-btn af4-btnDim af4-sm afp-se-dis">'+text+'</span>';
    const weekBtn=(g,hint)=>past&&!g.ready&&!g.claimed?ended(hint):btn(g.id,g.ready,g.claimed,locked,'goal');'''),
  ('''W.status==='past'?'<span class="afp-se-badge">GEÇEN HAFTA</span>\'''',
   '''past?'<span class="afp-se-badge">GEÇMİŞ HAFTA</span>\''''),
  ('''btn(g.id,g.ready,g.claimed,locked,'goal')+'</li>').join('');''',
   '''weekBtn(g,'SÜRESİ DOLDU')+'</li>').join('');'''),
  ('''btn(b.id,b.ready,b.claimed,locked,'goal')+'</li>';''',
   '''weekBtn(b,W.goals.every(g=>g.claimed||g.ready)?'HEDEF ÖDÜLLERİNİ AL':'SÜRESİ DOLDU')+'</li>';'''),
))

def apply(raw):
    corrected=raw
    for old,new in EDITS:
        if corrected.count(old)!=1 or corrected.count(new):
            raise ValueError('Missing/non-unique season renderer anchor')
        corrected=corrected.replace(old,new,1)
    restored=corrected
    for old,new in reversed(EDITS):
        restored=restored.replace(new,old,1)
    if restored!=raw:
        raise ValueError('Reverse mismatch')
    return corrected

if __name__=='__main__':
    source,output=map(Path,sys.argv[1:3])
    raw=source.read_bytes()
    if sha256(raw).hexdigest()!=BASE:
        raise ValueError('Wrong exact input')
    result=apply(raw)
    print(sha256(result).hexdigest())
    if output.name != '-':
        with output.open('xb') as f:
            f.write(result)
