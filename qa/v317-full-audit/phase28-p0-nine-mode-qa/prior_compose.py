#!/usr/bin/env python3
"""Verified reversible two-patch composition; read-only check unless --output is supplied."""
import argparse
import hashlib
import json
import mmap
from pathlib import Path

BASE='d47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b'
S='c46a15b7dc1571164b363bd5fbb7a45de2f96ced59ca45d32f0965dac6d1d92b'
E='a23149d8e822ea215cb417c1a367172c2a1a9997b4a986532c854b800307ad6c'
M='dc9d0b224eb436cb062794b463ead9ab18cde58fd3bb3b8871e84929d0422d2b'
A=b"function bindHud(){const hud=$('hud');if(!hud||hud.__afqvObs)return !!hud;live=hud.classList.contains('battle-live');\n hud.__afqvObs=new MutationObserver(()=>{const l=hud.classList.contains('battle-live');if(l&&!live){takeStart();wasPlaying=true;}live=l;});"
B=b"function bindHud(){const hud=$('hud');if(!hud||hud.__afqvObs)return !!hud;const active=()=>hud.classList.contains('battle-live')&&!hud.classList.contains('battle-ended');live=active();\n hud.__afqvObs=new MutationObserver(()=>{const l=active();if(l&&!live){takeStart();wasPlaying=true;}live=l;});"
C=b'#af203Choice{position:fixed;inset:0;z-index:2147483605;background:#05091ce8;display:flex;align-items:center;justify-content:center;padding:12px;color:#f9e8ff}'
D=C.replace(b'position:fixed;',b'position:fixed;top:0;right:0;bottom:0;left:0;',1)
PATCHES=((A,B),(C,D))
CHUNK=1<<20

def chunks(parts):
    for buf,start,end in parts:
        for pos in range(start,end,CHUNK):
            yield buf[pos:min(end,pos+CHUNK)]

def digest(parts):
    h=hashlib.sha256()
    for x in chunks(parts):h.update(x)
    return h.hexdigest()

def total(parts):return sum(end-start for _,start,end in parts)

def offsets(parts,needle):
    tail=b''; pos=0
    for chunk in chunks(parts):
        buf=tail+chunk
        i=buf.find(needle)
        while i>=0:
            yield pos-len(tail)+i
            i=buf.find(needle,i+1)
        pos+=len(chunk)
        tail=buf[-(len(needle)-1):] if len(needle)>1 else b''

def subparts(parts,start,end):
    off=0
    for buf,left,right in parts:
        limit=off+right-left
        if start<limit and end>off:
            yield buf,left+max(0,start-off),left+min(right-left,end-off)
        off=limit

def replace(parts,old,new):
    hits=list(offsets(parts,old))
    if len(hits)!=1 or next(offsets(parts,new),None) is not None:
        raise ValueError('Expected one source anchor and no destination anchor')
    i=hits[0]
    return [*subparts(parts,0,i),(new,0,len(new)),*subparts(parts,i+len(old),total(parts))]

def equal(a,b):
    if total(a)!=total(b):return False
    # Compare independent, aligned 1 MiB views, regardless of patch-piece boundaries.
    return all(b''.join(chunks(subparts(a,i,i+CHUNK)))==b''.join(chunks(subparts(b,i,i+CHUNK)))
        for i in range(0,total(a),CHUNK))

def check(condition,message):
    if not condition:raise ValueError(message)

def validate(parts,reverse=False):
    orig=parts
    if reverse:
        check(digest(parts)==M,'Wrong combined candidate SHA')
        for old,new in PATCHES:orig=replace(orig,new,old)
    check(digest(orig)==BASE,'Wrong Phase 28 SHA')
    si=next(offsets(orig,A),-1);ei=next(offsets(orig,C),-1)
    check(si>=0 and ei>=0 and (si+len(A)<=ei or ei+len(C)<=si),'Overlapping or absent anchors')
    sefer=replace(orig,A,B);echo=replace(orig,C,D)
    check(digest(sefer)==S and digest(echo)==E,'Single patch does not match audited child candidate')
    both=replace(sefer,C,D);other=replace(echo,A,B)
    check(equal(both,other),'Forward orders differ in bytes')
    for order in ((0,1),(1,0)):
        undo=both
        for i in order:
            old,new=PATCHES[i];undo=replace(undo,new,old)
        check(equal(undo,orig),'Reverse order does not recover precise Phase 28 bytes')
    actual=digest(both)
    check(actual==M,'Combined candidate hash does not match pin')
    if reverse:check(equal(parts,both),'Combined input is not exact forward output')
    return (orig if reverse else both),{'base_sha256':BASE,'sefer_sha256':S,'echo_sha256':E,
        'combined_sha256':actual,'base_bytes':total(orig),'combined_bytes':total(both),
        'anchors':{'sefer':[si,si+len(A)],'echo':[ei,ei+len(C)]},
        'forward_byte_equal':True,'reverse_both_orders_byte_equal':True}

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path)
    p.add_argument('--output',type=Path)
    p.add_argument('--reverse',action='store_true')
    args=p.parse_args()
    if args.output is not None and args.output.resolve()==args.source.resolve():
        p.error('Source and output must be distinct')
    with args.source.open('rb') as f, mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as mm:
        material,report=validate([(mm,0,len(mm))],args.reverse)
        if args.output:
            with args.output.open('xb') as stream:
                for chunk in chunks(material):stream.write(chunk)
        print(json.dumps(report,indent=2))
