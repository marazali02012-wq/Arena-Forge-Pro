"""Private-only M03 integration verifier; stdin is the exact pre-63148102 HTML."""
from pathlib import Path
import ast, hashlib, json, sys, re, subprocess
P=Path(__file__).parent
SHA=lambda b:hashlib.sha256(b).hexdigest()
UPSTREAM_RECIPE_SHA="7b1f363f7c2217686ca67616ac7c86490baeedbb9fa7974352219aa9edc1a2f0"
UPSTREAM_COMMIT="63148102ebe9710ed04652d445e2851ad7fe56b9"
BASE="8aebbf54fcb4c9e02d9d7ea8cfa05b1a3de7b2997a4c4b5ad87f266ecb862250"
OLD=b" const bow=bowKey?muzzlePoint(K,M,[V[0],0,0,V[3],0,0]):null;"
NEW=b" const bow=bowKey?muzzlePoint(K,M,[Math.abs(V[0]),0,0,V[3],0,0]):null;"
OLD_SHA=SHA(OLD)
def replace(s,a,b):
    if s.count(a)!=1 or s.count(b): raise ValueError("Expected a single exact old anchor, no existing replacement")
    return s.replace(a,b,1)
def read_recipe():
    wire=(P.parent/'gpt-m03-bow-union'/'compose.py').read_bytes()
    if SHA(wire)!=UPSTREAM_RECIPE_SHA: raise ValueError("Upstream receipt SHA differs")
    tree=ast.parse(wire)
    names={n.targets[0].id:ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign) and len(n.targets)==1 and isinstance(n.targets[0],ast.Name) and n.targets[0].id in {'BASE','edits'}}
    assert names['BASE']==BASE and len(names['edits'])==5
    return names['edits']
def change(s,edits):
    for a,b in edits: s=replace(s,a,b)
    return s
def verify(s):
    sha=SHA(s)
    if sha!=BASE: raise ValueError("Private common mismatch: "+sha)
    edits=read_recipe(); upstream=change(s,edits)
    normalized=replace(upstream,OLD,NEW)
    restored=replace(normalized,NEW,OLD)
    assert restored==upstream and change(restored,[(b,a) for a,b in edits[::-1]])==s
    k=normalized.index(NEW)
    start=normalized.rfind(b'\n<script',0,k)
    start=normalized.index(b'>',start)+1
    end=normalized.index(b'</script>',k)
    script=normalized[start:end]
    assert script.startswith(b'\n') and b'function af318SkinDraw(' in script
    subprocess.run(['node','--check'],input=script,check=True)
    return dict(base=sha,upstream_commit=UPSTREAM_COMMIT,upstream_html=SHA(upstream),normalized_html=SHA(normalized),base_bytes=len(s),upstream_bytes=len(upstream),normalized_bytes=len(normalized),old_anchor_sha256=OLD_SHA,rollback_exact=True),normalized
if __name__=='__main__':
    if '--selftest' in sys.argv:
        read_recipe();a=b'head\n'+OLD+b'\nend';b=replace(a,OLD,NEW)
        assert replace(b,NEW,OLD)==a and len(b)-len(a)==len(NEW)-len(OLD)==10
        for no in [b'no anchor',OLD+OLD,OLD+NEW]:
            try:replace(no,OLD,NEW)
            except ValueError:pass
            else:raise AssertionError("Accepted an invalid anchor")
        try:verify(a)
        except ValueError:pass
        else:raise AssertionError("Accepted an unpinned private base")
        print(json.dumps(dict(recipe_sha256=UPSTREAM_RECIPE_SHA,old_anchor_sha256=OLD_SHA,delta=10,recipe_synthetic_tests=5,actual_private_application=False),indent=2))
    else:
        r,body=verify(sys.stdin.buffer.read())
        print(json.dumps(r,indent=2),file=sys.stderr if '--emit-private' in sys.argv else sys.stdout)
        if '--emit-private' in sys.argv:sys.stdout.buffer.write(body)
