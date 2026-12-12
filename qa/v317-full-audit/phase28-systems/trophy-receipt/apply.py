#!/usr/bin/env python3
"""Append actual newly persisted trophy milestone shard totals to the existing receipt."""
from pathlib import Path
from hashlib import sha256
import sys
BASE='d47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b'
old_start="""  const p=P(),cr0=Math.max(0,+p.credits||0),before=new Set(d.nodes.filter(x=>x.st==='claimed').map(x=>x.key));"""
new_start=old_start+"""
  const shardsBefore={...(p.shards||{})};"""
old_receipt="""   rdFillInfo(key,'✓ '+n.title+' alındı'+(dcr>0?' · +'+fmt(dcr)+' kredi hesaba eklendi':'')+(n.char?' · koleksiyona eklendi':'')+extra+(saved?' · kaydedildi':' · UYARI: kayıt doğrulanamadı'));"""
new_receipt="""   const parts=[];
   if(saved){
    const ids=new Set(fresh.flatMap(x=>[x.parts,x.hero]).filter(Boolean));
    const bridge=window.__AFP171Bridge;
    for(const id of ids){
     const added=(+p2.shards?.[id]||0)-(+shardsBefore[id]||0);
     if(added>0)parts.push((bridge?.getTrophyHeroInfo?.(id)?.name||'Minyon')+' +'+fmt(added)+' geliştirme parçası');
    }
   }
   const award=n.parts?'Kupa Yolu ödülü':n.title;
   rdFillInfo(key,'✓ '+award+' alındı'+(dcr>0?' · +'+fmt(dcr)+' kredi hesaba eklendi':'')+(parts.length?' · '+parts.join(' · '):'')+(n.char?' · koleksiyona eklendi':'')+extra+(saved?' · kaydedildi':' · UYARI: kayıt doğrulanamadı'));"""
EDITS=tuple((a.encode(),b.encode()) for a,b in ((old_start,new_start),(old_receipt,new_receipt)))

def apply(raw):
    x=raw
    for a,b in EDITS:
        if x.count(a)!=1 or x.count(b):raise ValueError('Non-unique receipt anchor')
        x=x.replace(a,b,1)
    restore=x
    for a,b in reversed(EDITS):
        if restore.count(b)!=1:raise ValueError('Non-unique reversal anchor')
        restore=restore.replace(b,a,1)
    if restore!=raw:raise ValueError('Reverse mismatch')
    return x

if __name__=='__main__':
    p=Path(sys.argv[1]);raw=p.read_bytes()
    if sha256(raw).hexdigest()!=BASE:raise ValueError('Wrong exact Phase28 input')
    candidate=apply(raw)
    print(sha256(candidate).hexdigest())
    if len(sys.argv)>2 and sys.argv[2]!='-':
        with Path(sys.argv[2]).open('xb') as f:f.write(candidate)
