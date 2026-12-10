"""Run current source gate on an exact candidate, excluding only superseded probes.
Never weakens the checked-in baseline gate; all rebasing happens in temporary files.
"""
import ast, hashlib, json, subprocess, sys
from pathlib import Path

def sha(path):
    with Path(path).open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()

def run_candidate_gate(root, tmp, candidate, base_sha, candidate_sha, exclude=()):
    root,tmp,candidate=map(Path,(root,tmp,candidate))
    assert sha(candidate)==candidate_sha
    gate=(root/'run_source_gate.py').read_text()
    assignments=[n for n in ast.parse(gate).body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='checks' for t in n.targets)]
    assert len(assignments)==1 and isinstance(assignments[0].value,ast.List)
    entries=assignments[0].value
    names=[]; kept=[]; copied=set()
    for entry in entries.elts:
        name,cmd,expected=entry.elts
        name=ast.literal_eval(name);assert name not in names;names.append(name)
        assert isinstance(cmd,ast.List) and len(cmd.elts)==2
        call=cmd.elts[1];assert isinstance(call,ast.Call) and isinstance(call.func,ast.Name) and call.func.id=='probe'
        rel=ast.literal_eval(call.args[0]);relpath=Path(rel);assert not relpath.is_absolute() and '..' not in relpath.parts
        if name in exclude:continue
        src=root/relpath
        if not src.is_file():src=root/relpath.name
        assert src.is_file(),str(src)
        assert relpath.name not in copied;copied.add(relpath.name)
        code=src.read_text();assert code.count(base_sha)==(0 if name=='G04' else 1),name
        rebased=code.replace(base_sha,candidate_sha);assert rebased.replace(candidate_sha,base_sha)==code
        (tmp/relpath.name).write_text(rebased)
        kept.append((name,ast.get_source_segment(gate,entry)))
    assert set(exclude)<=set(names) and kept
    old=ast.get_source_segment(gate,entries);assert gate.count(old)==1 and gate.count(base_sha)==1
    new='['+','.join(code for _,code in kept)+']'
    (tmp/'run_source_gate.py').write_text(gate.replace(old,new).replace(base_sha,candidate_sha))
    result=tmp/'candidate_gate_report.json'
    subprocess.run([sys.executable,str(tmp/'run_source_gate.py'),str(candidate.resolve()),'--output',str(result)],check=True)
    report=json.loads(result.read_text());assert report['source_sha256']==candidate_sha and report['probe_gate_pass']
    assert [r['name'] for r in report['checks']]==[name for name,_ in kept]
    return report
