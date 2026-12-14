#!/usr/bin/env python3
"""Compose already tested, disjoint R4 draw-only candidates. No product integration."""
import argparse
from contextlib import ExitStack
from hashlib import sha256
import json
import mmap
from pathlib import Path

R4='c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743'
WK2='33dd25fa7e1459d5fda8ebbc9550b16cfd6f85e428fd82478f049ee163a0af14'
FL3='3a92f7b65353cd5745ad638fd2bec40ea164ac438bac7e10baf5e140c78c64b5'
GROUP1=['afA06Draw','afA07Draw','afA15Draw']
GROUP2=['afA13Draw','afA14Draw']

def block(src,name):
    token=('function '+name+'(').encode()
    p=src.find(token); e=src.find(b'\n}',p+len(token))
    if p<0 or e<0 or src.find(token,p+1)>=0:
        raise ValueError('bad function anchor: '+name)
    return p,e+2

def pieces(src,edits):
    def stream(a,b):
        for i in range(a,b,1<<20):yield src[i:min(i+(1<<20),b)]
    at=0
    for s,e,new in edits:
        yield from stream(at,s)
        yield new
        at=e
    yield from stream(at,len(src))

def combine(*groups):
    arr=sorted(e for g in groups for e in g)
    for a,b in zip(arr,arr[1:]):
        if a[1]>b[0]:raise ValueError('scope conflict')
    return arr

def edits_for(src,cand,scope):
    arr=[]
    for name in scope:
        s,e=block(src,name);i,j=block(cand,name)
        if src[s:e]==cand[i:j]:raise ValueError('unchanged declared function')
        arr.append((s,e,cand[i:j]))
    arr=combine(arr)
    if digest(pieces(src,arr))!=sha256(cand).hexdigest():
        raise ValueError('candidate changed bytes outside declared functions')
    return arr

def digest(seq):
    h=sha256()
    for v in seq:h.update(v)
    return h.hexdigest()

def reverse_for(src,edits):
    shift=0
    for s,e,new in edits:
        yield s+shift,s+shift+len(new),src[s:e]
        shift+=len(new)-(e-s)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('r4',type=Path);p.add_argument('wk2',type=Path);p.add_argument('fl3',type=Path)
    p.add_argument('--proof-html',type=Path,help='Optional private proof file, must not already exist')
    args=p.parse_args()
    with ExitStack() as stack:
        def opened(p):
            f=stack.enter_context(p.open('rb'))
            return stack.enter_context(mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ))
        src,wk,fl=map(opened,(args.r4,args.wk2,args.fl3))
        if [sha256(x).hexdigest() for x in (src,wk,fl)]!=[R4,WK2,FL3]:raise ValueError('wrong input SHA-256')
        a=edits_for(src,wk,GROUP1);b=edits_for(src,fl,GROUP2)
        e=combine(a,b)
        h=digest(pieces(src,e))
        if h!=digest(pieces(src,combine(b,a))):raise ValueError('order conflict')
        # Reverse by replacing the corresponding only-new spans while streaming; compare exact stock digest.
        if args.proof_html:
            with args.proof_html.open('xb') as f:
                for chunk in pieces(src,e):f.write(chunk)
            out=opened(args.proof_html)
            if h!=sha256(out).hexdigest() or digest(pieces(out,reverse_for(src,e)))!=R4:raise ValueError('proof reverse mismatch')
        print(json.dumps({'source':R4,'candidate':h,'touched_functions':GROUP1+GROUP2,'reverse_verified':bool(args.proof_html),'scope':'source-only; private QA, not game integration'}))
if __name__=='__main__':main()
