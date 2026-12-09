#!/usr/bin/env python3
"""Assemble the one exact loopback-only H10 QA candidate into a new directory."""
import argparse,hashlib,json,os,subprocess,tempfile
from pathlib import Path

def digest(p):
    with p.open('rb') as stream:return hashlib.file_digest(stream,'sha256').hexdigest()

def main():
    here=Path(__file__).resolve().parent
    p=argparse.ArgumentParser()
    p.add_argument('candidate',type=Path)
    p.add_argument('--qa-root',type=Path,default=here.parent)
    a=p.parse_args()
    spec=json.loads((here/'inputs.json').read_text())
    dest=a.candidate.absolute()
    src=a.qa_root.resolve(strict=True)
    if dest.exists() or dest.is_symlink():
        raise SystemExit('destination must not exist')
    for rel,h in spec['inputs'].items():
        entry=src/rel
        if entry.is_symlink() or not entry.is_file() or not entry.resolve().is_relative_to(src) or digest(entry)!=h:
            raise SystemExit('input hash mismatch: '+rel)
    with tempfile.TemporaryDirectory(prefix='.h10-',dir=dest.parent) as t:
        stage=Path(t)/'candidate'
        stage.mkdir()
        for rel in spec['inputs']:
            if rel in spec['patches']:continue
            for selected in dict.fromkeys((rel,spec['aliases'].get(rel,rel))):
                out=stage/selected;out.parent.mkdir(parents=True,exist_ok=True)
                out.write_bytes((src/rel).read_bytes())
        for rel in spec['patches']:
            subprocess.run(['patch','--batch','--forward','--fuzz=0','-p1','-i',str(src/rel)],cwd=stage,check=True)
        result={str(f.relative_to(stage)):digest(f) for f in sorted(stage.rglob('*')) if f.is_file()}
        (stage/'ASSEMBLED-SHA256.json').write_text(json.dumps(result,indent=2)+'\n')
        # Move only an already verified temp tree, never write to source or an existing destination.
        if dest.exists() or dest.is_symlink():raise SystemExit('destination appeared during assembly')
        os.rename(stage,dest)
    print(str(dest),len(result),'files')
if __name__=='__main__':main()
