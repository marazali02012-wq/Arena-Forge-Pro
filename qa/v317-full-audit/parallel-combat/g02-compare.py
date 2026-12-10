from pathlib import Path
import json,sys
expected=['4ede02f15b2936a894c277b66479ba7462f1e32c9ebaa38e318e9690655d51f0','585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777']
P=[json.loads((Path(d)/'trace.json').read_text()) for d in sys.argv[1:]]
assert [s['sha'] for s in P]==expected
R=[x['rows']['800-enemy-2'] for x in P]
keys=['roster','gameRng','events','portal','ts']
assert all(len(r)==120 for r in R)
for i,(a,b) in enumerate(zip(*R,strict=True)):
 for k in keys:
  if a[k]!=b[k]:raise AssertionError((i,k,a[k],b[k]))
x=R[0]
r={i:{k:x[i][k] for k in keys} for i in (0,50,51,52,119)}
print(json.dumps({'sha':expected,'equal_rows':len(x),'keys':keys,'rows':r},separators=(',',':')))
