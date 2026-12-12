"""Isolated reversible RC1.2 M44 visual-only draft. No game source or art bundled."""
import argparse, hashlib, mmap, os
from pathlib import Path

BASE = ('40c5bc0017bde06d0f73fe704282cc500dd4f326236685a88f81dd2e55e6888e', 92541377)
CANDIDATE = ('e9092a1e75c73f7fbf785f171cd634dbd5ea6981038ae75a0f3fad60be5983f2', 92541544)
PATCHES = [{'name': 'weak_owner',
  'anchor_offset': 68319924,
  'anchor_length': 28,
  'anchor_sha256': '32e5f521ab68631eb1632452adffe00445790c5a7b5f59690128afa2564ed3ff',
  'insertion_offset': 68319924,
  'insert_utf8': 'const afM44SoulReceipt=new WeakSet();\n',
  'insert_sha256': 'bcc23336645080b59b0edab3c28f70042adcaa61b9f5c02325ed43eaf6782695',
  'window_offset': 68319828,
  'window_length': 220,
  'window_sha256': '4fb41716bbfe7f4852d278d76a1d300b6a83a93dfd3e3e77c94311493aba9efb'},
 {'name': 'successful_consume',
  'anchor_offset': 68320891,
  'anchor_length': 23,
  'anchor_sha256': 'f7813e019f3f27d01aa7c1c72137de789b9473334f57ed29ac77ba3033857d13',
  'insertion_offset': 68320914,
  'insert_utf8': '    afM44SoulReceipt.add(c);\n',
  'insert_sha256': '1cb6bec8571eca8f0d1164570fee81dc1c3963c9ad5e8ea78bd6e7512571a053',
  'window_offset': 68320795,
  'window_length': 215,
  'window_sha256': '6336bfb1b8c863a5df8e8a574dba55f7dde1f5bc0b7082c4a84a7a5178c7ee98'},
 {'name': 'atlas_receipt',
  'anchor_offset': 76246813,
  'anchor_length': 77,
  'anchor_sha256': '68369876adf6222a17222c7d2dd1a8200c71b199dc3b8817c8fbefb4ed7fefed',
  'insertion_offset': 76246813,
  'insert_utf8': '    '
                 "if(u.heroType==='af37_nekromanci'&&e.s===0&&when==='impact'&&!afM44SoulReceipt.has(c))continue;\n",
  'insert_sha256': '649c21c169e2380527e4ad94b9aaa68b7a0448c492775b5851692582b42bf9bd',
  'window_offset': 76246717,
  'window_length': 269,
  'window_sha256': 'dd9a565bc01c0d68da9b58dcadbecc2cf4e7705bb842e79d0f77d8da2cca2567'}]

def sha(b):
    return hashlib.sha256(b).hexdigest()


class View:
    """Piecewise view: source mmap and tiny insertions, no whole-file copy."""
    def __init__(self,pieces):
        self.pieces = [p for p in pieces if len(p)]
        self.size = sum(map(len, self.pieces))

    def read(self,start,stop):
        return b"".join(bytes(p) for p in self.segments(start,stop))

    def segments(self,start,stop):
        if not 0 <= start <= stop <= self.size:
            raise ValueError("out-of-range source span")
        x=0
        for p in self.pieces:
            y=x+len(p)
            if start<y and stop>x:
                yield p[max(start-x,0):min(stop-x,len(p))]
            x=y

    def digest(self):
        h=hashlib.sha256()
        for part in self.pieces:
            h.update(part)
        return h.hexdigest()


def patched(source,reverse=False):
    expected,target=(CANDIDATE,BASE) if reverse else (BASE,CANDIDATE)
    if (source.digest(), source.size)!=expected:
        raise ValueError("wrong exact source")
    pieces=[]; cursor=0; shift=0
    for e in PATCHES:
        a,n=e['anchor_offset'],e['anchor_length']
        i=e['insertion_offset']
        insert=e['insert_utf8'].encode()
        if sha(insert)!=e['insert_sha256']:
            raise ValueError("insert integrity")
        if reverse:
            ri=i+shift
            if source.read(ri,ri+len(insert))!=insert:
                raise ValueError("unexpected candidate insertion")
            pieces.extend(source.segments(cursor,ri))
            cursor=ri+len(insert)
            shift+=len(insert)
        else:
            if (sha(source.read(a,a+n))!=e['anchor_sha256'] or
              sha(source.read(e['window_offset'],e['window_offset']+e['window_length']))!=e['window_sha256']):
                raise ValueError("anchor or context mismatch")
            pieces.extend(source.segments(cursor,i));pieces.append(insert);cursor=i
    pieces.extend(source.segments(cursor,source.size))
    out=View(pieces)
    if (out.digest(),out.size)!=target:
        raise ValueError("wrong exact output")
    return out


def closeview(v):
    for p in v.pieces:
        if isinstance(p,memoryview):p.release()


def main():
    q=argparse.ArgumentParser(description=__doc__)
    q.add_argument("src",type=Path); q.add_argument("--reverse",action="store_true")
    a=q.parse_args()
    with a.src.open('rb') as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as raw:
        s=View([memoryview(raw)]); o=None; r=None
        try:
            o=patched(s,a.reverse); r=patched(o,not a.reverse)
            assert (r.digest(),r.size)==(s.digest(),s.size)
            print(f"{s.digest()} -> {o.digest()}; {o.size:,} bytes; exact virtual rollback")
        finally:
            for v in (r,o,s):
                if v is not None:closeview(v)
if __name__=='__main__':main()
