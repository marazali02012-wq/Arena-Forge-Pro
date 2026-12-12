#!/usr/bin/env python3
"""Phase 28 only: four legacy CSS edges for the Yankı wave-choice panel."""
import argparse
import hashlib
from pathlib import Path

EXPECTED='d47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b'
OLD=b'#af203Choice{position:fixed;inset:0;z-index:2147483605;background:#05091ce8;display:flex;align-items:center;justify-content:center;padding:12px;color:#f9e8ff}'
NEW=OLD.replace(b'position:fixed;',b'position:fixed;top:0;right:0;bottom:0;left:0;',1)

def check_stock(data):
    if hashlib.sha256(data).hexdigest()!=EXPECTED:
        raise ValueError('Phase 28 SHA mismatch')

def swap(data,old,new):
    if data.count(old)!=1 or new in data:
        raise ValueError('Need exactly one scoped rule and no destination rule')
    return data.replace(old,new,1)

def apply(stock):
    check_stock(stock)
    candidate=swap(stock,OLD,NEW)
    if revert(candidate)!=stock:
        raise ValueError('Phase 28 byte reversal failed')
    return candidate

def revert(candidate):
    stock=swap(candidate,NEW,OLD)
    check_stock(stock)
    return stock

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path)
    p.add_argument('destination',type=Path)
    p.add_argument('--reverse',action='store_true')
    args=p.parse_args()
    if args.source.resolve()==args.destination.resolve():
        p.error('Source and destination must be different')
    out=(revert if args.reverse else apply)(args.source.read_bytes())
    with args.destination.open('xb') as f:
        f.write(out)
    print(hashlib.sha256(out).hexdigest())
