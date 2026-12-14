"""Isolated M30 candidate; not a release or native visual acceptance."""
from pathlib import Path
from hashlib import sha256
import sys
pins = {'bcd7f00e339883499fba614eb1c5e0ba45a8d32c272341adcb5dbc6a45ca119b', 'c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743'}
sha = lambda b: sha256(b).hexdigest()
p, out = map(Path, sys.argv[1:3])
raw = p.read_bytes()
assert sha(raw) in pins, 'unknown input'
anchor = b'function afA06Draw('
assert raw.count(anchor) == 1
start = raw.index(anchor)
end = raw.index(b'\n}', start) + 2
f = raw[start:end]
assert sha(f) == '5ddac83b478782bb737349410a81d52ce8bac06e537d770da8576e3b7fdfb83d', 'unverified function version'
before = b'const d=(u.x-st.x)*facing,moving=st.lane===u.lane&&d>.00001&&d<.13;\n if(moving)st.gait=(st.gait+d/.065)%1;'
after = b'const d=(u.x-st.x)*facing,advanced=st.lane===u.lane&&d>.00001&&d<.13;\n const moving=advanced||(d===0&&st.lane===u.lane&&st.walkAt===elapsed&&st.walkFacing===facing&&st.walkScreenX===x);\n st.walkAt=moving?elapsed:null;st.walkFacing=facing;st.walkScreenX=x;\n if(advanced)st.gait=(st.gait+d/.065)%1;'
assert f.count(before) == 1 and after not in f
candidate = f.replace(before, after, 1)
assert sha(candidate) == 'f60c1e6dc6f9400e009e482d4b8f8a0d098c2ca8a7d968a9ed93348524e85d8a'
patched = raw[:start] + candidate + raw[end:]
assert patched[:start] + candidate.replace(after, before, 1) + patched[start+len(candidate):] == raw
with out.open('xb') as stream:
    stream.write(patched)
print(sha(patched))
