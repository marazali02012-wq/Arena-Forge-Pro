#!/usr/bin/env python3
"""Build the accepted A05 V7 QA candidate from the exact A04 HTML and private renderer."""
from pathlib import Path
import argparse
from apply import apply, sha, A04
EXPECTED='f32027e3647bfcc5d1e1d6d51dc80047743053ac542cc3c12a7b2820908850f9'
def build(source, renderer, output):
    if output.exists() or output.is_symlink(): raise FileExistsError(output)
    raw=source.read_bytes()
    if sha(raw)!=A04: raise ValueError('unsupported A04 source')
    candidate=apply(raw,renderer.read_bytes())
    if sha(candidate)!=EXPECTED: raise ValueError('unverified A05 output')
    with output.open('xb') as stream: stream.write(candidate)
    return EXPECTED
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path);p.add_argument('renderer',type=Path);p.add_argument('output',type=Path)
    a=p.parse_args();print(build(a.source,a.renderer,a.output))
