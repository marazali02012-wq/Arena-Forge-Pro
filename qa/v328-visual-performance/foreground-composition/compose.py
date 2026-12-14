"""Stream verified QA edits; stdout is optional and never overwrites input."""
import argparse
import hashlib
import json
import mmap
import sys
from pathlib import Path

p=argparse.ArgumentParser()
p.add_argument("html", type=Path)
p.add_argument("manual_recipe", type=Path)
p.add_argument("overlay_recipe", type=Path)
p.add_argument("--mixed-recipe", type=Path, help="Include the verified mixed-input selection fix")
p.add_argument("--reverse", action="store_true")
p.add_argument("--emit", action="store_true", help="Emit verified binary bytes to stdout; no output until hashes match")
a=p.parse_args()
manual, overlay=(json.loads(path.read_text()) for path in (a.manual_recipe,a.overlay_recipe))
if manual["base"]!=overlay["base"] or manual["candidate"]!=overlay["manual"]:
    raise SystemExit("Inconsistent recipe lineage")
before,after=overlay["base"],overlay["combined"]
rules=[manual,overlay]
if a.mixed_recipe:
    mixed=json.loads(a.mixed_recipe.read_text())
    if mixed["base"]!=before or mixed["candidate"]!="d5cee73e5d2703e7a04700e534f1e2fcc25dd4c0f0b6b9113c709a04d7e1e11d":
        raise SystemExit("Inconsistent mixed-input recipe")
    rules.extend(mixed["steps"])
    after="e884b3d7631285998bef6c8551cd6c2efb440f1bd065e146c73ac479192393dd"
old,new="old","new"
if a.reverse:
    before,after=after,before
    old,new=new,old
with a.html.open("rb") as f, mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as m:
    if hashlib.sha256(m).hexdigest()!=before:
        raise SystemExit("Wrong input HTML digest")
    edits=[]
    for q in rules:
        anchor,patch=q[old].encode(),q[new].encode()
        i=m.find(anchor)
        if i<0 or m.find(anchor,i+1)>=0:
            raise SystemExit("Missing or ambiguous anchor")
        edits.append((i,i+len(anchor),patch))
    edits.sort()
    if any(left[1]>right[0] for left,right in zip(edits,edits[1:])):
        raise SystemExit("Overlapping anchors")
    h=hashlib.sha256()
    view=memoryview(m)
    chunks=[]
    try:
        end=0
        for start,stop,patch in edits:
            chunks.extend((view[end:start],patch))
            end=stop
        chunks.append(view[end:])
        for chunk in chunks:
            h.update(chunk)
        if h.hexdigest()!=after:
            raise SystemExit("Wrong output HTML digest")
        if a.emit:
            for chunk in chunks:
                sys.stdout.buffer.write(chunk)
        else:
            print(json.dumps({"input":before,"output":after,"bytes":sum(map(len,chunks))}))
    finally:
        for chunk in chunks:
            if isinstance(chunk,memoryview):
                chunk.release()
        view.release()
