"""Revert only audited insertions in candidate bytes, requiring exact old source."""
from pathlib import Path
import re,sys
old,new=(Path(p).read_bytes() for p in sys.argv[1:3])
patterns=[
 rb"// Visual-only receipt of the most recent Kor Yemini buff; never used in combat math\.\n[\s\S]+?(?=function afStatusPaint\()",
 rb"    if\(sp.id==='ru_spirit'\)afV310Vow.set\(f,elapsed\);else afV310Vow.delete\(f\);\n",
 rb"(?<=f\.growUntil=Math\.max\(f\.growUntil\|\|0,elapsed\+o\.dur\);)afV310Vow\.delete\(f\);",
 rb"(?=\!afV310DrawVow\(u,v,now\)\&\&)!afV310DrawVow\(u,v,now\)\&\&",
]
for p in patterns:
 new,n=re.subn(p,b'',new);assert n==1,p
assert new==old
print('Exact rollback: all 4 visual/source-marker inserts, no other byte changes.')
