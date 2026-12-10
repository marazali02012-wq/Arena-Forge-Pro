"""Adapt the known dual-grip test to assert that the existing normal attack route survives."""
from pathlib import Path
import sys
p,q=map(Path,sys.argv[1:]);s=p.read_text()
def edit(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b)
edit("        phases:g.squad.map(u=>u._af285S||0),","""        stockNormal:g.squad.map(u=>{const P=u._af321?.P;return !(u._af285S|0)&&!P?.m01Grip&&P?.bulkGrip?[P.bulkGrip[6],P.phi[0]]:null;}),
        phases:g.squad.map(u=>u._af285S||0),""")
edit("   assert.deepEqual(y.hits,x.hits,b.label+' damage parity');","""   assert.deepEqual(y.hits,x.hits,b.label+' damage parity');
   for(const entry of [a,b])assert.ok(entry.trace.some(t=>t.stockNormal.some(g=>g&&g[0]>.1&&Number.isFinite(g[1]))),entry.label+' missing original normal FBX path');""")
q.write_text(s)
