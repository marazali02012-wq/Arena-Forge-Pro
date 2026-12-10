"""Atomic small JSON evidence; captures observation but never advances the game."""
import json, os
from pathlib import Path

def record(path, data):
    temporary=path.with_name('.'+path.name+'.tmp')
    with temporary.open('w') as stream:
        json.dump(data,stream,indent=2,ensure_ascii=False)
        stream.write('\n');stream.flush();os.fsync(stream.fileno())
    temporary.replace(path)
