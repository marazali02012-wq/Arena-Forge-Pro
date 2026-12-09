#!/usr/bin/env python3
"""Use the QA SQLite ledger over private stdio, not an HTTP path."""
import json
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'kolosus-result-store'))
from receipt import init, read, seal

op,path,match=sys.argv[1:]
if op=='read':
    init(path)
    result=read(path,match)
elif op=='seal':
    result=seal(path,match,json.load(sys.stdin))
else:
    raise ValueError('unknown store verb')
print(json.dumps(result))
