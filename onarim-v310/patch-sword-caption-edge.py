#!/usr/bin/env python3
"""Isolated M01 caption-only candidate; never re-enable rejected gold FX."""
import argparse, hashlib
from pathlib import Path
BASE = '002e531126df429802973a55219ca53ba7d12a1709b6edd9b8cd038f65668112'
OLD = '  const x=Math.max(half,Math.min(W-half,pos.x));'
NEW = """  let labelX=pos.x;
  if(f.card==='af37_kilicli_asker'){
    const dir=f.team==='ally'?1:-1, offset=Math.max(half+12,pos.px*.95);
    const preferred=pos.x-dir*offset;
    labelX=(preferred>=half&&preferred<=W-half)?preferred:pos.x+dir*offset;
  }
  const x=Math.max(half,Math.min(W-half,labelX));"""
def patch(raw):
    if hashlib.sha256(raw).hexdigest()!=BASE: raise ValueError('expected exact accepted Alize + original sword baseline')
    s=raw.decode('utf-8')
    a=s.index('AF285_VFX.label=function(f,p){')
    b=s.index('\n};',a)
    label=s[a:b]
    if label.count(OLD)!=1: raise ValueError('unexpected label renderer')
    out=s[:a]+label.replace(OLD,NEW,1)+s[b:]
    assert out.replace(NEW,OLD,1)==s
    return out.encode('utf-8')
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path);p.add_argument('output',type=Path);a=p.parse_args()
    if a.source.resolve()==a.output.resolve():p.error('separate output required')
    a.output.write_bytes(patch(a.source.read_bytes()))
